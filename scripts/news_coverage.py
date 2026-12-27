"""Reproducible, text-free ACE scores for the Leipzig German news benchmark.

Use the original 100K archive locally. Split before parsing, without length,
punctuation, domain or vocabulary filters. Only report held-out coverage when
the complete evaluation half has been processed. No annotation enters ACE.
"""
import argparse
from collections import Counter
import hashlib
import json
from pathlib import Path
import tarfile

from lexical_coverage import measure

SENTENCE_ROOTS = ('utterance-v-scnd', 'utterance-turn-seq', 'utterance-coord')
SOURCE = 'deu_news_2023_100K'
SHA256 = 'bb9493e65150e77e91c7c18f8a61f21752d905beb266a3382d6d0cf6931294be'


def split(archive):
    if hashlib.sha256(archive.read_bytes()).hexdigest() != SHA256:
        raise ValueError('Expected the Leipzig 2023 100K archive, build 2024-01-11')
    rows = []
    with tarfile.open(archive) as tar:
        for line in tar.extractfile(f'{SOURCE}/{SOURCE}-sentences.txt'):
            key, text = line.decode('utf8').rstrip('\r\n').split('\t', 1)
            if not text.strip() or int(key) != len(rows)+1:
                raise ValueError(key)
            rows.append((key, text))
    if len(rows) != 100000:
        raise ValueError(len(rows))
    # Stable pseudorandom order, independent of Python's random implementation.
    rows.sort(key=lambda r: hashlib.sha256(('GG-news-v1/'+r[0]).encode()).digest())
    return rows[:50000], rows[50000:]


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
    group = p.add_mutually_exclusive_group(required=True)
    group.add_argument('--development', type=int, metavar='N')
    group.add_argument('--evaluation', action='store_true')
    args = p.parse_args()
    development, evaluation = split(args.archive)
    if not args.evaluation and not 1 <= args.development <= len(development):
        p.error('Development sample must have 1 to 50000 rows')
    jobs = evaluation if args.evaluation else development[:args.development]
    roots = SENTENCE_ROOTS if args.sentences else None
    mode = 'sentence' if args.sentences else 'all'
    print('evaluation' if args.evaluation else 'development', mode, len(jobs), flush=True)
    counts = Counter()
    with args.output.open('x', encoding='utf8') as out:
        for i, result in enumerate(measure(args, jobs, roots=roots), 1):
            counts[result['status']] += 1
            print(json.dumps({'id': result['id'], 'status': result['status'], 'roots': mode}), file=out, flush=True)
            if not i % 100 or i == len(jobs):
                print(i, counts, flush=True)


if __name__ == '__main__':
    main()
