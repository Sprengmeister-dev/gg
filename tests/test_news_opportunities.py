"""Development diagnostics never count annotations, fragments or retries as hits."""
from pathlib import Path
import sys
import unittest

sys.path.insert(0, str(Path(__file__).resolve().parents[1] / 'scripts'))
from news_opportunities import breakdown
from news_ranking import overlap


class OverlapTests(unittest.TestCase):
    def test_intersecting_sites_and_controls(self):
        def site(name, a=0, b=1):
            return dict(name=name, a=a, b=b)
        row = dict(text='A B C.', status='zero', cover=[1],
                   sites=[site('a'), site('a'), site('b'), site('c')])
        rows = [row, dict(row, cover=[]), dict(row, status='lex'),
                dict(row, sites=[site('a', 0, 5)]),
                dict(row, status='ok', sites=[site('b'), site('b')])]
        self.assertEqual(overlap(rows, ['a', 'b']),
                         dict(zero=1, zero_multiple=1, zero_other=1, ok=1))


class OpportunityTests(unittest.TestCase):
    dev = [('4', 'A'), ('1', 'B'), ('9', 'C')]

    def setUp(self):
        self.scores = [dict(id=key, status=status, roots='sentence')
                       for (key, _), status in zip(self.dev, ('ok', 'zero', 'limit'))]
        self.rows = [dict(id=key, text=text, tokens=[]) for key, text in self.dev]

    def count(self):
        return breakdown(self.scores, iter(self.rows), self.dev)

    def test_disjoint(self):
        self.rows[1]['tokens'] = [
            ['2', 'A', 'A', tag, '', '', '1', 'conj'] for tag in ('VERB', 'NOUN', 'PROPN')]
        self.assertEqual(self.count(), {('no predicted conjunction', 'ok'): 1,
                                         ('nominal conjunction', 'zero'): 1,
                                         ('no predicted conjunction', 'limit'): 1})

    def test_invalid_mode(self):
        self.scores[0]['roots'] = 'all'
        with self.assertRaises(ValueError):
            self.count()

    def test_repeated_id(self):
        self.scores[1] = self.scores[0]
        with self.assertRaises(ValueError):
            self.count()

    def test_stale_data(self):
        self.rows[1]['text'] = 'X'
        with self.assertRaises(ValueError):
            self.count()


if __name__ == '__main__':
    unittest.main()
