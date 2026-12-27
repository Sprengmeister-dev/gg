"""Which disjoint error pools could even contain enough cases for a target?

Use only a fixed prefix of Leipzig development data. UDPipe labels describe
co-occurrence, not the cause of a failed parse. Never add projected successes
to the observed result.
"""
import argparse
from collections import Counter
import json
from pathlib import Path

from news_coverage import split


def group(tokens):
    kinds = {t[3] for t in tokens if t[7] == 'conj'}
    if kinds & {'NOUN', 'PROPN'}:
        return 'nominal conjunction'
    if kinds & {'VERB', 'AUX'}:
        return 'other verbal conjunction'
    if kinds:
        return 'other conjunction'
    return 'no predicted conjunction'


def breakdown(records, annotations, dev):
    counts = Counter()
    for n, record in enumerate(records):
        if n >= len(dev) or record['id'] != dev[n][0] or record['roots'] != 'sentence':
            raise ValueError('Expected the fixed development prefix with sentence roots')
        row = next(annotations, None)
        if not row or (row['id'], row['text']) != dev[n]:
            raise ValueError('Mismatched development annotations')
        status = record['status']
        if status not in ('ok', 'zero', 'lex', 'limit'):
            raise ValueError('Unexpected status')
        counts[group(row['tokens']), status] += 1
    if not counts:
        raise ValueError('Empty run')
    return counts


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('archive', type=Path)
    parser.add_argument('dependencies', type=Path)
    parser.add_argument('scores', type=Path)
    parser.add_argument('--percent', type=int, choices=range(1, 101), default=50, metavar='P')
    args = parser.parse_args()
    dev, _ = split(args.archive)
    with args.scores.open(encoding='utf8') as data, args.dependencies.open(encoding='utf8') as dep:
        counts = breakdown(map(json.loads, data), map(json.loads, dep), dev)
    n = sum(counts.values())
    hits = sum(value for (_, status), value in counts.items() if status == 'ok')
    target = (args.percent * n + 99) // 100
    print('development', n, 'hits', hits, 'target', target, 'shortfall', max(0, target-hits))
    print('group', 'ok', 'zero', 'lex', 'limit', sep='\t')
    for label in sorted({label for label, _ in counts}):
        print(label, *(counts[label, k] for k in ('ok', 'zero', 'lex', 'limit')), sep='\t')


if __name__ == '__main__':
    main()
