"""Length-matched diagnostic counts for predicted UD dependencies."""
import argparse
from collections import Counter
import csv
import json
from pathlib import Path
import sys

from diagnosis_report import rank
from localize import trim


def joined(annotations, charts):
    with annotations.open(encoding='utf8') as deps, charts.open(encoding='utf8') as traces:
        for chart in map(json.loads, traces):
            row = json.loads(next(deps))
            if chart['id'] != row['id']:
                raise ValueError('Dependency and ACE rows do not match')
            # rank() uses the ID prefix as corpus stratum. Leipzig IDs
            # have no prefix, so use one for this entire development set.
            yield {**row, **chart, 'id': 'news-' + row['id']}


def overlap(rows, names):
    """A row counts once, even if two sites point to the same edge."""
    selected = set(names)
    counts = Counter()
    for row in rows:
        if not row['cover'] or row['status'] not in ('ok', 'zero'):
            continue
        whole = trim(row['text'], 0, len(row['text']))
        sites = {s['name'] for s in row['sites'] if (s['a'], s['b']) != whole}
        hits = sites & selected
        if hits:
            key = row['status']
            counts[key] += 1
            if len(hits) > 1:
                counts[key + '_multiple'] += 1
            if sites - selected:
                counts[key + '_other'] += 1
    return counts


def main():
    p = argparse.ArgumentParser(description=__doc__)
    p.add_argument('annotations', type=Path)
    p.add_argument('charts', type=Path)
    p.add_argument('--overlap', type=int, metavar='N',
                   help='count rows with a signal in one of the first N classes')
    args = p.parse_args()
    ranking, _ = rank(joined(args.annotations, args.charts))
    if not ranking:
        p.error('No comparable dependency in sample')
    if args.overlap is not None:
        if not 1 <= args.overlap <= len(ranking):
            p.error('N outside the ranked classes')
        counts = overlap(joined(args.annotations, args.charts),
                         [r['name'] for r in ranking[:args.overlap]])
        fields = ['zero', 'zero_multiple', 'zero_other', 'ok', 'ok_multiple', 'ok_other']
        print('\t'.join(fields))
        print('\t'.join(str(counts[k]) for k in fields))
        return
    out = csv.DictWriter(sys.stdout, fieldnames=list(ranking[0]), delimiter='\t', lineterminator='\n')
    out.writeheader()
    out.writerows(ranking)


if __name__ == '__main__':
    main()
