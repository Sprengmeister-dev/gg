"""Extract candidates for lexicographic review from UD German HDT train.

The result is evidence for a simple transitive use, never a declaration
of optionality or a license to change the grammar automatically.
"""
import argparse
from collections import defaultdict
import csv
import hashlib
import itertools
from pathlib import Path


def observations(path):
    with path.open(encoding='utf8') as src:
        tokens = []
        for line in itertools.chain(src, ['\n']):
            if line.startswith('# text = '):
                digest = hashlib.sha256(line[9:].encode()).digest()
            elif line.startswith('# sent_id = '):
                key = line[12:].strip()
            elif line[0].isdigit():
                t = line.rstrip().split('\t')
                if t[0].isdigit():
                    tokens.append(t)
            elif not line.strip() and tokens:
                children = defaultdict(list)
                for t in tokens:
                    children[t[6]].append(t)
                for v in tokens:
                    if v[3] != 'VERB' or v[4] != 'VVFIN' or not v[2].islower():
                        continue
                    deps = children[v[0]]
                    if any(t[7] not in ('obj', 'nsubj', 'punct', 'advmod', 'compound:prt',
                                        'mark', 'cc') for t in deps):
                        continue
                    objects = [t for t in deps if t[7] == 'obj']
                    particles = [t[1] for t in deps if t[7] == 'compound:prt']
                    if (len(objects) != 1 or len(particles) > 1 or
                            sum(t[7] == 'nsubj' for t in deps) != 1):
                        continue
                    obj = objects[0]
                    if obj[3] != 'NOUN' or any(t[7] == 'case' for t in children[obj[0]]):
                        continue
                    agr = [obj] + [t for t in children[obj[0]] if t[7] in ('det', 'amod')]
                    if not any('Case=Acc' in t[5] for t in agr):
                        continue
                    if any('Case=' in t[5] and 'Case=Acc' not in t[5] for t in agr):
                        continue
                    yield ''.join(particles)+v[2], obj[2], v[1], key, digest
                tokens = []


def main():
    p = argparse.ArgumentParser(description=__doc__)
    p.add_argument('output', type=Path)
    p.add_argument('train', type=Path, nargs='+')
    args = p.parse_args()
    evidence = defaultdict(dict)
    for path in args.train:
        for verb, obj, form, key, digest in observations(path):
            evidence[verb].setdefault(digest, (obj, form, key))
    with args.output.open('x', encoding='utf8') as f:
        out = csv.writer(f, delimiter='\t', lineterminator='\n')
        out.writerow(['lemma', 'distinct_texts', 'objects', 'forms', 'source_ids'])
        for verb, hits in sorted(evidence.items()):
            nouns, forms, ids = zip(*hits.values())
            out.writerow([verb, len(hits), len(set(nouns)), len(set(forms)), ' '.join(ids)])


if __name__ == '__main__':
    main()
