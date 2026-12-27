"""Verify reviewed left forms against a disjoint year of German news.

The input contains GG stems, licensed combining forms and their predicates.
No productive form is inferred from a single novel spelling at parse time.
Repeated occurrences of different inflections count as a single right lemma.
"""
import argparse
from collections import Counter, defaultdict
from pathlib import Path
import re

from news_family_names import training
from news_joins import LABEL, TARGET, nouns

MARK = ';;; Additional nominal combining forms from scripts/nominal_families.py.'
SOURCE = Path(__file__).with_suffix('.tsv')
WORD = re.compile(r'(?<![\w-])[A-ZÄÖÜ][a-zäöüß]{7,40}(?![\w-])')


def selections():
    forms = {}
    for line in SOURCE.read_text(encoding='utf8').splitlines():
        stem, form, pred, minimum = line.split('\t')
        if form in forms or not form.isalpha() or form.lower() != form:
            raise ValueError(f'Invalid or duplicate form {form}')
        forms[form] = (stem, pred, int(minimum))
    return forms


def validate(archive, forms):
    entries = nouns()
    heads = defaultdict(set)
    for stem in entries:
        heads[stem].add(stem)
    with (TARGET.parent / 'wiktionary.tab').open(encoding='utf8') as src:
        for row in src:
            if ' nx-dict' in row:
                surface, _, stem = row.split()
                base = stem.split('~')[0]
                if base in entries:
                    heads[surface].add(base)
    observed = defaultdict(Counter)
    for text in dict.fromkeys(training(archive)):
        for word in set(WORD.findall(text)):
            word = word.lower()
            for pos in range(4, len(word) - 3):
                if word[:pos] not in forms:
                    continue
                right = heads.get(word[pos:])
                if right and len(right) == 1:
                    observed[word[:pos]][next(iter(right))] += 1
    for form, (stem, pred, minimum) in forms.items():
        if {key for key, _ in entries.get(stem, ())} != {pred}:
            raise ValueError(f'Check nominal predicate of {stem}')
        counts = observed[form]
        if len(counts) < minimum or sum(counts.values()) < 10:
            raise ValueError(f'Insufficient evidence for {form}')


def render(source, forms):
    base, boundary, more = source.partition(MARK)
    before, sep, tail = (more if boundary else base).partition(LABEL)
    if not sep:
        raise ValueError('Missing s-join inventory')
    left = (base if boundary else before).rstrip()
    frozen = set(re.findall(r'%prefix \(\* ([^ ]+)\)', left + tail))
    out = [left, '', MARK]
    for form, (stem, pred, _) in sorted(forms.items()):
        if form in frozen or stem in frozen or stem+'s' in frozen:
            raise ValueError(f'Check competing composition form for {stem}')
        out.extend(['', f'nn-{form}_infl_rule :=', f'%prefix (* {form})',
                    f' compound-stem-lrule & [ C-CONT.RELS.LIST.REST.FIRST.PRED "{pred}" ].'])
    return '\n'.join(out)+'\n\n'+LABEL+tail


if __name__ == '__main__':
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('archive', type=Path)
    parser.add_argument('--write', action='store_true')
    args = parser.parse_args()
    inventory = selections()
    current = TARGET.read_text(encoding='utf8')
    updated = render(current, inventory)
    validate(args.archive, inventory)
    if args.write:
        TARGET.write_text(updated, encoding='utf8')
    elif current != updated:
        parser.error('Regenerate the reviewed inventory with --write')
    print(len(inventory), 'verified nominal combining forms')
