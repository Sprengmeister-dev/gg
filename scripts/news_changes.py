"""Compare complete development runs, separating resource effects by ID.

A new acceptance requires linguistic review. This report counts observations
and lists changed IDs. It does not estimate accuracy or credit a retry.
"""
import argparse
from collections import Counter, defaultdict
import json
from pathlib import Path

from news_contrasts import SIZE, STATES
from news_coverage import development_sample


def read_run(records, expected):
    records = list(records)
    if len(records) != len(expected):
        raise ValueError('Expected a complete run of the development prefix')
    for row, key in zip(records, expected):
        if (row.get('id') != key or row.get('roots') != 'sentence'
                or row.get('status') not in STATES or 'diagnostic' in row):
            raise ValueError(f'Invalid development result at {key}')
    return [r['status'] for r in records]


def compare(expected, before, after):
    first = read_run(before, expected)
    last = read_run(after, expected)
    changes = defaultdict(list)
    for key, old, new in zip(expected, first, last):
        if old != new:
            changes[f'{old}-{new}'].append(key)
    return dict(before=Counter(first), after=Counter(last), changes=dict(sorted(changes.items())))


def main():
    p = argparse.ArgumentParser(description=__doc__)
    p.add_argument('archive', type=Path)
    p.add_argument('baseline', type=Path)
    p.add_argument('candidate', type=Path)
    args = p.parse_args()
    expected = [k for k, _ in development_sample(args.archive, SIZE)]
    with args.baseline.open() as a, args.candidate.open() as b:
        print(json.dumps(compare(expected, map(json.loads, a), map(json.loads, b)), indent=2))


if __name__ == '__main__':
    main()
