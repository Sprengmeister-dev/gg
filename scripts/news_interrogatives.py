"""Report independent verb-final questions separately on development data."""
import argparse
from collections import Counter
import json
from pathlib import Path
import re

from lexical_coverage import measure
from news_coverage import split


def candidates(rows, results):
    seen = set()
    for row in results:
        key = row['id']
        if row['roots'] != 'sentence' or key not in rows or key in seen:
            raise ValueError('Expected unique development IDs and sentence roots')
        seen.add(key)
        if row['status'] == 'zero' and re.search(r'\?[“”»«"]?$', rows[key]):
            yield key, rows[key]


def main():
    p = argparse.ArgumentParser(description=__doc__)
    p.add_argument('archive', type=Path)
    p.add_argument('image', type=Path)
    p.add_argument('scores', type=Path, help='Sentence scores from the same grammar')
    p.add_argument('output', type=Path)
    p.add_argument('--ace', default='ace')
    p.add_argument('--workers', type=int, default=1)
    p.add_argument('--timeout', type=int, default=14)
    p.add_argument('--memory', type=int, default=900)
    args = p.parse_args()
    rows = dict(split(args.archive)[0])
    with args.scores.open(encoding='utf8') as f:
        jobs = list(candidates(rows, map(json.loads, f)))
    print(len(jobs), 'sentence failures ending in a question mark', flush=True)
    counts = Counter()
    with args.output.open('x', encoding='utf8') as out:
        for r in measure(args, jobs, roots=('utterance-int-clause',)):
            counts[r['status']] += 1
            print(json.dumps(dict(id=r['id'], status=r['status'], roots='interrogative')),
                  file=out, flush=True)
    print(counts)


if __name__ == '__main__':
    main()
