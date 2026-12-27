"""Add independent given-name evidence. Only the bound name construction uses it."""
import argparse
from collections import Counter, defaultdict
from hashlib import sha256
from pathlib import Path
import re

from registered_names import inventory as berlin, render_rule

ROOT = Path(__file__).resolve().parents[1]
REV = '0b1a1316457d55447d1a1f7bfe57ee15e53cc2f0'
SHA = '7c8ca3c1ef72de0b0222a6c62bff494cc60c1d37e41b0745ede6570250e07f9a'
DEST = ROOT / 'tmr' / 'us-given-names.tdl'


def inventory(source, existing):
    if sha256(source.read_bytes()).hexdigest() != SHA:
        raise ValueError('Check the new SSA snapshot first')
    counts, years = Counter(), defaultdict(set)
    with source.open(encoding='ascii') as stream:
        for line in stream:
            name, _, count, year = line.strip().split(',')
            if 1900 <= int(year) <= 2020 and re.fullmatch('[A-Z][a-z]{2,}', name):
                counts[name] += int(count)
                years[name].add(year)
    return sorted(n for n in counts if n not in existing and counts[n] >= 1000 and len(years[n]) >= 20)


def generate(names):
    if not names:
        raise ValueError('No additional names')
    yield ';;; US Social Security Administration, national annual given-name statistics, 1900–2020.'
    yield ';;; https://www.ssa.gov/oact/babynames/limits.html'
    yield f';;; https://github.com/hackerb9/ssa-baby-names/blob/{REV}/alldata.txt'
    yield ';;; Aggregated and filtered by scripts/international_names.py. No demographic features.'
    # Keep each expression below the regexp compiler's length limit.
    for i in range(0, len(names), 1300):
        rule = render_rule(names[i:i+1300])
        yield f'us_given_{i//1300+1}_tmr := ' + rule.rstrip()


def main():
    p = argparse.ArgumentParser(description=__doc__)
    p.add_argument('folder', type=Path, help='Directory with the Berlin tables and ssa-alldata.txt')
    p.add_argument('--write', action='store_true')
    args = p.parse_args()
    names = inventory(args.folder / 'ssa-alldata.txt', set(berlin(args.folder)))
    data = '\n'.join(generate(names))+'\n'
    if args.write:
        DEST.write_text(data, encoding='utf8')
    if DEST.read_text(encoding='utf8') != data:
        p.error('Regenerate with --write')
    print(len(names), 'additional bound given names')


if __name__ == '__main__':
    main()
