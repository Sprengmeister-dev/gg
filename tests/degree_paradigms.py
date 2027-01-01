"""Audit degree allomorphs in the generated GG against lexical predicates.

Run separately from regression.py. Consult the derivation when an unrelated
homonym can cover the same spelling.
"""
import argparse
from collections import defaultdict
from pathlib import Path
import re

from coord_root import SENTENCE_ROOTS
from regression import parse

ROOT = Path(__file__).resolve().parents[1]


def entries(source, cls):
    pattern = (r':= adj-non-prd-le &\s+\[ MORPH.LIST.FIRST.STEM < "(\w+)" >,\s+'
               r'SYNSEM.LKEYS \[ KEYREL "([^"]+)",\s+KEYSORT \w+,\s+MCLASS '
               + re.escape(cls) + r'\s')
    groups = defaultdict(set)
    for lemma, relation in re.findall(pattern, (ROOT / source).read_text(encoding='utf8')):
        groups[lemma].add(relation)
    if not groups:
        raise ValueError(f'Missing adjectives in {source}')
    return groups


def check(ace, image, words, endings):
    failures = []
    for ending, expected in endings:
        sentences = [f'Das {word}{ending} Haus ist groß.' for word in words]
        # ACE exits with 255 when every input fails, including an
        # entirely correct negative batch. Check a positive sentinel.
        rows = parse(ace, image, [*sentences, 'Peter schläft.'],
                     roots=SENTENCE_ROOTS, trees=True)
        if not rows.pop():
            raise AssertionError('Missing positive control')
        for s, readings, preds in zip(sentences, rows, words.values()):
            if any(pred in r for r in readings for pred in preds) != expected:
                failures.append(s)
    print(f'{len(words)} stems, {len(words)*len(endings)} forms, {len(failures)} failures')
    return failures


if __name__ == '__main__':
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('image', type=Path)
    parser.add_argument('--ace', type=Path, required=True)
    parser.add_argument('--only', choices=('st', 'est'))
    args = parser.parse_args()
    errors = []
    if args.only != 'st':
        words = entries('wiktionary.tdl', 'aclass-est-comp')
        errors += check(args.ace, args.image, words, [('ere', True), ('este', True), ('ste', False)])
    if args.only != 'est':
        words = {w: ps for w, ps in entries('lexicon.tdl', 'aclass-st-comp').items()
                 if w.endswith('ell')}
        if 'schnell' not in words:
            raise ValueError('Missing regular class for schnell')
        errors += check(args.ace, args.image, words, [('ere', True), ('ste', True), ('este', False)])
    if errors:
        raise SystemExit('\n'.join(errors))
