"""Test projected simple German verb frames in isolation.

These are diagnostic sentences, never replacements in the benchmark.
An unexpressed PP or a lexically selected complement may be obligatory.
For ambiguous object labels, try the two structural case hypotheses
separately. Keep all results, including failures on successful controls.
"""
import argparse
from collections import Counter, defaultdict
from itertools import islice
import json
from pathlib import Path

from lexical_coverage import measure
from news_coverage import SENTENCE_ROOTS, split


def skeletons(tokens):
    roots = [t for t in tokens if t[7] == 'root' and t[4] in ('VVFIN', 'VVINF', 'VVPP')]
    if len(roots) != 1:
        return
    verb = roots[0]
    dep = [t for t in tokens if t[6] == verb[0]]
    subjects = [t for t in dep if t[7] in ('nsubj','nsubj:pass')]
    if len(subjects) != 1:
        return
    if any(t[7] in ('xcomp', 'csubj', 'cop', 'parataxis') for t in dep):
        return
    aux = [t for t in dep if t[7].startswith('aux')]
    particles = [t for t in dep if t[7] == 'compound:prt']
    if len(aux) != int(verb[4] != 'VVFIN') or len(particles) > 1 or (aux and particles):
        return
    finite = aux[0] if aux else verb
    if not all(x in finite[5] for x in ('Person=3','VerbForm=Fin')):
        return
    if 'Number=Sing' in finite[5]:
        subj = 'Es' if subjects[0][1].lower() == 'es' else 'Er'
    elif 'Number=Plur' in finite[5]:
        subj = 'Sie'
    else:
        return
    if not all(t[1].isalpha() for t in [verb, finite, *particles]):
        return
    finite_form = finite[1].lower()
    right = [verb[1].lower()] if aux else [p[1].lower() for p in particles]
    args = [t for t in dep if t[7] in ('obj','iobj','expl:pv','ccomp') or t[4] == 'PRF']
    if any(t[4] == 'PRF' and t[1].lower() != 'sich' for t in args):
        return
    refl = [t for t in args if t[4] == 'PRF' or t[7] == 'expl:pv']
    obj = [t for t in args if t[7] == 'obj' and t not in refl]
    dat = [t for t in args if t[7] == 'iobj' and t not in refl]
    comp = [t for t in args if t[7] == 'ccomp']
    if any(len(group)>1 for group in [refl, obj, dat, comp]):
        return
    if comp and not any(t[6] == comp[0][0] and t[1].lower() in ('dass','daß') for t in tokens):
        return
    # UD-HDT also assigns obj to prepositional objects. The carrier
    # must preserve preposition selection rather than invent a direct NP.
    markers = {t[0]: [p for p in tokens if p[6] == t[0] and p[7] == 'case']
               for t in obj + dat}
    if any(markers[t[0]] for t in dat):
        return
    preps = markers[obj[0][0]] if obj else []
    if len(preps) > 1 or (preps and (preps[0][4] != 'APPR' or not preps[0][1].isalpha())):
        return
    prep = [preps[0][1].lower()] if preps else []
    if any(t[4] in ('PTKZU','PROAV','PAV') for t in dep):
        return
    case = obj[0][5] if obj else ''
    if 'Case=Gen' in case:
        return
    possibilities = [''] if not obj else ['ihn','ihm']
    if obj and (dat or 'Case=Acc' in case):
        possibilities = ['ihn']
    if obj and 'Case=Dat' in case:
        possibilities = ['ihm']
    for pronoun in possibilities:
        middle = ['sich'] if refl else []
        if prep:
            middle += (['ihm'] if dat else []) + prep + [pronoun]
        else:
            middle += ([pronoun] if pronoun else []) + (['ihm'] if dat else [])
        text = ' '.join([subj,finite_form,*middle,*right]) + (', dass er kommt.' if comp else '.')
        form = 'passive' if aux and aux[0][7] == 'aux:pass' else verb[4]
        yield dict(probe=text, form=form, slots=' '.join(middle), verb=verb[0])


def run(args):
    dev, _ = split(args.archive)
    by_probe = defaultdict(list)
    with args.scores.open() as scores, args.annotations.open() as annotations:
        for n, score in enumerate(islice(map(json.loads,scores), args.development)):
            row = json.loads(next(annotations))
            if (dev[n] != (row['id'],row['text']) or row['id'] != score['id']
                    or score.get('roots') != 'sentence'):
                raise ValueError('Mismatched development prefix')
            if score['status'] in ('ok','zero'):
                for case in skeletons(row['tokens']):
                    by_probe[case.pop('probe')].append(dict(id=row['id'],original=score['status'],**case))
    jobs = list(by_probe)
    print('Distinct probes', len(jobs), flush=True)
    counts = Counter()
    with args.output.open('x',encoding='utf8') as dest:
        for r in measure(args, list(enumerate(jobs)), roots=SENTENCE_ROOTS):
            for case in by_probe[jobs[r['id']]]:
                counts[case['original'],r['status']] += 1
                print(json.dumps(dict(case,result=r['status'])),file=dest,flush=True)
    print(counts)


if __name__ == '__main__':
    parser = argparse.ArgumentParser(description=__doc__)
    for name in ('archive','annotations','scores','image','output'):
        parser.add_argument(name,type=Path)
    parser.add_argument('--development',type=int,default=5000)
    parser.add_argument('--workers',type=int,default=2)
    parser.add_argument('--memory',type=int,default=900)
    parser.add_argument('--timeout',type=int,default=14)
    parser.add_argument('--ace',required=True)
    run(parser.parse_args())
