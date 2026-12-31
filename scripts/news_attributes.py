"""Recheck reviewed attribute stems against disjoint Leipzig 2022 news.

This verifies independent evidence, it does not infer parts of speech
from endings alone. No parser-time guessing and no 2023 input.
"""
import argparse
from collections import Counter, defaultdict
from pathlib import Path
import re

from news_family_names import NEWS, ROOT, training, verify

TABLE = Path(__file__).with_suffix('.txt')
TARGET = ROOT / 'news-attributes.tdl'
PAIR = re.compile(r'(?<![\w-])([a-zäöüß]{4,}?)(e[nrsm]?) ([A-ZÄÖÜ][a-zäöüß]{2,})(?![\w-])')


def reviewed():
    items = TABLE.read_text(encoding='utf8').splitlines()
    if items != sorted(set(items)) or any(not re.fullmatch('[a-zäöüß]{4,}', x) for x in items):
        raise ValueError('Invalid or duplicate adjective stem')
    return items


def evidence(items, sentences):
    endings = defaultdict(Counter)
    heads = defaultdict(set)
    selected = set(items)
    for sentence in dict.fromkeys(sentences):
        for stem, ending, head in set(PAIR.findall(sentence)):
            if stem in selected:
                endings[stem][ending] += 1
                heads[stem].add(head)
    for stem in items:
        if (len(endings[stem]) < 2 or len(heads[stem]) < 2 or
                sum(endings[stem].values()) < 3):
            raise ValueError(f'Insufficient evidence for {stem}')


def render(items):
    return (';;; Reviewed attributive uses only. See scripts/news_attributes.py.\n'
            ';;; Source for distributional evidence: Leipzig deu_news_2022_1M.\n' +
            ''.join(f'''news-attribute-{stem} := adj-non-prd-le &
 [ MORPH.LIST.FIRST.STEM < "{stem}" >,
   SYNSEM.LKEYS [ KEYREL "_{stem}_a_rel", KEYSORT anything, MCLASS aclass_-u_-s ],
   TOKENS.+LIST *native-trait-list* ].
''' for stem in items))


if __name__ == '__main__':
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('archive', type=Path)
    parser.add_argument('--write', action='store_true')
    args = parser.parse_args()
    verify(args.archive, NEWS)
    inventory = reviewed()
    evidence(inventory, training(args.archive))
    expected = render(inventory)
    if args.write:
        TARGET.write_text(expected, encoding='utf8')
    elif TARGET.read_text(encoding='utf8') != expected:
        parser.error('Regenerate the reviewed inventory with --write')
    print(len(inventory), 'independently attested attributes')
