"""Isolate projected nominal and PP subtrees in case-sensitive diagnostic frames.

The probes are separate from measured coverage. An incorrect dependency or
a selectional restriction in a carrier frame can give a false alarm. Always
measure the same probes on successful controls before interpreting a class.
"""
from collections import Counter, defaultdict
from itertools import islice
from pathlib import Path
import argparse
import json

from lexical_coverage import measure
from localize import align
from news_coverage import SENTENCE_ROOTS, split


def project(words, root):
    children = defaultdict(list)
    for i, word in words.items():
        if word['pos'] != 'PUNCT':
            children[word['head']].append(i)
    todo, seen = [root], set()
    while todo:
        i = todo.pop()
        if i in seen:
            raise ValueError('Cyclic projection')
        seen.add(i)
        todo.extend(children[i])
    a, b = min(seen), max(seen)
    first, last = words[a]['span'][0], words[b]['span'][1]
    # Require whole tokens, including both parts of contracted prepositions.
    if any(i not in seen and w['pos'] != 'PUNCT' and
           w['span'][0] < last and first < w['span'][1] for i, w in words.items()):
        return None
    return sorted(seen), first, last


def carriers(row):
    words = align(row)
    for i, w in words.items():
        if w['pos'] not in ('NOUN', 'PROPN') or w['rel'] not in (
                'nsubj', 'nsubj:pass', 'obj', 'obl', 'nmod', 'iobj'):
            continue
        result = project(words, i)
        if not result:
            continue
        ids, a, b = result
        if not 2 <= len(ids) <= 10:
            continue
        group = [words[k] for k in ids]
        if any(v['pos'] in ('VERB','AUX','SCONJ') for v in group):
            continue
        phrase = row['text'][a:b]
        if any(c in phrase for c in '()[]:;„“”»«"'):
            continue
        relations = {v['rel'] for v in group}
        if group[0]['pos'] == 'ADP' and group[0]['rel'] == 'case':
            frame = 'PP'
            test = '{} arbeitet er.'
        elif 'case' in {v['rel'] for v in group if v['head'] == i}:
            continue
        else:
            frame = w['feats'].get('Case')
            if w['rel'].startswith('nsubj'):
                frame = 'Nom'
            if frame not in ('Nom','Acc','Gen','Dat'):
                continue
            if frame == 'Nom':
                plural = w['feats'].get('Number') == 'Plur' or any(
                    v['form'].lower() in ('und', 'sowie') for v in group)
                test = '{} kommen.' if plural else '{} kommt.'
            else:
                # Keep the constituent in its original capitalization context.
                if a == 0:
                    continue
                test = {'Acc':'Er kennt {}.', 'Dat':'Er hilft {}.', 'Gen':'Der Name {} fehlt.'}[frame]
        if test.startswith('{}'):
            phrase = phrase[:1].upper()+phrase[1:]
        kinds = sorted(relations.intersection({'conj', 'appos', 'flat', 'flat:name', 'amod',
                                                'nummod', 'nmod', 'compound', 'det'}))
        yield dict(head=i, first=a, last=b, frame=frame, kinds=kinds, probe=test.format(phrase))


def probes(dev, annotations, scores):
    for n, score in enumerate(scores):
        row = next(annotations, None)
        if (n >= len(dev) or not row or dev[n] != (row['id'], row['text']) or
                score['id'] != row['id'] or score.get('roots') != 'sentence'):
            raise ValueError('Expected sentence measurements and annotations on the same development prefix')
        if score['status'] in ('zero', 'ok'):
            for case in carriers(row):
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
    with args.scores.open() as scores, args.annotations.open() as annotations:
        cases = list(probes(dev, map(json.loads, annotations),
                            islice(map(json.loads, scores), args.development)))
    jobs = list(dict.fromkeys(c['probe'] for c in cases))
    index = {s:i for i,s in enumerate(jobs)}
    print('projections',len(cases),'unique',len(jobs),flush=True)
    by_job = defaultdict(list)
    for c in cases:
        by_job[index[c.pop('probe')]].append(c)
    counts = Counter()
    with args.output.open('x', encoding='utf8') as dest:
        for r in measure(args, list(enumerate(jobs)), roots=SENTENCE_ROOTS):
            for case in by_job.pop(r['id']):
                counts[case['original'],r['status']] += 1
                print(json.dumps(dict(case, result=r['status'])),file=dest,flush=True)
            if r['id'] % 500 == 499:
                print(r['id']+1,counts,flush=True)
    print(counts)


if __name__ == '__main__':
    main()
