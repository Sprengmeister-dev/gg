"""Probe common nouns represented only by names in a post-filter profile.

Replay substitutions in the original utterance, never as candidate scores.
An ordinary matched noun in the same sentence supplies a control if available.
"""
import argparse
from collections import Counter, defaultdict
import hashlib
import json
from pathlib import Path

from lexical_coverage import measure
from localize import align, substitute


def probes(row, observation):
    data = align(row)
    arms = defaultdict(list)
    for index, tag, status, _ in observation['tokens']:
        if tag != 'NN' or status not in ('match', 'only-name'):
            continue
        w = data[index]
        a, b = w['span']
        replacement = substitute(w)
        if not replacement or replacement == w['form'] or row['text'][a:b] != w['form']:
            continue
        arms[status].append((index, a, b, replacement))
    if not arms['only-name']:
        return
    # Preselect one target and one non-target, without trying alternatives
    # after parsing. A change in length or semantics can affect both arms.
    for arm, options in arms.items():
        i, a, b, new = min(options, key=lambda item: hashlib.sha256(
            f"profile-v1/{row['id']}/{item[0]}".encode()).digest())
        yield (row['id'], arm, i), row['text'][:a]+new+row['text'][b:]


def main():
    p = argparse.ArgumentParser(description=__doc__)
    for name in ('corpus', 'profile', 'scores', 'image', 'output'):
        p.add_argument(name, type=Path)
    p.add_argument('--ace', default='ace')
    p.add_argument('--workers', type=int, default=1)
    args = p.parse_args()
    args.timeout, args.memory = 14, 900
    rows = {r['id']: r for r in map(json.loads, args.corpus.open())}
    observations = {r['id']: r for r in map(json.loads, args.profile.open())}
    scores = {r['id']: r['status'] for r in map(json.loads, args.scores.open())}
    if rows.keys() != observations.keys() or rows.keys() != scores.keys():
        p.error('Corpus, lexical profiles and ordinary parser scores must cover the same IDs')
    targets = {k: list(probes(rows[k], observations[k])) for k in rows if scores[k] == 'zero'}
    jobs = [pair for pairs in targets.values() for pair in pairs]
    results = defaultdict(dict)
    with args.output.open('x', encoding='utf8') as out:
        for r in measure(args, jobs):
            k, arm, index = r['id']
            results[k][arm] = r['status']
            print(json.dumps(dict(id=k, arm=arm, token=index, status=r['status'])), file=out, flush=True)
    print('All targets', Counter(r['only-name'] for r in results.values()))
    print('Paired (target, control)', Counter((r['only-name'], r['match'])
                                             for r in results.values() if 'match' in r))


if __name__ == '__main__':
    main()
