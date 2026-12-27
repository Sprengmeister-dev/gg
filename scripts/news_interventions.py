"""Localize failures by exchanging a single nominal projection in situ.

This is a diagnostic intervention only. Never substitute in news_coverage.
Successful carrier sentences give a matched comparison group. The syntactic
role is predicted, so a rescue is evidence for inspection, not a gold label.
"""
import argparse
from collections import Counter, defaultdict
import json
from pathlib import Path

from lexical_coverage import measure
from localize import align
from news_coverage import SENTENCE_ROOTS, split


# Keep grammatical number and case visible. Feminine and neuter articles
# are syncretic in the direct cases. A contracted adposition is a single
# surface token and has to supply its own determiner.
PARADIGM = {
    'Masc': ('der Mann', 'den Mann', 'dem Mann', 'des Mannes'),
    'Fem': ('die Frau', 'die Frau', 'der Frau', 'der Frau'),
    'Neut': ('das Kind', 'das Kind', 'dem Kind', 'des Kindes'),
    'Plur': ('die Kinder', 'die Kinder', 'den Kindern', 'der Kinder'),
}
CASES = ('Nom', 'Acc', 'Dat', 'Gen')


def exchange(row, span):
    words = align(row)
    a, b, i = span['first'], span['last'], span['head']
    if i not in words or not a <= words[i]['span'][0] < b:
        return
    text = row['text']
    group = [w for w in words.values() if a <= w['span'][0] < b]
    if not group or any(c in text[a:b] for c in '«»„”“"()[]:;'):
        return
    features = words[i]['feats']
    gender = features.get('Gender', 'Masc')
    if features.get('Number') == 'Plur' or any(
            w['head'] == i and w['rel'] == 'conj' for w in group):
        gender = 'Plur'
    case = span['frame']
    prep = ''
    contracted = False
    if case == 'PP':
        if group[0]['rel'] != 'case' or group[0]['head'] != i:
            return
        case = group[0]['feats'].get('Case', features.get('Case'))
        start, stop = group[0]['span']
        prep = text[start:stop] + ' '
        contracted = len(group) > 1 and group[1]['span'] == group[0]['span']
        if contracted:
            if group[1]['rel'] != 'det' or gender == 'Plur':
                return
            gender = group[1]['feats'].get('Gender', gender)
            case = group[1]['feats'].get('Case', case)
    if case not in CASES or gender not in PARADIGM:
        return
    noun = PARADIGM[gender][CASES.index(case)]
    phrase = prep + (noun.split()[1] if contracted else noun)
    if not a:
        phrase = phrase[:1].upper() + phrase[1:]
    if phrase != text[a:b]:
        return text[:a] + phrase + text[b:]


def interventions(row, spans):
    for target in (True, False):
        pool = [s for s in spans if (s['result'] == 'zero' if target else s['result'] == 'ok')]
        if target and not pool:
            return
        # Prefer minimal failing constituents. Controls are drawn from the
        # same sentence, excluding ancestors and descendants of the target.
        for s in sorted(pool, key=lambda x: (x['last'] - x['first'], x['first'])):
            if not target and s['first'] < right and s['last'] > left:
                continue
            modified = exchange(row, s)
            if modified:
                left, right = s['first'], s['last']
                yield dict(s, arm='target' if target else 'control', text=modified)
                break
        else:
            return


def run(args):
    grouped = defaultdict(list)
    for s in map(json.loads, args.carriers.open(encoding='utf8')):
        grouped[s['id']].append(s)
    dev, _ = split(args.archive)
    jobs = []
    with args.annotations.open(encoding='utf8') as annotations:
        for n, score in enumerate(map(json.loads, args.scores.open(encoding='utf8'))):
            row = json.loads(next(annotations))
            if ((row['id'], row['text']) != dev[n] or score['id'] != row['id']
                    or score['roots'] != 'sentence'):
                raise ValueError('Mismatched development data')
            if score['status'] == 'zero':
                jobs.extend(interventions(row, grouped[row['id']]))
    counts = Counter()
    with args.output.open('x', encoding='utf8') as out:
        for r in measure(args, [(i, case['text']) for i, case in enumerate(jobs)], roots=SENTENCE_ROOTS):
            case = jobs[r['id']]
            counts[case['arm'], r['status']] += 1
            print(json.dumps({k: v for k, v in case.items() if k != 'text'}
                             | {'intervention': r['status']}), file=out, flush=True)
    print(counts)


if __name__ == '__main__':
    parser = argparse.ArgumentParser(description=__doc__)
    for key in ('archive', 'annotations', 'scores', 'carriers', 'image', 'output'):
        parser.add_argument(key, type=Path)
    parser.add_argument('--ace', required=True)
    parser.add_argument('--workers', type=int, default=1)
    parser.add_argument('--memory', type=int, default=900)
    parser.add_argument('--timeout', type=int, default=14)
    run(parser.parse_args())
