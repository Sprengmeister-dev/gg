"""Validate reviewed district names against GeoNames and separate news data.

Selection uses a complete written name. Administrative agreement of two
gazetteer entries by itself never licenses a new combination in the grammar.
"""
import argparse
from collections import Counter, defaultdict
from io import TextIOWrapper
from pathlib import Path
import re
from zipfile import ZipFile

from multiword_places import SHA, double_name
from news_family_names import NEWS, training, verify

TABLE = Path(__file__).with_suffix('.txt')
SHAPE = re.compile(r'(?<![\w-])[A-ZÄÖÜ][a-zäöüß]{2,}-[A-ZÄÖÜ][a-zäöüß]{2,}(?![\w-])')


def attestations(texts):
    hits = Counter()
    for sentence in dict.fromkeys(texts):
        hits.update(set(SHAPE.findall(sentence)))
    return hits


def eligible(names, entries):
    complete = set()
    areas = defaultdict(list)
    for fields in entries:
        if (fields[6] != 'P' or fields[7] in {'PPLH', 'PPLQ'} or
                fields[8] not in {'DE', 'AT', 'CH', 'LI'}):
            continue
        base = fields[1]
        complete.add(base)
        complete.update(alt for alt in fields[3].split(',') if base in alt.split('-'))
        areas[base].append(((fields[8], *fields[10:13]), fields[7]))
    for name, count in names.items():
        if count < 2 or not double_name(name):
            continue
        left, right = name.split('-')
        if left == right:
            continue
        if name in complete or any(a == b and kind == 'PPLX'
                                   for a, _ in areas.get(left, ())
                                   for b, kind in areas.get(right, ())):
            yield name


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('cities', type=Path)
    parser.add_argument('news', type=Path)
    args = parser.parse_args()
    verify(args.cities, SHA)
    verify(args.news, NEWS)
    hits = attestations(training(args.news))
    with ZipFile(args.cities) as z, z.open('cities500.txt') as raw:
        rows = (line.split('\t') for line in TextIOWrapper(raw, encoding='utf8'))
        allowed = set(eligible(hits, rows))
    review = TABLE.read_text(encoding='utf8').splitlines()
    if review != sorted(set(review)) or set(review) - allowed:
        parser.error(f'Check inventory and evidence for {sorted(set(review) - allowed)}')
    print(len(review), 'reviewed district and double names')


if __name__ == '__main__':
    main()
