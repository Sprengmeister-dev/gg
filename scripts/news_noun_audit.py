"""Cross-check explicitly marked German noun genders and flag empty paradigms.

This report does not update the lexicon. Two language editions of the
same dictionary may share sources. HDT is an additional diagnostic.
"""
import argparse
from collections import defaultdict
import csv
import gzip
import json
from pathlib import Path
import re
import sys

from news_family_names import verify
from property_adjectives import SOURCE
from wiktionary import BLOCKED, GENDERS, ROOT, entries

ENTRY = re.compile(
    r'([\w-]+) := ([\w-]*noun[\w-]*-le) &\s*\[ MORPH.LIST.FIRST.STEM < "([A-ZÄÜÖ][a-züäöß]+)" >,'
    r'\s*SYNSEM.LKEYS \[ [^\]]*?KEYAGR c-([ns])-([mfng]),\s*KEYREL "(_[^"]+_n_rel)",'
    r'[^\]]*?(?:MCLASS ([^\s]+) )?\],')
HDT = dict(Masc='m', Fem='f', Neut='n')


def candidates(text):
    lexicon = defaultdict(list)
    for block in text.split('\n\n'):
        match = ENTRY.match(block)
        if match:
            key, _, word, _, gender, pred, cls = match.groups()
            lexicon[word].append((key, gender, pred, cls))
    return {w: rows[0] for w, rows in lexicon.items() if len(rows) == 1}


def observe(folder, targets):
    de, en, treebank = [defaultdict(set) for _ in range(3)]
    for word, pos, tags, *_ in entries():
        if word in targets and pos == 'noun' and not set(tags) & BLOCKED:
            de[word].update(GENDERS[t] for t in tags if t in GENDERS)
    source = folder / 'german-en.jsonl.gz'
    verify(source, SOURCE)
    with gzip.open(source, 'rt', encoding='utf8') as stream:
        for line in stream:
            row = json.loads(line)
            word = row['word']
            if word in targets and row.get('pos') == 'noun':
                for sense in row.get('senses', ()):
                    tags = set(sense.get('tags', ()))
                    if not tags & BLOCKED:
                        en[word].update(GENDERS[t] for t in tags if t in GENDERS)
    for shard in ('a-1', 'a-2', 'b-1', 'b-2'):
        with (folder / f'hdt-{shard}.conllu').open(encoding='utf8') as stream:
            for line in stream:
                cols = line.split('\t')
                if (len(cols) >= 6 and cols[3] == 'NOUN' and cols[2] in targets
                        and 'Number=Sing' in cols[5]):
                    treebank[cols[2]].update(v for k, v in HDT.items() if 'Gender='+k in cols[5])
    return de, en, treebank


def decide(current, observations):
    values = set().union(*observations)
    if len(values) == 1 and current not in values and sum(map(bool, observations)) >= 2:
        return next(iter(values))


def main():
    p = argparse.ArgumentParser(description=__doc__)
    p.add_argument('folder', type=Path)
    p.add_argument('--lexicon', type=Path, default=ROOT / 'lexicon.tdl')
    args = p.parse_args()
    lexicon = candidates(args.lexicon.read_text(encoding='utf8'))
    sources = observe(args.folder, lexicon)
    writer = csv.writer(sys.stdout, delimiter='\t', lineterminator='\n')
    writer.writerow(['word', 'previous', 'gender', 'sources', 'predicate', 'class'])
    for word, (_, gender, pred, cls) in sorted(lexicon.items()):
        observed = [table[word] for table in sources]
        proposed = decide(gender, observed)
        if proposed:
            writer.writerow([word, gender, proposed,
                             ''.join('+' if s else '-' for s in observed), pred, cls or '-'])


if __name__ == '__main__':
    main()
