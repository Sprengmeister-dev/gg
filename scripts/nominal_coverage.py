"""Recheck ACE-covered dictionary nouns as nouns outside the left boundary.

The lexical profiler sees the passive word lattice before syntactic parsing.
A full-span N edge can still be a converted infinitive. Missing edges, names
and incompatible number paradigms need separate review. Never install an
entry just because the audit failed.
"""
import argparse
from collections import Counter
import csv
from pathlib import Path

from lexical_profile import profile
from wiktionary import entries, noun_forms, OUT, BLOCKED, GENDERS


def candidates(audit):
    with audit.open(encoding='utf8') as source:
        skipped = {r['lemma'] for r in csv.DictReader(source, delimiter='\t')
                   if r['pos'] == 'noun' and r['decision'] == 'ACE-covered'}
    for word, pos, labels, forms, senses, _ in entries():
        if pos != 'noun' or word not in skipped or BLOCKED.intersection(labels):
            continue
        genders = [GENDERS[t] for t in labels if t in GENDERS]
        if len(genders) != 1 or not word.istitle() or not word.isalpha():
            continue
        number, rows = noun_forms(word, forms)
        if number is None:
            continue
        yield word, genders[0], number, sorted({f.capitalize() for f, _, _ in rows})


def forms(ace, image, words):
    classifications = {}
    for start in range(0, len(words), 512):
        batch = words[start:start+512]
        probes = ['Die '+w for w in batch]
        for word, (status, edges) in zip(batch, profile(ace, image, probes)):
            tags = edges.get((4, 4+len(word)), set())
            if any('N' in t and 'R' not in t for t in tags):
                result = 'nominal'
            elif status == 'incomplete':
                result = 'unknown'
            elif any('R' in t for t in tags):
                result = 'name'
            elif tags:
                result = 'other'
            else:
                result = 'absent'
            classifications[word] = result
    return classifications


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('image', type=Path)
    parser.add_argument('output', type=Path)
    parser.add_argument('--ace', default='ace-lexical-profile')
    parser.add_argument('--audit', type=Path, default=OUT/'audit.tsv')
    args = parser.parse_args()
    items = list(candidates(args.audit))
    words = sorted({w for _, _, _, paradigm in items for w in paradigm})
    print(len(items), 'paradigms', len(words), 'distinct forms', flush=True)
    observed = forms(args.ace, args.image, words)
    print(Counter(observed.values()))
    with args.output.open('w', encoding='utf8', newline='') as dst:
        writer = csv.writer(dst, delimiter='\t')
        writer.writerow(['lemma', 'gender', 'number', 'form', 'diagnosis'])
        for w, gender, number, paradigm in items:
            for f in paradigm:
                writer.writerow([w, gender, number, f, observed[f]])


if __name__ == '__main__':
    main()
