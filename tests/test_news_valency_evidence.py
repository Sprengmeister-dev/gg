"""HDT candidates and ACE diagnostic messages remain separate observations."""
from pathlib import Path
import sys
import tempfile
import unittest

sys.path.insert(0, str(Path(__file__).resolve().parents[1]/'scripts'))
from news_localize import late_conflicts
from news_valency_evidence import evidence, frames

TOKENS = [s.split() for s in (
    '1 Er er PRON PPER Case=Nom 2 nsubj',
    '2 spricht sprechen VERB VVFIN Person=3 0 root',
    '3 sich sich PRON PRF Case=Acc 2 expl:pv',
    '4 für für ADP APPR Case=Acc 6 case',
    '5 das das DET ART Case=Acc 6 det',
    '6 Gesetz Gesetz NOUN NN Number=Sing 2 obl',
    '7 aus aus ADP PTKVZ PartType=Vbp 2 compound:prt')]


class Evidence(unittest.TestCase):
    def test_particle(self):
        self.assertEqual(list(frames(TOKENS)), [(('sprechen', 'aus', 'für-Acc'), 'spricht')])
        self.assertFalse(list(frames(TOKENS[1:])))
        self.assertFalse(list(frames(TOKENS[:2] + TOKENS[3:])))

    def test_deduplication(self):
        block = '\n'.join('\t'.join(t) for t in TOKENS)
        with tempfile.TemporaryDirectory() as d:
            f = Path(d)/'sample.conllu'
            f.write_text(block+'\n\n'+block, encoding='utf8')
            rows = evidence([f, f])
            self.assertEqual(rows[('sprechen', 'aus', 'für-Acc')], {'spricht': 1})

    def test_late_conflicts(self):
        root = '@R\tutterance-v-scnd\tSYNSEM.V2\tv2\tnon_v2\n'
        unpack = '@U\t2\t7\tv1-s\t1\tSYNSEM.LOC.CAT.SUBJ\t*null*\t*cons*\n'
        data = late_conflicts([root, unpack, root, 'NOTE: 0 readings', unpack])
        self.assertEqual(len(data['root_conflicts']), 1)
        self.assertEqual(data['unpack_conflicts'][0][:4], (2, 7, 'v1-s', 1))
        self.assertEqual(len(data['unpack_conflicts']), 1)
        with self.assertRaises(ValueError):
            late_conflicts(['@U\t1\t2\n'])


if __name__ == '__main__':
    unittest.main()
