"""Project predicted dependencies onto diagnostic charts on the development side."""
import argparse
from collections import Counter
from itertools import islice
import json
from pathlib import Path

from lexical_coverage import measure
from localize import diagnose
from news_coverage import SENTENCE_ROOTS, split


def run(args):
    dev, _ = split(args.archive)
    with args.dependencies.open(encoding='utf8') as source:
        rows = list(map(json.loads, islice(source, args.development)))
    if len(rows) != args.development or [(r['id'], r['text']) for r in rows] != dev[:args.development]:
        raise ValueError('Expected annotations for the same ordered development sample')
    traces = {}
    counts = Counter()

    def observe(key, lines):
        traces[key] = [line[3:] for line in lines if line.startswith('@G\t')]

    jobs = [(r['id'], r['text']) for r in rows]
    with args.output.open('x', encoding='utf8') as out:
        for row, result in zip(rows, measure(args, jobs, observe, roots=SENTENCE_ROOTS)):
            if row['id'] != result['id']:
                raise ValueError('Mismatched chart order')
            lines = traces.pop(result['id'])
            if result['status'] in ('ok', 'zero') and not lines:
                raise ValueError('Missing chart, use ace-diagnose')
            row['status'] = result['status']
            diagnose(row, lines)
            counts[row['stage']] += 1
            # Keep token references. Inspect the original annotations locally.
            for k in ['tokens', 'text', 'sample']:
                del row[k]
            print(json.dumps(row, ensure_ascii=False), file=out, flush=True)
            if sum(counts.values()) % 100 == 0:
                print(sum(counts.values()), counts, flush=True)
    print(counts)


def main():
    p = argparse.ArgumentParser(description=__doc__)
    p.add_argument('archive', type=Path)
    p.add_argument('dependencies', type=Path)
    p.add_argument('image', type=Path)
    p.add_argument('output', type=Path)
    p.add_argument('--ace', required=True)
    p.add_argument('--workers', type=int, default=2)
    p.add_argument('--development', type=int, default=5000)
    p.add_argument('--memory', type=int, default=900)
    p.add_argument('--timeout', type=int, default=14)
    args = p.parse_args()
    if not 1 <= args.development <= 50000:
        p.error('Use 1 to 50000 development items')
    run(args)


if __name__ == '__main__':
    main()
