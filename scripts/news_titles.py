"""Count candidates for occupational titles. No name pairs leave this script.

The right context is only a signal. A title requires manual validation
of the common-noun sense and its syntactic use before lexicon entry.
"""
import argparse
import csv
from collections import defaultdict
from pathlib import Path
import re

from news_family_names import NEWS, given_names, training, verify

CANDIDATE = re.compile(r'(?<!\w)([A-ZÄÖÜ][a-zäöüß-]+|[A-Z]{2,6}) '
                       r'([A-ZÄÖÜ][\w-]{2,}) ([A-ZÄÖÜ][\w-]{2,})(?=\s|[.,:;!?-])')


def distribution(lines, names):
    pairs = defaultdict(set)
    for line in lines:
        for title, first, last in CANDIDATE.findall(line):
            if first in names:
                pairs[title].add((first, last))
    return {title: len(group) for title, group in pairs.items() if len(group) >= 3}


# Use overlapping triples so preceding capitals do not hide an office.
# Evidence is checked only for reviewed lemmas. A matching name sequence
# does not, by itself, license a new title.
COMPOUND = re.compile(r'(?<![\w-])([A-ZÄÖÜ][a-zäöüß]{2,}) '
                      r'(?=([A-ZÄÖÜ][\w-]{2,}) ([A-ZÄÖÜ][a-zäöüß-]{2,})(?=[ .,?!:;]))')


def compound_evidence(lines, names, titles):
    groups = defaultdict(set)
    for line in lines:
        for title, first, last in COMPOUND.findall(line):
            if title in titles and first in names:
                groups[title].add((first, last))
    return {w:len(groups[w]) for w in titles}


if __name__ == '__main__':
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('archive', type=Path)
    parser.add_argument('--check-compounds', action='store_true')
    args = parser.parse_args()
    archive = args.archive
    verify(archive, NEWS)
    if args.check_compounds:
        from occupation_titles import TABLE
        with TABLE.open(encoding='utf8') as src:
            records = {r['title']:int(r['distinct_pairs'])
                       for r in csv.DictReader(src, delimiter='\t')}
        if compound_evidence(training(archive), given_names(), records) != records:
            raise ValueError('Check occupation_compounds.tsv')
        print(len(records), 'verified titles')
        raise SystemExit()
    candidates = distribution(training(archive), given_names())
    for word in sorted(candidates, key=lambda w: (-candidates[w], w)):
        print(word, candidates[word], sep='\t')
