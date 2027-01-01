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


# Lexical blocking applies only to an adjacent pair with an independently
# licensed, conventional meaning. Do not impose longest-match on arbitrary
# German compounds. Each pair is checked against the actual grammar.
LEXICAL_UNITS = (
    ('bild', 'schirm'), ('schnee', 'fall'), ('kinder', 'garten'),
    ('flug', 'hafen'), ('kunst', 'stoff'), ('kraft', 'stoff'),
    ('grund', 'schul'), ('musik', 'schul'), ('bundes', 'polizei'),
    ('landes', 'liga'), ('strom', 'preis'),
    ('hand', 'werk'), ('daten', 'bank'), ('lebens', 'mittel'),
    ('regen', 'bogen'), ('motor', 'rad'), ('spiel', 'waren'),
)


def block_reanalysis(source):
    marks = defaultdict(list)
    prefixes = set(re.findall(r'%prefix \(\* (\w+)\)', source))
    for first, last in LEXICAL_UNITS:
        if not {first, last, first + last} <= prefixes:
            raise ValueError(f'Missing lexical unit or constituent {first}+{last}')
        feature = '--J-' + first.upper()
        marks[first].append(f'ARGS.FIRST.--NN-EDGE.{feature} +')
        marks[last].append(f'--NN-EDGE.{feature} -')
    # The stored unit Datenbank also blocks rebracketing as
    # Daten + Banken + X, where Banken denotes financial institutions.
    marks['banken'].append('--NN-EDGE.--J-DATEN -')
    # The corresponding institutional nouns select Banken, never Bänke.
    for first in ('investitions', 'volks'):
        marks[first].append('ARGS.FIRST.--NN-EDGE.--J-BENCH +')
    pattern = (r'(%prefix \(\* (\w+)\)\s+compound-stem-lrule & '
               r'\[ C-CONT.RELS.LIST.REST.FIRST.PRED "[^"]+" \])'
               r'(?: & \[ (?:ARGS.FIRST.)?--NN-EDGE[^\]]+\])?\.')
    def mark(match):
        paths = marks.get(match[2])
        return match[1] + (' & [ ' + ', '.join(paths) + ' ]' if paths else '') + '.'
    return re.sub(pattern, mark, source)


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
    return block_reanalysis('\n'.join(out)+'\n\n'+LABEL+tail)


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
