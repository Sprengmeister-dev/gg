"""Measure ACE coverage on German UD data, with POS guessing off.

Each gap is the first reported by ACE in a sentence. The JSONL output
contains sentence IDs instead of redistributing the corpus.
"""
import argparse
from collections import deque
from concurrent.futures import ThreadPoolExecutor
from itertools import islice
import json
import os
from pathlib import Path
import random
import re
import subprocess
from threading import local
from time import monotonic

MEMORY_WARNING = re.compile('too much RAM|RAM limit|memory limit|exhausted|out of memory', re.I)
TIME_WARNING = re.compile('taking too long|out of time', re.I)


def corpus(path):
    for block in path.read_text(encoding="utf8").strip().split("\n\n"):
        metadata = dict(line[2:].split(" = ",1) for line in block.splitlines()
                        if line.startswith("# ") and " = " in line)
        yield metadata["sent_id"], metadata["text"]


def ordered_results(pool, parse, jobs, window):
    """Keep enough work behind a slow sentence without queueing the corpus."""
    if window < 1:
        raise ValueError('Expected a positive submission window')
    jobs = iter(jobs)
    pending = deque(pool.submit(parse, job) for job in islice(jobs, window))
    try:
        while pending:
            yield pending.popleft().result()
            for job in jobs:
                pending.append(pool.submit(parse, job))
                break
    finally:
        for future in pending:
            future.cancel()


def limit_reason(status):
    """Preserve overlapping warnings without exposing ACE diagnostics."""
    memory = MEMORY_WARNING.search(status)
    timeout = TIME_WARNING.search(status)
    if memory and timeout:
        return "both"
    if memory:
        return "memory"
    if timeout:
        return "timeout"
    return None


def measure(args, jobs, observe=None, *, forest=False, roots=None, guidance=None, timings=False):
    worker = local()
    processes = []
    command = [args.ace, "-g", args.image, "-n", "1", "-R", "--timeout", str(args.timeout),
               "--max-chart-megabytes", str(args.memory), "--max-unpack-megabytes", str(args.memory)]

    if roots:
        command.extend(['-r', ' '.join(roots)])
    if forest:
        command.append('-O')

    def parse(job):
        if not timings and guidance is None:
            return ordinary(job)
        start = monotonic()
        hint = guidance(job[1]) if guidance else None
        if hint:
            hint['jev_ms'] = round(1000 * (monotonic()-start))
        if hint and hint['jev'] == 'hit':
            result = dict(id=job[0], status='ok')
        else:
            result = ordinary(job)
        if hint:
            result.update(hint)
        if timings:
            result['elapsed_ms'] = round(1000 * (monotonic()-start))
        return result

    def ordinary(job):
        key, text = job
        if not hasattr(worker, "ace"):
            worker.ace = subprocess.Popen(command, encoding="utf8", stdin=subprocess.PIPE,
                stdout=subprocess.DEVNULL, stderr=subprocess.PIPE,
                env=dict(os.environ, LC_ALL="en_US.UTF-8"))
            # Some ACE type names in diagnostic witnesses contain invalid
            # UTF-8 (e.g. h\xe3\xa4ngen-sp-form). Preserve the byte escapes
            # on stderr only. Input and chart boundaries remain unchanged.
            worker.ace.stderr.reconfigure(errors="backslashreplace")
            processes.append(worker.ace)
        process = worker.ace
        process.stdin.write(text+"\n")
        process.stdin.flush()
        messages = []
        for line in process.stderr:
            messages.append(line)
            if re.match(r"NOTE: (?:\d+ readings|ignor)", line):
                break
        else:
            raise RuntimeError(f"ACE stopped at {key}: {''.join(messages)[-500:]}")
        if observe:
            observe(key, messages)
        status = "".join(messages)
        missing = re.search(r"lexemes do not span position (\d+) `(.*?)'!", status)
        if missing:
            return dict(id=key, status="lex", position=int(missing[1]), form=missing[2])
        if "NOTE: 1 readings" in status:
            return dict(id=key,status="ok")
        reason = limit_reason(status)
        if reason:
            return dict(id=key, status="limit", limit_reason=reason)
        if "NOTE: 0 readings" not in status:
            raise RuntimeError(f"Unclassified result at {key}: {status[-300:]}")
        return dict(id=key,status="zero")

    try:
        with ThreadPoolExecutor(args.workers) as pool:
            yield from ordered_results(pool, parse, jobs, 32 * args.workers)
    finally:
        for process in processes:
            with process:
                process.stdin.close()
                process.stderr.read()


def sample(gsd, hdt, control=False, blind=False):
    """Keep the HDT portion of the control separate from the development sample."""
    items = list(corpus(hdt))
    dev_hdt = random.Random(1311).sample(items, 800)
    if control or blind:
        excluded = {key for key, _ in dev_hdt}
        rest = [(key, text) for key, text in items if key not in excluded]
        rng = random.Random(191226)
        jobs = rng.sample(list(corpus(gsd)), 150) + rng.sample(rest, 150)
        if blind:
            # Draw only after development and the first control review.
            seen = {key for key, _ in jobs}
            rng = random.Random(191227)
            jobs = rng.sample([r for r in corpus(gsd) if r[0] not in seen], 150)
            jobs += rng.sample([r for r in rest if r[0] not in seen], 150)
        rng.shuffle(jobs)
        return jobs
    jobs = list(corpus(gsd)) + dev_hdt
    random.Random(42).shuffle(jobs)
    return jobs


def main():
    p = argparse.ArgumentParser(description=__doc__)
    p.add_argument("image",type=Path)
    p.add_argument("gsd",type=Path)
    p.add_argument("hdt",type=Path)
    p.add_argument("--ace",default="ace")
    p.add_argument("--timeout",type=int,default=14)
    p.add_argument("--memory",type=int,default=900)
    p.add_argument("--workers",type=int,default=4)
    p.add_argument("--only",nargs="+")
    group = p.add_mutually_exclusive_group()
    group.add_argument("--control", action="store_true",
                       help="Use GSD train and HDT dev for the separate 300-item control sample")
    group.add_argument("--blind", action="store_true",
                       help="Use GSD train and HDT dev for the final disjoint 300-item sample")
    args = p.parse_args()
    jobs = sample(args.gsd, args.hdt, args.control, args.blind)
    if len(dict(jobs)) != len(jobs):
        p.error("Duplicate sentence ID")
    if args.only:
        jobs = [(k,t) for k,t in jobs if k in args.only]
        if len(jobs)!=len(set(args.only)):
            p.error("ID outside evaluation sample")
    for row in measure(args,jobs):
        print(json.dumps(row,ensure_ascii=False),flush=True)


if __name__=="__main__":
    main()
