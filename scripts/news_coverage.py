"""Reproducible, text-free ACE scores for the Leipzig German news benchmark.

Use the original 100K archive locally. Split before parsing, without length,
punctuation, domain or vocabulary filters. Only report held-out coverage when
the complete evaluation half has been processed. No annotation enters ACE.
"""
import argparse
from collections import Counter
import hashlib
import heapq
import json
from pathlib import Path
import re
import tarfile
from threading import Lock

from lexical_coverage import MEMORY_WARNING, TIME_WARNING, measure

SENTENCE_ROOTS = ('utterance-v-scnd', 'utterance-turn-seq', 'utterance-coord')
SOURCE = 'deu_news_2023_100K'
SHA256 = 'bb9493e65150e77e91c7c18f8a61f21752d905beb266a3382d6d0cf6931294be'


class ResourceSummary:
    """Aggregate ACE counters without retaining diagnostic lines or texts."""
    def __init__(self):
        self.lock = Lock()
        self.events = Counter()
        self.total = self.peak = 0

    def observe(self, key, messages):
        status = ''.join(messages)
        ram = re.search(r'\bRAM:\s*(\d+)k\b', status)
        memory = MEMORY_WARNING.search(status)
        timeout = TIME_WARNING.search(status)
        with self.lock:
            if memory:
                self.events['memory'] += 1
            if timeout:
                self.events['timeout'] += 1
            if memory and timeout:
                self.events['both'] += 1
            if ram:
                amount = int(ram[1])
                self.events['measured'] += 1
                self.total += amount
                self.peak = max(self.peak, amount)

    def report(self):
        n = self.events['measured']
        return dict(measured=n, mean_arena_KiB=round(self.total/n) if n else None,
                    max_arena_KiB=self.peak if n else None, memory=self.events['memory'],
                    timeout=self.events['timeout'], both=self.events['both'])


def corpus_rows(archive):
    digest = hashlib.sha256()
    with archive.open('rb') as source:
        for block in iter(lambda: source.read(1024 * 1024), b''):
            digest.update(block)
    if digest.hexdigest() != SHA256:
        raise ValueError('Expected the Leipzig 2023 100K archive, build 2024-01-11')
    count = 0
    with tarfile.open(archive) as tar:
        for line in tar.extractfile(f'{SOURCE}/{SOURCE}-sentences.txt'):
            key, text = line.decode('utf8').rstrip('\r\n').split('\t', 1)
            count += 1
            if not text.strip() or int(key) != count:
                raise ValueError(key)
            yield key, text
    if count != 100000:
        raise ValueError(count)


def permutation_key(row):
    # Numeric ID reproduces input order even in the event of a digest tie.
    return hashlib.sha256(('GG-news-v1/'+row[0]).encode()).digest(), int(row[0])


def split(archive):
    rows = sorted(corpus_rows(archive), key=permutation_key)
    return rows[:50000], rows[50000:]


def development_sample(archive, size):
    """Validate the entire source but retain only the requested prefix."""
    if not 1 <= size <= 50000:
        raise ValueError('Development sample must have 1 to 50000 rows')
    return heapq.nsmallest(size, corpus_rows(archive), key=permutation_key)


def main():
    p = argparse.ArgumentParser(description=__doc__)
    p.add_argument('archive', type=Path)
    p.add_argument('image', type=Path)
    p.add_argument('output', type=Path)
    p.add_argument('--ace', default='ace')
    p.add_argument('--sentences', action='store_true', help='Use sentence roots only')
    p.add_argument('--workers', type=int, default=3)
    p.add_argument('--timeout', type=int, default=14)
    p.add_argument('--memory', type=int, default=900)
    p.add_argument('--report-memory', action='store_true',
                   help='Summarize sentence arena use and limit warnings on stdout')
    group = p.add_mutually_exclusive_group(required=True)
    group.add_argument('--development', type=int, metavar='N')
    group.add_argument('--evaluation', action='store_true')
    args = p.parse_args()
    if not args.evaluation and not 1 <= args.development <= 50000:
        p.error('Development sample must have 1 to 50000 rows')
    jobs = split(args.archive)[1] if args.evaluation else development_sample(args.archive, args.development)
    roots = SENTENCE_ROOTS if args.sentences else None
    mode = 'sentence' if args.sentences else 'all'
    print('evaluation' if args.evaluation else 'development', mode, len(jobs), flush=True)
    counts = Counter()
    resources = ResourceSummary() if args.report_memory else None
    with args.output.open('x', encoding='utf8') as out:
        observe = resources.observe if resources else None
        for i, result in enumerate(measure(args, jobs, observe, roots=roots), 1):
            counts[result['status']] += 1
            print(json.dumps({'id': result['id'], 'status': result['status'], 'roots': mode}), file=out, flush=True)
            if not i % 100 or i == len(jobs):
                print(i, counts, flush=True)
    if resources:
        print('ACE', json.dumps(resources.report()), flush=True)


if __name__ == '__main__':
    main()
