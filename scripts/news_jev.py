"""Prepare reusable Jev hints on expensive Leipzig development inputs only.

Network access is opt-in and bounded. Store neither texts nor parser decisions.
Changing the sentence, the model name or any question invalidates the key.
"""
import argparse
from collections import Counter
import hashlib
import json
import os
import subprocess
from pathlib import Path
import time


def identity(question):
    return hashlib.sha256(json.dumps(question, sort_keys=True).encode()).hexdigest()


def candidates(jobs, histories, minimum_ms=None):
    """Prioritize recovered timeouts, then remaining resource limits."""
    statuses = {}
    limited = Counter()
    for history in histories:
        with history.open() as stream:
            rows = list(map(json.loads, stream))
            statuses = {row['id']: row['status'] for row in rows}
        if list(statuses) != [key for key, _ in jobs]:
            raise ValueError('Require a complete matching development run')
        limited.update(key for key, status in statuses.items() if status == 'limit')
    if minimum_ms is not None:
        # Repeatedly negative jobs cannot normally amortize the preview.
        # Spend a limited online budget on expensive successful searches first.
        times = {row['id']: row['elapsed_ms'] for row in rows
                 if row['status'] == 'ok' and 'jev' not in row
                 and row.get('elapsed_ms', -1) >= minimum_ms}
        return sorted((item for item in jobs if item[0] in times),
                      key=lambda item: (-times[item[0]], item[0]))
    possible = [(key, text) for key, text in jobs if limited[key] and statuses[key] in ('ok', 'limit')]
    return sorted(possible, key=lambda job: (statuses[job[0]] != 'ok', -limited[job[0]], job[0]))


def prepare(items, directory, limit, module):
    directory.mkdir(exist_ok=True, parents=True)
    counts = Counter()
    for key, text in items:
        question = module.questions(text)
        if not 1 <= len(question['questions']) <= 80:
            continue
        path = directory / (identity(question) + '.json')
        if path.exists():
            counts['cached'] += 1
            continue
        if counts['requests'] >= limit:
            break
        counts['requests'] += 1
        try:
            predictions, ms = module.predict(question)
        except module.jev.Unavailable as exc:
            counts['error'] += 1
            print('Stopped on service error', str(exc), flush=True)
            break
        with path.open('x') as stream:
            json.dump(predictions, stream, allow_nan=False)
        counts['network_ms'] += ms
        print(key, ms, flush=True)
    return counts


class LocalGuidance:
    """Try a complete ACE derivation with cached Jev choices, without network."""

    def __init__(self, binary, image, directory, roots, module):
        self.binary = binary
        self.image = image
        self.directory = directory
        self.options = ['-r', ' '.join(roots)]
        self.module = module
        self.available = {path.stem for path in directory.glob('*.json')}

    def __call__(self, sentence):
        key = identity(self.module.questions(sentence))
        if key not in self.available:
            return None
        try:
            scores = json.loads((self.directory / (key+'.json')).read_text())
            _, stats = self.module.replay(self.binary, self.image, sentence, self.options,
                                          dict(os.environ, LC_ALL='en_US.UTF-8'), scores)
            return dict(jev='hit', jev_kept=stats['kept'], jev_total=stats['total'],
                        jev_ram_kib=stats['aceRamKiB'])
        except (self.module.jev.Unavailable, subprocess.SubprocessError, OSError,
                KeyError, ValueError, TypeError, AttributeError, IndexError):
            return dict(jev='fallback')


def main():
    from news_coverage import development_sample
    from explorer import jev_preview
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('archive', type=Path)
    parser.add_argument('directory', type=Path)
    parser.add_argument('history', type=Path, nargs='+')
    parser.add_argument('--development', type=int, required=True)
    parser.add_argument('--max-requests', type=int, required=True)
    parser.add_argument('--minimum-ms', type=int,
                        help='Only prior successes at least this slow in the last timed run')
    parser.add_argument('--live', action='store_true', required=True,
                        help='Send sentences to TypeSafe, possibly billable')
    args = parser.parse_args()
    if args.minimum_ms is not None and args.minimum_ms < 1:
        parser.error('Set a positive time threshold')
    if args.max_requests <= 0:
        parser.error('Set a positive request cap')
    jobs = development_sample(args.archive, args.development)
    items = candidates(jobs, args.history, args.minimum_ms)
    start = time.monotonic()
    counts = prepare(items, args.directory, args.max_requests, jev_preview)
    print(dict(counts), 'seconds', round(time.monotonic()-start, 3))
    return int(bool(counts['error']))


if __name__ == '__main__':
    raise SystemExit(main())
