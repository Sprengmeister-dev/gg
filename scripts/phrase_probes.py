"""Offline ablation of entire annotated NP spans, with controls.

Keep predicate, position, agreement, punctuation and preposition fixed.
Do not treat any probe outcome as an analysis of the original sentence.
"""
import argparse
from collections import Counter, defaultdict
import json
from pathlib import Path

from lexical_coverage import measure
from localize import align
from news_coverage import SENTENCE_ROOTS

FORMS = {
    'Nom': ('der Mann', 'die Frau', 'das Kind', 'die Kinder'),
    'Acc': ('den Mann', 'die Frau', 'das Kind', 'die Kinder'),
    'Dat': ('dem Mann', 'der Frau', 'dem Kind', 'den Kindern'),
    'Gen': ('des Mannes', 'der Frau', 'des Kindes', 'der Kinder'),
}
CONTRACTIONS = {'am', 'beim', 'im', 'vom', 'zum', 'zur', 'ans', 'aufs', 'ins',
                'übers', 'vors', 'fürs', 'ums', 'unterm', 'hinterm'}


def sites(row):
    words = align(row)
    children = defaultdict(list)
    for i, w in words.items():
        children[w['head']].append(i)
    parts = []
    for i, w in words.items():
        rel = w['rel']
        if w['pos'] not in ('NOUN', 'PROPN') or rel not in ('nsubj', 'nsubj:pass', 'obj', 'iobj', 'obl', 'nmod', 'obl:agent'):
            continue
        f = w['feats']
        case = f.get('Case')
        if case not in FORMS:
            continue
        if f.get('Number') == 'Plur':
            col = 3
        elif f.get('Number') == 'Sing' and f.get('Gender') in ('Masc', 'Fem', 'Neut'):
            col = ('Masc', 'Fem', 'Neut').index(f['Gender'])
        else:
            continue
        nodes, todo = set(), [i]
        while todo:
            j = todo.pop()
            if j in nodes:
                raise ValueError(f"Cycle at {row['id']}")
            nodes.add(j)
            todo.extend(children[j])
        if max(nodes)-min(nodes)+1 != len(nodes):
            continue
        # Avoid taking another clause, an apposition, coordination or
        # punctuation into a nominal intervention.
        if any(words[j]['pos'] in ('VERB', 'AUX', 'PUNCT', 'CCONJ', 'SCONJ')
               or words[j]['rel'] in ('conj', 'appos', 'acl', 'parataxis') for j in nodes):
            continue
        adps = [j for j in children[i] if words[j]['rel'] == 'case']
        if len(adps) > 1 or (adps and (adps[0] != min(nodes) or children[adps[0]])):
            continue
        if adps:
            nodes.remove(adps[0])
        # Some treebanks attach a determiner to a different head in
        # elliptical clauses. Leave uncertain left boundaries alone.
        before = words.get(min(nodes)-1)
        if not adps and before and (before['pos'] in ('DET', 'ADP') or
                (before['pos'] in ('ADJ', 'NUM', 'PROPN') and words[min(nodes)]['pos'] != 'DET')):
            continue
        a, b = words[min(nodes)]['span'][0], words[max(nodes)]['span'][1]
        replacement = FORMS[case][col]
        if adps:
            prep = words[adps[0]]
            x, y = prep['span']
            if y > a:  # contracted determiner in a multiword token
                if (row['text'][x:y].lower() not in CONTRACTIONS
                        or words[min(nodes)]['rel'] != 'det' or not y < b):
                    continue
                a, replacement = y, ' '+replacement.split()[-1]
            elif row['text'][x:y].lower() in CONTRACTIONS:
                replacement = replacement.split()[-1]
        if any(j not in nodes and z['span'][0] < b and z['span'][1] > a
               for j, z in words.items()):
            continue
        if a == 0:
            replacement = replacement[0].upper()+replacement[1:]
        if row['text'][a:b] == replacement:
            continue
        flags = sorted({words[j]['rel'] for j in nodes if j != i})
        parts.append(dict(head=i, rel=rel, case=case, pos=w['pos'], prep=bool(adps),
                          flags=flags, a=a, b=b, new=replacement))
    end = 0
    for part in sorted(parts, key=lambda z: (z['a'], -z['b'])):
        if part['a'] >= end:
            yield part
            end = part['b']


def render(row, parts):
    text = row['text']
    for z in reversed(parts):
        text = text[:z['a']]+z['new']+text[z['b']:]
    return text


def main():
    p = argparse.ArgumentParser(description=__doc__)
    for name in ('corpus', 'scores', 'image', 'output'):
        p.add_argument(name, type=Path)
    p.add_argument('--ace', default='ace')
    p.add_argument('--workers', type=int, default=1)
    p.add_argument('--follow-up', type=Path, help='Replay single changes for each successful joint reduction')
    args = p.parse_args()
    args.memory, args.timeout = 900, 14
    rows = {r['id']: r for r in map(json.loads, args.corpus.open())}
    scores = {r['id']: r for r in map(json.loads, args.scores.open())}
    if rows.keys() != scores.keys():
        p.error('Corpus and scores must cover the same IDs')
    base, candidates = {}, {}
    for k, r in rows.items():
        z = scores[k]
        if z['sentence'] == 'ok':
            base[k] = 'control'
        elif z['status'] == 'zero':
            base[k] = 'target'
        else:
            continue
        edits = list(sites(r))
        if edits:
            candidates[k] = edits
    jobs = []
    if args.follow_up:
        for z in map(json.loads, args.follow_up.open()):
            k = z['id']
            if z['sites'] != candidates[k] or z['arm'] != base[k]:
                p.error('Inputs changed since initial run')
            if base[k] == 'target' and z['status'] == 'ok' and len(candidates[k]) > 1:
                for edit in candidates[k]:
                    jobs.append(((k, edit['head']), render(rows[k], [edit])))
    else:
        jobs = [((k, None), render(rows[k], edits)) for k, edits in candidates.items()]
    counts = Counter()
    print(len(jobs), 'probes', Counter(base.values()), flush=True)
    with args.output.open('x', encoding='utf8') as out:
        for r in measure(args, jobs, roots=SENTENCE_ROOTS):
            k, token = r['id']
            record = dict(id=k, arm=base[k], status=r['status'], head=token, sites=candidates[k])
            print(json.dumps(record), file=out, flush=True)
            counts[base[k], r['status']] += 1
            if sum(counts.values()) % 200 == 0:
                print(counts, flush=True)
    print(counts)


if __name__ == '__main__':
    main()
