"""Run focused development contrasts before the full news measurement.

The selectors mark possible surface environments, not gold analyses.
Never report coverage from this intentionally stratified diagnostic.
"""
import argparse
from collections import Counter
import json
from pathlib import Path
import re

from lexical_coverage import measure
from news_coverage import SENTENCE_ROOTS, development_sample

PATTERNS = {
    'names': r'\b(?:Firma|Konzern|Unternehmen|Bank|Stiftung|Verein) [A-ZÄÖÜ]|\b[A-ZÄÖÜ]\w+ (?:GmbH|AG|KG)\b|\b(?:Deutsche[nrs]?|Vereinigte[nrs]?) [A-ZÄÖÜ]',
    'shared': r'\w- (?:und|oder|sowie|bzw\.) ',
    'comparison': r'\b(?:mehr|weniger|\w+er) als\b',
    'content': r'\b[A-ZÄÖÜ][a-zäöüß]+, (?:dass|ob|wie|wer|was|[^,]+\bzu )',
    'apposition': r'\b[A-ZÄÖÜ]\w+, (?:der|die|das|den|dem|ein\w*) [^,]+,',
    'coordination': r'\b(?:und|oder|sowie|aber|sondern)\b',
}
SIZE = 5000
STATES = ('ok', 'zero', 'lex', 'limit')


def select(rows, baseline, families, per):
    if len(rows) != SIZE or len(baseline) != SIZE:
        raise ValueError('Expected the complete development run')
    patterns = {key: re.compile(PATTERNS[key]) for key in families}
    seen = Counter()
    for (key, text), ref in zip(rows, baseline):
        status = ref['status']
        if (ref['id'] != key or ref.get('roots') != 'sentence' or status not in STATES
                or 'diagnostic' in ref):
            raise ValueError('Baseline must use the same split, ordering and sentence roots')
        if status == 'limit':
            continue
        tags = []
        for label, pattern in patterns.items():
            if seen[label, status] < per and pattern.search(text):
                tags.append(label)
                seen[label, status] += 1
        if tags:
            yield key, text, status, tags


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('archive', type=Path)
    parser.add_argument('image', type=Path)
    parser.add_argument('baseline', type=Path)
    parser.add_argument('output', type=Path)
    parser.add_argument('families', choices=PATTERNS, nargs='+')
    parser.add_argument('--ace', default='ace')
    parser.add_argument('--workers', type=int, default=2)
    parser.add_argument('--per-status', type=int, default=20)
    parser.set_defaults(timeout=14, memory=900)
    args = parser.parse_args()
    if min(args.workers, args.per_status) < 1:
        parser.error('Workers and per-status must be positive')
    rows = development_sample(args.archive, SIZE)
    baseline = list(map(json.loads, args.baseline.read_text().splitlines()))
    cases = list(select(rows, baseline, args.families, args.per_status))
    if not cases:
        parser.error('No matches')
    jobs = [(key, text) for key, text, _, _ in cases]
    refs = {key: (status, tags) for key, _, status, tags in cases}
    delta = Counter()
    with args.output.open('x', encoding='utf8') as out:
        for result in measure(args, jobs, roots=SENTENCE_ROOTS):
            key, new = result['id'], result['status']
            old, tags = refs.pop(key)
            delta[old, new] += 1
            print(json.dumps(dict(id=key, before=old, status=new, diagnostic=tags)),
                  file=out, flush=True)
    if refs:
        raise RuntimeError('Incomplete diagnostic')
    print(f'Diagnostic only, {len(jobs)} distinct inputs')
    for (old, new), count in sorted(delta.items()):
        print(old, '->', new, count)


if __name__ == '__main__':
    main()
