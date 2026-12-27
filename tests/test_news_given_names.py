"""A single isolated name or unrelated lowercase word cannot confer title status."""
from collections import Counter
import unittest

from news_given_names import TABLE, TARGET, render, review


class GivenNames(unittest.TestCase):
    def test_table(self):
        names = TABLE.read_text(encoding='utf8').split()
        self.assertEqual(names, sorted(set(names)))
        self.assertEqual(TARGET.read_text(encoding='utf8'), render(names))

    def test_repeated_and_new(self):
        args = (['Egon'], {'Egon'}, set(), Counter())
        review(*args, {'Weiss': {'Egon': 2}})
        with self.assertRaises(ValueError):
            review(*args, {'Weiss': {'Egon': 1}})
        with self.assertRaises(ValueError):
            review(['Egon'], {'Egon'}, {'Egon'}, Counter(), {'Weiss': {'Egon': 2}})
        with self.assertRaises(ValueError):
            review(['Egon'], {'Egon'}, set(), Counter(egon=4), {'Weiss': {'Egon': 2}})
