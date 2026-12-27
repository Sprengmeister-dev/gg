"""Separate problems of two coordinated nominals from failures within either arm.

Use identical *external* cases. Replay a shared simple preposition for the
second arm, but never expand a contraction or copy a determiner. Do not
infer that a right conjunct must be independently grammatical in all contexts.
No synthetic sentence enters the coverage score.
"""
from collections import Counter
from itertools import islice
from pathlib import Path
import argparse
import json

from lexical_coverage import measure
from localize import align
from news_constituents import project
from news_coverage import SENTENCE_ROOTS, split


def probe(case, text, plural):
    if case in ('Nom', 'PP'):
        return text[0].upper() + text[1:] + (' arbeitet er.' if case == 'PP'
                                            else ' kommen.' if plural else ' kommt.')
    return {'Acc': 'Er kennt {}.', 'Dat': 'Er hilft {}.',
            'Gen': 'Der Name {} fehlt.'}[case].format(text)


def pairs(row):
    words = align(row)
    text = row['text']
    for head, word in words.items():
        if word['pos'] not in ('PROPN', 'NOUN') or word['rel'] not in {
                'nsubj', 'nsubj:pass', 'obj', 'iobj', 'nmod', 'obl'}:
            continue
        children = [i for i, t in words.items() if t['head'] == head and t['rel'] == 'conj']
        if len(children) != 1 or words[children[0]]['pos'] not in ('PROPN', 'NOUN'):
            continue
        other = children[0]
        group, second = project(words, head), project(words, other)
        if not group or not second:
            continue
        ids, a, b = group
        right, c, end = second
        if b != end or head >= right[0] or len(ids) > 18:
            continue
        if any(words[i]['pos'] in ('VERB', 'AUX', 'SCONJ') for i in ids):
            continue
        if any(mark in text[a:b] for mark in ',:;()[]„“”»«"'):
            continue
        if words[right[0]]['rel'] != 'cc' or words[right[0]]['head'] != other:
            continue
        marker = words[right[0]]['form'].lower()
        if marker not in ('und', 'sowie', 'oder') or len(right) < 2:
            continue
        before = [i for i in ids if i not in right]
        if before[-1] > right[0] or any(words[i]['rel'] == 'cc' for i in before + right[1:]):
            continue
        left = text[a:c].rstrip()
        rest = text[words[right[1]]['span'][0]:b]
        if not left or not rest or left.endswith('-'):
            continue
        case = 'Nom' if word['rel'].startswith('nsubj') else word['feats'].get('Case')
        kind = 'nominals'
        first = words[ids[0]]
        if first['rel'] == 'case' and first['pos'] == 'ADP' and first['head'] == head:
            case = 'PP'
            if words[right[1]]['rel'] == 'case':
                kind = 'parallel'
            elif words[ids[1]]['span'] == first['span']:
                continue
            else:
                kind = 'shared'
                rest = text[a:first['span'][1]] + ' ' + rest
        elif (any(words[i]['rel'] == 'case' and words[i]['head'] in (head, other) for i in ids)
              or case not in ('Nom', 'Acc', 'Dat', 'Gen') or (case != 'Nom' and a == 0)):
            continue
        if case == 'Nom' and marker == 'oder':
            continue  # agreement need not be plural
        def plural(i):
            return words[i]['feats'].get('Number') == 'Plur'
        yield dict(head=head, other=other, case=case, kind=kind, first=a, last=b,
                   probes=[probe(case, text[a:b], True), probe(case, left, plural(head)),
                           probe(case, rest, plural(other))])


def collect(dev, annotations, scores):
    for n, score in enumerate(scores):
        row = next(annotations, None)
        if (n >= len(dev) or not row or dev[n] != (row['id'], row['text']) or
                score['id'] != row['id'] or score.get('roots') != 'sentence'):
            raise ValueError('Expected matching development rows and sentence scores')
        if score['status'] in ('ok', 'zero'):
            for case in pairs(row):
                yield dict(id=row['id'], original=score['status'], **case)


def main():
    p = argparse.ArgumentParser(description=__doc__)
    for name in ('archive', 'annotations', 'scores', 'image', 'output'):
        p.add_argument(name, type=Path)
    p.add_argument('--ace', required=True)
    p.add_argument('--workers', type=int, default=2)
    p.add_argument('--memory', type=int, default=900)
    p.add_argument('--timeout', type=int, default=14)
    p.add_argument('--development', type=int, default=5000)
    args = p.parse_args()
    dev, _ = split(args.archive)
    with args.annotations.open(encoding='utf8') as ann, args.scores.open(encoding='utf8') as runs:
        cases = list(collect(dev, map(json.loads, ann), islice(map(json.loads, runs), args.development)))
    jobs = list(dict.fromkeys(s for c in cases for s in c['probes']))
    print(len(cases), 'pairs', len(jobs), 'distinct probes', flush=True)
    results = {jobs[r['id']]: r['status'] for r in
               measure(args, list(enumerate(jobs)), roots=SENTENCE_ROOTS)}
    counts = Counter()
    with args.output.open('x', encoding='utf8') as dest:
        for row in cases:
            statuses = [results[s] for s in row.pop('probes')]
            counts[(row['original'], *statuses)] += 1
            print(json.dumps(dict(row, results=statuses)), file=dest)
    print(counts)


if __name__ == '__main__':
    main()
