import unittest

from news_support_evidence import candidates


class SupportEvidence(unittest.TestCase):
    def setUp(self):
        self.tokens = [
            ['1', 'gibt', 'geben', 'VERB', 'VVFIN', '_', '0', 'root'],
            ['2', 'ihn', 'er', 'PRON', 'PPER', 'Case=Acc', '1', 'obj'],
            ['3', 'in', 'in', 'ADP', 'APPR', 'Case=Acc', '4', 'case'],
            ['4', 'Auftrag', 'Auftrag', 'NOUN', 'NN', 'Number=Sing', '1', 'obl'],
        ]

    def test_frame(self):
        self.assertEqual(list(candidates(self.tokens)), [('in', 'Auftrag', 'Acc', 'geben', 'Acc')])

    def test_no_article_or_modifier(self):
        for rel in ('det', 'amod', 'nmod', 'conj'):
            extra = ['5', 'X', 'X', '_', '_', '_', '4', rel]
            self.assertFalse(list(candidates(self.tokens + [extra])))

    def test_case_on_adposition(self):
        self.tokens[2][5] = '_'
        self.assertFalse(list(candidates(self.tokens)))

    def test_no_passive_or_nonaccusative(self):
        passive = ['5', 'wird', 'werden', 'AUX', 'VAFIN', '_', '1', 'aux:pass']
        self.assertFalse(list(candidates(self.tokens + [passive])))
        self.tokens[1][5] = 'Case=Dat'
        self.assertFalse(list(candidates(self.tokens)))
