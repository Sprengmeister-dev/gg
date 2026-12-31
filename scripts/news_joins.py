"""Select productive feminine s-joins using attested heads in Leipzig 2022."""
import argparse
from collections import Counter, defaultdict
from pathlib import Path
import re

from news_family_names import training

ROOT = Path(__file__).resolve().parents[1]
TARGET = ROOT / 'compound-inflr.tdl'
LABEL = ';;; Feminine deverbal and abstract s-joins from scripts/news_joins.py.'
WORD = re.compile(r'(?<!\w)([A-ZÄÖÜ][a-zäöüß]{2,30}?(?:ung|heit|keit|schaft|ität|ion))s'
                  r'([a-zäöüß]{4,32})\b')
LEX = re.compile(r' := (?:[\w-]*noun-le|evidence-(?:content|count)-le|topic-classifier-le|nc-[piq]+-(?:count|abstract|evidence|mass|process|title|nonindividual-noun-base)-le) &\s+\[ MORPH.LIST.FIRST.STEM < "(\w+)" >,'
                 r'\s+SYNSEM.LKEYS \[([^]]*?)KEYREL "(_[^"]+_n_rel)"')


def nouns():
    heads = defaultdict(set)
    for name in ('lexicon.tdl', 'supplement.tdl', 'wiktionary.tdl'):
        for entry in (ROOT/name).read_text(encoding='utf8').split('\n\n'):
            m = LEX.search(entry)
            if m and len(m[1]) >= 4:
                female = bool(re.search(r'KEYAGR c-[ns]-f,', m[2]))
                heads[m[1].lower()].add((m[3], female))
    return heads


def joins(lines, heads, existing):
    evidence = defaultdict(Counter)
    for text in dict.fromkeys(lines):
        for base, right in set(WORD.findall(text)):
            word = base.lower()
            if word in existing or word+'s' in existing or right not in heads:
                continue
            if len(heads.get(word, ())) != 1 or not next(iter(heads[word]))[1]:
                continue
            evidence[word][right] += 1
    for word, counts in sorted(evidence.items()):
        if len(counts) >= 4 and sum(counts.values()) >= 10:
            yield word+'s', next(iter(heads[word]))[0]


def render(inventory):
    return LABEL+'\n'+''.join(
        f'\nnn-{form}_infl_rule :=\n%prefix (* {form})\n'
        f' compound-stem-lrule & [ C-CONT.RELS.LIST.REST.FIRST.PRED "{pred}" ].\n'
        for form, pred in inventory)


if __name__ == '__main__':
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('archive', type=Path)
    parser.add_argument('--write', action='store_true')
    args = parser.parse_args()
    current = TARGET.read_text(encoding='utf8')
    base = current.partition(LABEL)[0].rstrip()+'\n\n'
    old = set(re.findall(r'%prefix \(\* ([^ ]+)\)', base))
    inventory = list(joins(training(args.archive), nouns(), old))
    if not inventory:
        parser.error('No training evidence')
    revised = base + render(inventory)
    if args.write:
        TARGET.write_text(revised, encoding='utf8')
    elif revised != current:
        parser.error('Check new inventory before regenerating')
    print(len(inventory), 'productive s-joins')
