"""The training diagnostic records co-occurrence, not a control decision."""
from pathlib import Path
import tempfile
import unittest

from news_clause_evidence import frames, inventory


def tokens():
    return [s.split() for s in (
        '1 Sie sie PRON PPER Case=Nom 2 nsubj',
        '2 fordert fordern VERB VVFIN Person=3 0 root',
        '3 den der DET ART Case=Acc 4 det',
        '4 Mann Mann NOUN NN Number=Sing 2 obj',
        '5 auf auf ADP PTKVZ _ 2 compound:prt',
        '6 zu zu PART PTKZU _ 7 mark',
        '7 gehen gehen VERB VVINF VerbForm=Inf 2 xcomp')]


class Frames(unittest.TestCase):
    def test_case_from_article(self):
        self.assertEqual(list(frames(tokens())), [(('auffordern', 'zu', 'Acc'), 'gehen')])

    def test_dative_and_unknown(self):
        ts = tokens()
        ts[2][5] = 'Case=Dat'
        self.assertEqual(next(frames(ts))[0][-1], 'Dat')
        ts[3][5] = 'Case=Acc'
        self.assertEqual(next(frames(ts))[0][-1], '?')

    def test_not_purpose_or_reflexive(self):
        ts = tokens()
        ts.append('8 um um SCONJ KOUI _ 7 mark'.split())
        self.assertFalse(list(frames(ts)))
        ts.pop()
        ts[3][4] = 'PRF'
        self.assertFalse(list(frames(ts)))

    def test_finite_and_inflected_infinitive(self):
        ts = tokens()[:2]+tokens()[-2:]
        ts[2][2] = 'dass'
        ts[3][7] = 'ccomp'
        ts[3][4] = 'VVFIN'
        self.assertEqual(next(frames(ts))[0], ('fordern', 'dass', '-'))
        ts[3][7] = 'xcomp'
        ts[3][4] = 'VVIZU'
        del ts[2]
        self.assertEqual(next(frames(ts))[0], ('fordern', 'zu', '-'))

    def test_duplicate_sources(self):
        with tempfile.TemporaryDirectory() as d:
            path = Path(d)/'sample'
            path.write_text('\n'.join('\t'.join(t+['_','_']) for t in tokens()))
            self.assertEqual(inventory([path,path])['auffordern','zu','Acc']['gehen'], 1)
