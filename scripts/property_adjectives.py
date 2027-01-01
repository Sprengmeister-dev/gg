"""Validate the reviewed adjective inventory against English Wiktionary.

The small inventory file records lexicographic decisions, not copied
sentences. The generated component is loaded in the same GG lexicon.
"""
import argparse
from collections import defaultdict
from hashlib import sha256
import gzip
import json
from pathlib import Path
import re
from urllib.parse import quote

ROOT = Path(__file__).resolve().parents[1]
SOURCE = 'e16ea346863a1d0bc9e0533f83015b3847ec8b0a065ad2620b76a19bb005b520'
TABLE = ROOT / 'scripts/property_adjectives.tsv'
OUTPUT = ROOT / 'property-adjectives.tdl'
CASES = 'nominative accusative dative genitive'.split()
GENDERS = 'masculine feminine neuter plural'.split()
# A hyphen marks the bare -e ending. The index order is M, F, N, Pl.
PARADIGMS = {
    'strong': ('r-s-', 'n-s-', 'mrmn', 'nrnr'),
    'mixed': ('r-sn', 'n-sn', 'nnnn', 'nnnn'),
    'weak': ('---n', 'n--n', 'nnnn', 'nnnn'),
}


def inventory(rows):
    items = {}
    for line in rows:
        if line.startswith('#'):
            continue
        lemma, use, degree = line.strip().split('\t')
        if (lemma in items or not re.fullmatch('[a-zäöüß]{3,}', lemma)
                or use not in ('A', 'P', 'AP') or degree not in ('pos', 'st')):
            raise ValueError(line)
        items[lemma] = (use, degree)
    return items


def valid(row, use, degree):
    lemma = row['word']
    if row['pos'] != 'adj' or not row.get('senses'):
        return False
    if any('form-of' in s.get('tags', []) for s in row['senses']):
        return False
    slots = defaultdict(set)
    base = set()
    for f in row.get('forms', []):
        tags = set(f.get('tags', []))
        if tags.intersection(('comparative', 'superlative')):
            if len(tags) == 1:
                base.add(f['form'])
            continue
        if 'predicative' in tags:
            slots['pred'].add(f['form'])
        for series in tags.intersection(PARADIGMS):
            for case in tags.intersection(CASES):
                for gender in tags.intersection(GENDERS):
                    slots[series, case, gender].add(f['form'].split()[-1])
    for series, paradigm in PARADIGMS.items():
        for case, endings in zip(CASES, paradigm):
            for gender, last in zip(GENDERS, endings):
                if slots[series, case, gender] != {lemma + 'e' + last.strip('-')}:
                    return False
    if 'P' in use and slots['pred'] != {lemma}:
        return False
    return degree == 'pos' or base == {lemma+'er', 'am '+lemma+'sten'}


def verify(source, items):
    digest = sha256()
    with source.open('rb') as stream:
        for block in iter(lambda: stream.read(1 << 20), b''):
            digest.update(block)
    if digest.hexdigest() != SOURCE:
        raise ValueError('Check new dictionary version before updating the snapshot')
    pending = set(items)
    with gzip.open(source, 'rt', encoding='utf8') as stream:
        for line in stream:
            row = json.loads(line)
            lemma = row['word']
            if lemma in pending and valid(row, *items[lemma]):
                pending.remove(lemma)
    return sorted(pending)


# These predicate senses describe a disposition, classification or
# evaluation. License a selected predicate without deriving a free
# depictive. Independently reviewed event modifiers live in supplement.tdl.
SELECTED = frozenset("bombig einspurig enthaltsam frenetisch glamourös jagdbar mondän "
                     "rekursiv schauerlich sinnhaft undurchlässig".split())


def generate(items):
    yield ';;; English Wiktionary contributors via Kaikki/Wiktextract, CC BY-SA 4.0'
    yield ';;; https://creativecommons.org/licenses/by-sa/4.0/ adapted to GG types and morphology'
    yield ';;; Source SHA256 ' + SOURCE
    for lemma, (use, degree) in sorted(items.items()):
        cls = 'aclass-st' if degree == 'st' else 'aclass_-u_-s'
        yield ';;; https://en.wiktionary.org/wiki/' + quote(lemma) + '#German'
        for form in use:
            typ = 'adj-non-prd-le' if form == 'A' else 'adj-prd-le'
            if form == 'P' and lemma in SELECTED:
                typ = 'selected-property-le'
            yield f'property-{lemma}-{form.lower()} := {typ} &'
            yield f' [ MORPH.LIST.FIRST.STEM < "{lemma}" >,'
            yield f'   SYNSEM.LKEYS [ KEYREL "_{lemma}_a_rel", KEYSORT anything, MCLASS {cls} ],'
            yield '   TOKENS.+LIST *native-trait-list* ].'


def main():
    p = argparse.ArgumentParser(description=__doc__)
    p.add_argument('source', type=Path)
    p.add_argument('--check', action='store_true')
    args = p.parse_args()
    items = inventory(TABLE.read_text(encoding='utf8').splitlines())
    missing = verify(args.source, items)
    if missing or not items:
        raise SystemExit(f'Failed to validate {len(missing)} paradigms: {missing[:15]}')
    data = '\n'.join(generate(items)) + '\n'
    if args.check:
        if OUTPUT.read_text(encoding='utf8') != data:
            raise SystemExit('Adjective entries are out of date')
    else:
        OUTPUT.write_text(data, encoding='utf8')
    print(len(items), 'checked paradigms,', sum(len(u) for u, _ in items.values()), 'entries')


if __name__ == '__main__':
    main()
