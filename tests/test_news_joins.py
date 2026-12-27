"""Require independent head evidence for s-linking forms."""
from pathlib import Path
import sys
import unittest
sys.path.insert(0, str(Path(__file__).resolve().parents[1]/'scripts'))
from news_joins import joins


class Joins(unittest.TestCase):
    def setUp(self):
        self.heads = {h: {(f'_{h}_n_rel', True)}
                      for h in ('bildung', 'bericht', 'zentrum', 'plan', 'maßnahme')}
        self.data = [f'Bildungs{h} {i}' for i in range(3)
                     for h in ('bericht', 'zentrum', 'plan', 'maßnahme')]

    def test_diversity(self):
        self.assertEqual(list(joins(self.data, self.heads, set())), [('bildungs', '_bildung_n_rel')])
        self.assertEqual(list(joins(self.data[:8]*10, self.heads, set())), [])
        self.assertEqual(list(joins([s for s in self.data if 'plan' not in s], self.heads, set())), [])

    def test_classes(self):
        for seen in ({'bildung'}, {'bildungs'}):
            self.assertFalse(list(joins(self.data, self.heads, seen)))
        for interpretations in ({('_a', True), ('_b', True)}, {('_a', False)}):
            self.heads['bildung'] = interpretations
            self.assertFalse(list(joins(self.data, self.heads, set())))


if __name__ == '__main__':
    unittest.main()
