"""Local guidance must fail open, preserve the original input and cap requests."""
import json
from pathlib import Path
import sys
from tempfile import TemporaryDirectory
from types import SimpleNamespace
import unittest
from unittest.mock import Mock

from lexical_coverage import measure
from news_coverage import SENTENCE_ROOTS
from news_jev import candidates, identity, LocalGuidance, prepare


class Unavailable(Exception):
    pass


def questions(text):
    return dict(model='test', state={'Satz': text}, questions={'w0': {}})


class GuidanceTest(unittest.TestCase):
    def setUp(self):
        work = TemporaryDirectory()
        self.addCleanup(work.cleanup)
        self.path = Path(work.name)
        self.jobs = [('1', 'Er schläft.'), ('2', 'Sie spielt.'), ('3', 'Sie spielt')]
        self.module = SimpleNamespace(questions=questions, predict=Mock(return_value=({'w0': {}}, 10)),
                                      replay=Mock(), jev=SimpleNamespace(Unavailable=Unavailable))

    def test_cost_and_identity(self):
        self.assertEqual(prepare(self.jobs, self.path, 1, self.module)['requests'], 1)
        self.assertEqual(prepare(self.jobs, self.path, 1, self.module)['cached'], 1)
        self.assertEqual(self.module.predict.call_count, 2)
        for path in self.path.glob('*.json'):
            self.assertNotIn('Satz', path.read_text())
        self.assertNotEqual(identity(questions('Sie spielt.')), identity(questions('Sie spielt')))
        self.assertNotEqual(identity(questions('a')), identity(dict(questions('a'), model='other')))

    def test_quota_stops_batch(self):
        self.module.predict.side_effect = Unavailable('quota')
        counts = prepare(self.jobs, self.path, 20, self.module)
        self.assertEqual((counts['error'], counts['requests']), (1, 1))
        self.assertFalse(list(self.path.iterdir()))

    def test_recovered_limit_before_permanent_limit(self):
        paths = []
        for index, states in enumerate([['limit','limit','lex'], ['limit','ok','lex']]):
            path = self.path / str(index)
            path.write_text(''.join(json.dumps(dict(id=k, status=s))+'\n'
                                    for (k, _), s in zip(self.jobs, states)))
            paths.append(path)
        self.assertEqual(candidates(self.jobs, paths), [self.jobs[1], self.jobs[0]])
        with self.assertRaises(ValueError):
            candidates(self.jobs[::-1], paths)

    def test_prioritize_slow_successes_without_repeating_guidance(self):
        path = self.path / 'timed'
        rows = [dict(id='1', status='ok', elapsed_ms=5400),
                dict(id='2', status='ok', elapsed_ms=7800),
                dict(id='3', status='limit', elapsed_ms=14000)]
        path.write_text(''.join(json.dumps(row)+'\n' for row in rows))
        self.assertEqual(candidates(self.jobs, [path], 5000), [self.jobs[1], self.jobs[0]])
        self.assertEqual(candidates(self.jobs, [path], 7000), [self.jobs[1]])
        rows[1]['jev'] = 'fallback'
        path.write_text(''.join(json.dumps(row)+'\n' for row in rows))
        self.assertEqual(candidates(self.jobs, [path], 7000), [])

    def test_new_parse_required_and_failed_preview_retried(self):
        prepare(self.jobs, self.path, 2, self.module)
        self.module.replay.side_effect = [('tree', dict(kept=4, total=9, aceRamKiB=90)), Unavailable('skip')]
        guidance = LocalGuidance('ace-jev', 'new.dat', self.path, SENTENCE_ROOTS, self.module)
        fake = self.path / 'ace'
        fake.write_text('#!'+sys.executable+'\nimport sys\nfor s in sys.stdin:\n'
                        ' print("NOTE: %d readings" % int(s.strip()=="Sie spielt."), file=sys.stderr, flush=True)\n')
        fake.chmod(0o700)
        args = SimpleNamespace(ace=fake, image='new.dat', timeout=14, memory=1536, workers=1)
        rows = list(measure(args, self.jobs, roots=SENTENCE_ROOTS, guidance=guidance, timings=True))
        self.assertEqual([r['status'] for r in rows], ['ok','ok','zero'])
        self.assertEqual([r.get('jev') for r in rows], ['hit', 'fallback', None])
        self.assertEqual(self.module.replay.call_count, 2)
        self.assertEqual(self.module.replay.call_args.args[1:4],
                         ('new.dat', 'Sie spielt.', ['-r', ' '.join(SENTENCE_ROOTS)]))
        self.assertTrue(all('elapsed_ms' in row for row in rows))
        self.assertEqual(self.module.predict.call_count, 2)
