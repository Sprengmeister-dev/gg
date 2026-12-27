"""Find recurring reflexive frames for manual lexical review in HDT train.

Require a finite third-person verb and an overt subject in a clause with a
single reflexive. Keep PP case from the preposition, without treating its
presence as evidence of obligatory valence. Deduplicate by sentence text.
"""

import argparse
from collections import Counter, defaultdict
import csv
from pathlib import Path
import sys


def frames(tokens):
    children = defaultdict(list)
    for t in tokens:
        children[t[6]].append(t)
    for v in tokens:
        if (v[4] != 'VVFIN' or 'Person=3' not in v[5] or not v[2].islower()
                or not v[2].isalpha()):
            continue
        deps = children[v[0]]
        if sum(t[7] == 'nsubj' for t in deps) != 1:
            continue
        reflexives = [t for t in deps if t[4] == 'PRF' and t[1] == 'sich']
        particles = [t[1] for t in deps if t[7] == 'compound:prt']
        if len(reflexives) != 1 or len(particles) > 1:
            continue
        other = []
        for o in deps:
            if o in reflexives or o[7] in ('nsubj', 'punct', 'advmod', 'compound:prt', 'cc', 'mark'):
                continue
            cases = [t for t in children[o[0]] if t[7] == 'case' and t[4]=='APPR']
            if len(cases) == 1 and o[7] == 'obl':
                prep = cases[0]
                case = next((f[5:] for f in prep[5].split('|') if f.startswith('Case=')), '?')
                other.append(prep[2].lower() + '-' + case)
            else:
                other.append(o[7])
        yield (v[2], ''.join(particles), '+'.join(sorted(other)) or '-'), v[1].lower()


def evidence(paths):
    counts = defaultdict(Counter)
    seen = set()
    for path in paths:
        for block in path.read_text(encoding='utf8').split('\n\n'):
            if '\tPRF\t' not in block:
                continue
            tokens = [line.split('\t') for line in block.splitlines() if line.split('\t', 1)[0].isdigit()]
            key = tuple(t[1] for t in tokens)
            if key in seen:
                continue
            seen.add(key)
            for frame, form in set(frames(tokens)):
                counts[frame][form] += 1
    return counts


def main():
    app = argparse.ArgumentParser(description=__doc__)
    app.add_argument('training', type=Path, nargs='+')
    app.add_argument('--minimum', type=int, default=4)
    args = app.parse_args()
    rows = evidence(args.training)
    out = csv.writer(sys.stdout, delimiter='\t', lineterminator='\n')
    out.writerow(('lemma','particle','context','count','finite'))
    for frame, forms in sorted(rows.items(), key=lambda kv: (-sum(kv[1].values()), kv[0])):
        n = sum(forms.values())
        if n >= args.minimum:
            out.writerow((*frame, n, ' '.join(sorted(forms))))


if __name__ == '__main__':
    main()
