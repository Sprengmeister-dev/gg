"""Rank clause-taking verb candidates in UD training files for manual review.

An xcomp and an accusative do not establish the controller. For example,
versprechen with a dative is compatible with subject control. A finite clause
may be an adjunct. Never generate lexical entries directly from this report.
"""
from collections import Counter, defaultdict
from pathlib import Path
import argparse
import csv
import sys


def frames(tokens):
    children = defaultdict(list)
    for t in tokens:
        children[t[6]].append(t)
    for v in tokens:
        if v[4] != 'VVFIN' or not v[2].isalpha():
            continue
        deps = children[v[0]]
        subjs = [d for d in deps if d[7].startswith('nsubj')]
        parts = [d[1].lower() for d in deps if d[7] == 'compound:prt']
        objects = [d for d in deps if d[7] in ('iobj', 'obj')]
        clauses = [d for d in deps if d[7] in ('xcomp', 'ccomp')]
        if len(subjs) != 1 or len(parts) > 1 or len(objects) > 1 or len(clauses) != 1:
            continue
        if any(d[4] == 'PRF' or d[7].startswith('expl') for d in deps):
            continue
        clause = clauses[0]
        marks = [d[2].lower() for d in children[clause[0]] if d[7] == 'mark']
        if clause[7] == 'xcomp' and (marks == ['zu'] or (not marks and clause[4] == 'VVIZU')):
            form = 'zu'
        elif clause[7] == 'ccomp' and marks == ['dass']:
            form = 'dass'
        else:
            continue
        case = '-'
        if objects:
            obj = objects[0]
            markers = [obj] + [d for d in children[obj[0]] if d[7] == 'det']
            cases = {f[5:] for d in markers for f in d[5].split('|') if f.startswith('Case=')}
            case = next(iter(cases)) if len(cases) == 1 else '?'
        lemma = ''.join(parts) + v[2].lower()
        yield (lemma, form, case), clause[2].lower()


def inventory(files):
    seen = set()
    counts = defaultdict(Counter)
    for file in files:
        for row in file.read_text(encoding='utf8').split('\n\n'):
            if '\txcomp\t' not in row and '\tccomp\t' not in row:
                continue
            tokens = [line.split('\t') for line in row.splitlines() if line.split('\t')[0].isdigit()]
            key = tuple(t[1] for t in tokens)
            if key in seen:
                continue
            seen.add(key)
            for name, head in set(frames(tokens)):
                counts[name][head] += 1
    return counts


if __name__ == '__main__':
    app = argparse.ArgumentParser(description=__doc__)
    app.add_argument('training', nargs='+', type=Path)
    rows = inventory(app.parse_args().training)
    out = csv.writer(sys.stdout, delimiter='\t', lineterminator='\n')
    out.writerow(('lemma', 'clause', 'object', 'count', 'distinct_heads'))
    for key, heads in sorted(rows.items(), key=lambda p: (-sum(p[1].values()), p[0])):
        out.writerow((*key, sum(heads.values()), len(heads)))
