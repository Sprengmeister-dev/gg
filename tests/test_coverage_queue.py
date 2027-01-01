"""Streaming ACE jobs must preserve IDs, exceptions and the split order."""
from concurrent.futures import ThreadPoolExecutor
from threading import Event
import unittest
from unittest.mock import patch

from lexical_coverage import limit_reason, ordered_results
from news_coverage import ResourceSummary, development_sample, split


class QueueTests(unittest.TestCase):
    def test_prefix_matches_full_permutation(self):
        records = [(str(i), 'Satz %d' % i) for i in range(1, 201)]
        with patch('news_coverage.corpus_rows', side_effect=lambda _: iter(records)):
            reference = split(None)[0]
            for n in (1, 17, 200):
                self.assertEqual(development_sample(None, n), reference[:n])
        for n in (0, 50001):
            with self.assertRaises(ValueError):
                development_sample(None, n)

    def test_prefix_still_validates_tail(self):
        def broken(_):
            yield '1', 'Ein Satz.'
            raise ValueError('truncated')

        with patch('news_coverage.corpus_rows', broken):
            with self.assertRaisesRegex(ValueError, 'truncated'):
                development_sample(None, 1)

    def test_limit_reason(self):
        self.assertEqual(limit_reason('too much RAM'), 'memory')
        self.assertEqual(limit_reason('taking too long'), 'timeout')
        self.assertEqual(limit_reason('RAM limit\nout of time'), 'both')
        self.assertIsNone(limit_reason('NOTE: 0 readings, RAM: 3000k'))

    def test_counters_and_overlapping_limits(self):
        summary = ResourceSummary()
        summary.observe('a', ['NOTE: ignore\n'])
        self.assertIsNone(summary.report()['mean_arena_KiB'])
        summary.observe('b', ['NOTE: terminating search, too much RAM\n'])
        summary.observe('c', ['NOTE: hit RAM limit while unpacking\n',
                              'NOTE: out of time while unpacking\n', 'RAM: 5000k\n'])
        summary.observe('d', ['NOTE: 1 readings, added 10 edges\tRAM: 3000k\n'])
        self.assertEqual(summary.report(), dict(measured=2, mean_arena_KiB=4000,
            max_arena_KiB=5000, memory=2, timeout=1, both=1))

    def test_read_ahead_and_order(self):
        released = Event()
        seen = []

        def jobs():
            for i in range(500):
                seen.append(i)
                yield i

        def parse(i):
            if i == 0:
                self.assertTrue(released.wait(5))
            if i == 1:
                released.set()
            return i

        with ThreadPoolExecutor(2) as pool:
            stream = ordered_results(pool, parse, jobs(), 8)
            self.assertEqual(next(stream), 0)
            self.assertEqual(seen, list(range(8)))
            self.assertEqual(list(stream), list(range(1, 500)))

    def test_short_inputs(self):
        with ThreadPoolExecutor(1) as pool:
            for jobs in ([], ['a'], ['a', 'b']):
                self.assertEqual(list(ordered_results(pool, str, jobs, 2)), jobs)

    def test_worker_failure(self):
        with ThreadPoolExecutor(2) as pool:
            results = ordered_results(pool, int, ['1', 'bad', '3'], 2)
            self.assertEqual(next(results), 1)
            with self.assertRaises(ValueError):
                next(results)
