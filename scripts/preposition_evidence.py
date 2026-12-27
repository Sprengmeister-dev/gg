"""Find singular P–N candidates in four HDT training shards.

Report prenominal adjectives separately from directly adjacent nouns.
This does not test for right-hand dependents or determine PP attachment.
In particular, an adjacent P–N pair need not be a complete phrase.
"""
import argparse
from collections import Counter, defaultdict
import csv
from pathlib import Path
import sys

from selection_evidence import sentences


def observations(words):
    left = defaultdict(list)
    for word in words.values():
        if word[7] != 'case' and int(word[0]) < int(word[6]):
            left[word[6]].append(word[7])
    for word in words.values():
        if word[3] != 'ADP' or word[7] != 'case' or word[6] not in words:
            continue
        head = words[word[6]]
        if head[3] != 'NOUN' or 'Number=Sing' not in head[5].split('|'):
            continue
        distance = int(head[0]) - int(word[0])
        if distance < 1 or word[1].lower() != word[2].lower():
            continue
        deps = left[head[0]]
        if any(rel in ('det', 'nmod:poss', 'nmod', 'nummod') for rel in deps):
            continue
        if 'amod' in deps:
            yield (word[2].lower(), head[2]), 'attribute'
        elif distance == 1:
            yield (word[2].lower(), head[2]), 'adjacent'


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('train', type=Path, nargs=4)
    args = parser.parse_args()
    if len({path.resolve() for path in args.train}) != 4:
        parser.error('Use each of the four training files once')
    counts = defaultdict(Counter)
    for path in args.train:
        for words in sentences(path):
            for key, mode in observations(words):
                counts[key][mode] += 1
    writer = csv.writer(sys.stdout, delimiter='\t', lineterminator='\n')
    writer.writerow(['prep', 'noun', 'attribute', 'adjacent'])
    for key, row in sorted(counts.items(), key=lambda x: (-x[1]['attribute'], -x[1]['adjacent'], x[0])):
        writer.writerow([*key, row['attribute'], row['adjacent']])


if __name__ == '__main__':
    main()
