"""Development contrasts may overlap, never change the denominator."""
import unittest

from news_contrasts import SIZE, select


class Contrasts(unittest.TestCase):
    def setUp(self):
        self.rows = [(str(i), 'Der Strom- und Wasserverbrauch steigt.') for i in range(SIZE)]
        self.refs = [dict(id=str(i), roots='sentence', status=['ok', 'zero', 'limit', 'lex'][i%4])
                     for i in range(SIZE)]

    def selected(self):
        return list(select(self.rows, self.refs, ['shared', 'coordination'], 2))

    def test_overlap_and_controls(self):
        cases = self.selected()
        self.assertEqual([k for k, *_ in cases], ['0', '1', '3', '4', '5', '7'])
        self.assertTrue(all(labels == ['shared', 'coordination'] for *_, labels in cases))

    def test_validate_even_after_quota(self):
        for key, value in [('roots', 'all'), ('id', '0'), ('status', 'bad'), ('diagnostic', [])]:
            with self.subTest(key=key), self.assertRaises(ValueError):
                self.refs[-1] = dict(id=str(SIZE-1), roots='sentence', status='ok')
                self.refs[-1][key] = value
                self.selected()

    def test_partial_baseline(self):
        self.refs.pop()
        with self.assertRaises(ValueError):
            self.selected()
