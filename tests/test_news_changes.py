"""Guard paired comparisons against partial or filtered measurements."""
from unittest import TestCase

from news_changes import compare


class Changes(TestCase):
    def setUp(self):
        self.ids = ['5', '3', '2', '6', '1']
        self.base = [dict(id=k, status=s, roots='sentence')
                     for k, s in zip(self.ids, ('zero', 'ok', 'lex', 'limit', 'ok'))]

    def test_directions_and_resources(self):
        after = [dict(row, status=s) for row, s in
                 zip(self.base, ('ok', 'limit', 'zero', 'ok', 'ok'))]
        result = compare(self.ids, self.base, after)
        self.assertEqual(result['before']['ok'], 2)
        self.assertEqual(result['after']['ok'], 3)
        self.assertEqual(result['changes'], {'zero-ok': ['5'], 'ok-limit': ['3'],
                                             'lex-zero': ['2'], 'limit-ok': ['6']})

    def test_reject_partial_reordered_or_filtered(self):
        for run in (self.base[:-1], self.base[::-1], self.base + self.base[:1],
                    self.base[:4] + self.base[:1]):
            with self.assertRaises(ValueError):
                compare(self.ids, run, self.base)
        for changed in (dict(roots='all'), dict(status='unknown'), dict(diagnostic=False)):
            with self.assertRaises(ValueError):
                compare(self.ids, self.base, self.base[:-1] + [dict(self.base[-1], **changed)])
