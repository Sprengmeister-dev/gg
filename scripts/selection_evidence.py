"""Report candidate uses of nominal scales and selected questions in HDT train.

Expects the four CoNLL-U training shards. This reports token frequencies,
not a lexicon. The attachment, reading and argument frame need review.
"""
import argparse
from collections import Counter, defaultdict
import csv
from itertools import chain
from pathlib import Path
import sys


def sentences(path):
    with path.open(encoding='utf8') as source:
        tokens = {}
        for line in chain(source, ['\n']):
            if not line.strip():
                if tokens:
                    yield tokens
                tokens = {}
            elif line[0].isdigit():
                fields = line.rstrip('\n').split('\t')
                if fields[0].isdigit():
                    tokens[fields[0]] = fields


def observations(words):
    for word in words.values():
        head = words.get(word[6])
        if not head:
            continue
        if word[2:4] == ['ob', 'SCONJ'] and head[6] in words:
            governor = words[head[6]]
            yield ('ob', head[7], governor[3]), governor[2]
        form = word[1].lower()
        if (form in {'mehr', 'weniger', 'viel', 'wenig', 'genug'}
                and head[3] == 'NOUN' and 'Number=Sing' in head[5].split('|')
                and word[7] in {'det', 'amod', 'advmod', 'nummod'}
                and int(head[0]) - int(word[0]) in (1, 2)):
            yield ('quantity', form, head[3]), head[2]


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('train', type=Path, nargs=4)
    args = parser.parse_args()
    if len({path.resolve() for path in args.train}) != 4:
        parser.error('Use each of the four training files once')
    counts = defaultdict(Counter)
    for path in args.train:
        for words in sentences(path):
            for key, lemma in observations(words):
                counts[key][lemma] += 1
    writer = csv.writer(sys.stdout, delimiter='\t', lineterminator='\n')
    writer.writerow(['pattern', 'relation_or_form', 'pos', 'lemma', 'tokens'])
    for key, counter in sorted(counts.items()):
        for lemma in sorted(counter, key=lambda x: (-counter[x], x)):
            writer.writerow([*key, lemma, counter[lemma]])


if __name__ == '__main__':
    main()
