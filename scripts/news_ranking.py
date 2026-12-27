"""Length-matched diagnostic counts for predicted UD dependencies."""
import argparse
import csv
import json
from pathlib import Path
import sys

from diagnosis_report import rank


def joined(annotations, charts):
    with annotations.open(encoding='utf8') as deps, charts.open(encoding='utf8') as traces:
        for chart in map(json.loads, traces):
            row = json.loads(next(deps))
            if chart['id'] != row['id']:
                raise ValueError('Dependency and ACE rows do not match')
            # rank() uses the ID prefix as corpus stratum. Leipzig IDs
            # have no prefix, so use one for this entire development set.
            yield {**row, **chart, 'id': 'news-' + row['id']}


def main():
    p = argparse.ArgumentParser(description=__doc__)
    p.add_argument('annotations', type=Path)
    p.add_argument('charts', type=Path)
    args = p.parse_args()
    ranking, _ = rank(joined(args.annotations, args.charts))
    if not ranking:
        p.error('No comparable dependency in sample')
    out = csv.DictWriter(sys.stdout, fieldnames=list(ranking[0]), delimiter='\t', lineterminator='\n')
    out.writeheader()
    out.writerows(ranking)


if __name__ == '__main__':
    main()
