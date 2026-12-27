"""Separate candidate articleless arguments from P–N constructions in HDT.

Count distinct governing verb lemmas separately from prepositions. Neither
count licenses a parse. Lexical decisions and syntax tests are independent.
"""
import argparse
from collections import Counter, defaultdict
import csv
from pathlib import Path
import sys

from selection_evidence import sentences


def observations(sentence):
    children = defaultdict(list)
    for word in sentence.values():
        children[word[6]].append(word)
    for idx, word in sentence.items():
        if (word[3] != 'NOUN' or 'Number=Sing' not in word[5].split('|')
                or not word[1][0].isupper() or word[2] != word[1]):
            continue
        dependents = children[idx]
        if any(d[7].split(':')[0] in ('det', 'nummod', 'nmod', 'conj', 'flat',
                                      'compound', 'appos', 'acl') for d in dependents):
            continue
        governor = sentence.get(word[6])
        if not governor:
            continue
        rel = word[7].split(':')[0]
        case = [d for d in dependents if d[7] == 'case']
        modified = any(d[7] == 'amod' for d in dependents)
        if len(case) == 1 and case[0][1].lower() == case[0][2].lower() and case[0][4] == 'APPR':
            yield word[2], 'case', case[0][2].lower(), modified
        elif not case and rel in ('nsubj', 'obj', 'iobj') and governor[3] == 'VERB':
            yield word[2], rel, governor[2], modified


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('train', type=Path, nargs=4)
    args = parser.parse_args()
    if len({p.resolve() for p in args.train}) != 4:
        parser.error('Expected four different HDT training files')
    verbs, preps, totals = defaultdict(set), defaultdict(Counter), defaultdict(Counter)
    for path in args.train:
        for sentence in sentences(path):
            for noun, rel, lemma, modified in observations(sentence):
                totals[noun][rel] += 1
                totals[noun]['modified'] += int(modified)
                if rel == 'case':
                    preps[noun][lemma] += 1
                else:
                    verbs[noun].add(lemma)
    out = csv.writer(sys.stdout, delimiter='\t', lineterminator='\n')
    out.writerow(['noun', 'verbs', 'preps', 'modified', 'nsubj', 'obj', 'iobj', 'verb_lemmas', 'prep_counts'])
    for noun, counts in sorted(totals.items()):
        out.writerow([noun, len(verbs[noun]), len(preps[noun]), counts['modified'],
                      counts['nsubj'], counts['obj'], counts['iobj'], ' '.join(sorted(verbs[noun])),
                      ' '.join(f'{k}={v}' for k, v in preps[noun].most_common())])


if __name__ == '__main__':
    main()
