"""Closed first and second members and their inflectional boundary."""
from itertools import product
import re
import unittest

import paired_adjectives as pairs


class Pairs(unittest.TestCase):
    def test_classes(self):
        for stems in (pairs.COLORS, pairs.ORIGINS):
            lower = re.compile(pairs.pattern(stems, False, True))
            upper = re.compile(pairs.pattern(stems, True, True))
            for a, b in product(stems, repeat=2):
                word = a + '-' + b
                for pattern, text in ((lower, word), (upper, word.capitalize())):
                    if word in pairs.LISTED:
                        self.assertIsNone(pattern.fullmatch(text + 'e'))
                    else:
                        self.assertEqual(pattern.fullmatch(text + 'en').groups(), (text, 'en'))
                        self.assertEqual(pattern.fullmatch(text).groups(), (text, ''))

    def test_restrictions(self):
        for text in ('rot-französisch', 'roter-grüner', 'schwarz-Grün', 'deutsch-violett',
                     'deutsch- französisch', 'deutsch-russischste', 'hell-teilbar'):
            for stems in (pairs.COLORS, pairs.ORIGINS):
                self.assertIsNone(re.fullmatch(pairs.pattern(stems, False, True), text))

    def test_lexical_pairs(self):
        pattern = pairs.pattern(pairs.LEXICAL, False, False)
        self.assertIsNone(re.fullmatch(pattern, 'chemisch-lutherisch'))
        self.assertIsNotNone(re.fullmatch(pattern, 'chemisch-synthetische'))

    def test_generated(self):
        self.assertEqual(pairs.TARGET.read_text(encoding='utf8'), '\n'.join(pairs.render())+'\n')
