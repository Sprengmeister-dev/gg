"""Tabulate direct nominal clause dependencies in CoNLL-U training files.

Use the German HDT training partitions. No sentence text or automatic
lexicon decisions are produced. Report a separate row for each UD label.
"""
import argparse
from collections import Counter, defaultdict
from pathlib import Path


def observe(tokens):
    heads = {t[0]: t for t in tokens}
    markers = defaultdict(list)
    for t in tokens:
        if t[7] == 'mark' or t[4] == 'PTKZU':
            markers[t[6]].append(t[1])
    for t in tokens:
        head = heads.get(t[6])
        if not head or head[3] != 'NOUN' or t[7] not in ('acl', 'ccomp', 'xcomp'):
            continue
        kind = '-'.join(markers[t[0]]) or ('zu' if t[4] == 'VVIZU' else '')
        if kind in ('zu', 'dass', 'ob'):
            yield t[7], kind, head[2]


def counts(lines):
    result = Counter()
    tokens = []
    for line in lines:
        if not line.strip():
            result.update(observe(tokens))
            tokens.clear()
        elif line.partition('\t')[0].isdigit():
            tokens.append(line.rstrip('\n').split('\t'))
    result.update(observe(tokens))
    return result


if __name__ == '__main__':
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('files', nargs='+', type=Path)
    args = parser.parse_args()
    total = Counter()
    for path in args.files:
        with path.open(encoding='utf8') as stream:
            total.update(counts(stream))
    print('dependency', 'marker', 'lemma', 'count', sep='\t')
    for key, n in sorted(total.items()):
        print(*key, n, sep='\t')
