"""Find bare singular PP + verb candidates for lexicographic review in HDT.

The preposition's predicted case is evidence, never the case specification
of a generated entry. Adjuncts also occur in this table. An object label
is a surface observation only, especially with an infinitive or a passive.
"""
import argparse
import csv
import re
import sys
from collections import Counter, defaultdict
from pathlib import Path


def candidates(tokens):
    by_id = {t[0]: t for t in tokens}
    children = defaultdict(list)
    for t in tokens:
        children[t[6]].append(t)
    for i, form, lemma, _, tag, feats, head, rel, *_ in tokens:
        if tag != 'NN' or rel != 'obl' or 'Number=Sing' not in feats:
            continue
        if form != lemma or not form.istitle():
            continue
        deps = children[i]
        if len(deps) != 1 or deps[0][4] != 'APPR' or deps[0][7] != 'case':
            continue
        case = re.search(r'Case=(\w+)', deps[0][5])
        v = by_id.get(head)
        if not case or not v or v[3] != 'VERB':
            continue
        args = children[head]
        if any(t[7] in ('ccomp', 'xcomp', 'expl:pv', 'iobj', 'aux:pass')
               or t[4] == 'PRF' for t in args):
            continue
        objects = [t for t in args if t[7] == 'obj']
        parts = [t[1] for t in args if t[7] == 'compound:prt']
        if len(parts) > 1 or len(objects) > 1 or (objects and 'Case=Acc' not in objects[0][5]):
            continue
        verb = v[2]
        if parts and not verb.startswith(parts[0]):
            verb = parts[0] + verb
        yield deps[0][2], lemma, case[1], verb, 'Acc' if objects else '-'


def inventory(files):
    counts = Counter()
    seen = set()
    for path in files:
        for block in path.read_text(encoding='utf8').split('\n\n'):
            if '\tAPPR\t' not in block:
                continue
            tokens = [line.split('\t') for line in block.splitlines()
                      if line.split('\t', 1)[0].isdigit()]
            key = tuple(t[1] for t in tokens)
            if key not in seen:
                seen.add(key)
                counts.update(set(candidates(tokens)))
    return counts


if __name__ == '__main__':
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('training', nargs='+', type=Path)
    rows = inventory(parser.parse_args().training)
    out = csv.writer(sys.stdout, delimiter='\t', lineterminator='\n')
    out.writerow(('count', 'preposition', 'noun', 'case', 'verb', 'object'))
    for key, count in sorted(rows.items(), key=lambda pair: (-pair[1], pair[0])):
        out.writerow((count, *key))
