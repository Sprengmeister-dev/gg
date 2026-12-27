"""Score a local JSONL development corpus twice, preserving each original ID.

First measure all starts. Retry successes with sentence starts, keeping
timeouts distinct from fragment-only results. The second pass is conditional,
so neither pass can erase a recorded failure in the first.
"""
import argparse
from collections import Counter
import json
from pathlib import Path

from lexical_coverage import measure
from news_coverage import SENTENCE_ROOTS


def inputs(source):
    texts = {}
    for row in map(json.loads, source):
        key, text = row['id'], row['text']
        if key in texts or not text.strip() or '\n' in text or '\r' in text:
            raise ValueError(f'Duplicate ID or invalid sentence at {key!r}')
        texts[key] = text
    if not texts:
        raise ValueError('No sentences')
    return texts


def run(args, texts, out):
    def score(jobs, roots=None):
        results = {}
        for index, row in enumerate(measure(args, jobs, roots=roots), 1):
            results[row['id']] = row['status']
            if index % 200 == 0:
                print(index, Counter(results.values()), flush=True)
        print('sentence' if roots else 'all', len(results), Counter(results.values()), flush=True)
        return results

    all_starts = score(texts.items())
    sentence = score([(k, t) for k, t in texts.items() if all_starts[k] == 'ok'], SENTENCE_ROOTS)
    for key in texts:
        print(json.dumps(dict(id=key, status=all_starts[key], sentence=sentence.get(key))), file=out)


def main():
    p = argparse.ArgumentParser(description=__doc__)
    for name in ('corpus', 'image', 'output'):
        p.add_argument(name, type=Path)
    p.add_argument('--ace', default='ace')
    p.add_argument('--workers', type=int, default=3)
    p.add_argument('--timeout', type=int, default=14)
    p.add_argument('--memory', type=int, default=900)
    args = p.parse_args()
    with args.corpus.open(encoding='utf8') as source:
        texts = inputs(source)
    with args.output.open('x', encoding='utf8') as out:
        run(args, texts, out)


if __name__ == '__main__':
    main()
