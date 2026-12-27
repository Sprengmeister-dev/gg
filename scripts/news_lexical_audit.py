"""Find all uncovered lattice positions in development news, before syntax.

Requires the separate --lexical-audit ACE build. Output contains local
diagnostics, including forms. Never use these counts as parse coverage.
"""
import argparse
from collections import Counter
from concurrent.futures import ThreadPoolExecutor
import json
import os
from pathlib import Path
import re
import subprocess

from news_coverage import split

GAP = re.compile(r"^NOTE: lexemes do not span position (\d+) `(.*)'!$", re.M)


def audit(ace, image, jobs):
    if any(not text.strip() or '\n' in text or len(text.encode()) > 10000 for _, text in jobs):
        raise ValueError('Check ACE line boundaries before running the lexical audit')
    result = subprocess.run([ace, '-g', image, '-R', '-n', '1', '--timeout', '14',
                             '--max-chart-megabytes', '900', '--max-unpack-megabytes', '900'],
                            input=''.join(text+'\n' for _, text in jobs),
                            encoding='utf8', errors='backslashreplace', capture_output=True,
                            env=dict(os.environ, LC_ALL='en_US.UTF-8'))
    # This diagnostic binary never returns a syntax tree, so 255 is expected.
    if result.returncode not in (0, 255):
        result.check_returncode()
    records = re.split(r'^@L\tend\n', result.stderr, flags=re.M)
    if len(records) != len(jobs)+1:
        raise RuntimeError('Missing lexical audit marker at batch starting with '+jobs[0][0])
    for (key, _), record in zip(jobs, records):
        gaps = [(int(pos), word) for pos, word in GAP.findall(record)]
        covered = '@L\tcovered\n' in record
        if covered and gaps:
            raise RuntimeError('Contradictory lexical diagnostics at '+key)
        status = 'covered' if covered else 'gap' if gaps else 'error'
        yield dict(id=key, lexical=status, gaps=gaps)


def batches(ace, image, jobs, workers=1, size=500):
    """Retain source order even if individual ACE processes finish early."""
    def run(offset):
        return list(audit(ace, image, jobs[offset:offset+size]))

    with ThreadPoolExecutor(max_workers=workers) as pool:
        yield from pool.map(run, range(0, len(jobs), size))


def main():
    p = argparse.ArgumentParser(description=__doc__)
    p.add_argument('archive', type=Path)
    p.add_argument('image', type=Path)
    p.add_argument('output', type=Path)
    p.add_argument('--ace', default='ace-lexical-audit')
    p.add_argument('--development', type=int, default=50000)
    p.add_argument('--workers', type=int, default=1)
    args = p.parse_args()
    development, _ = split(args.archive)
    if not 1 <= args.development <= len(development):
        p.error('Invalid development size')
    if args.workers < 1:
        p.error('Expected a positive worker count')
    jobs = development[:args.development]
    counts = Counter()
    with args.output.open('x', encoding='utf8') as out:
        for batch in batches(args.ace, args.image, jobs, args.workers):
            for row in batch:
                counts[row['lexical']] += 1
                print(json.dumps(row, ensure_ascii=False), file=out)
            out.flush()
            print(sum(counts.values()), counts, flush=True)


if __name__ == '__main__':
    main()
