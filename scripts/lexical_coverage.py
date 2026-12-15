"""Measure ACE coverage on German UD dev data, with POS guessing off.

Each gap is the first reported by ACE in a sentence. The JSONL output
contains sentence IDs instead of redistributing the corpus.
"""
import argparse
from concurrent.futures import ThreadPoolExecutor
import json
import os
from pathlib import Path
import random
import re
import subprocess
from threading import local


def corpus(path):
    for block in path.read_text(encoding="utf8").strip().split("\n\n"):
        metadata = dict(line[2:].split(" = ",1) for line in block.splitlines()
                        if line.startswith("# ") and " = " in line)
        yield metadata["sent_id"], metadata["text"]


def measure(args, jobs):
    worker = local()
    processes = []
    command = [args.ace, "-g", args.image, "-n", "1", "-R", "--timeout", str(args.timeout),
               "--max-chart-megabytes", str(args.memory), "--max-unpack-megabytes", str(args.memory)]

    def parse(job):
        key, text = job
        if not hasattr(worker, "ace"):
            worker.ace = subprocess.Popen(command, encoding="utf8", stdin=subprocess.PIPE,
                stdout=subprocess.DEVNULL, stderr=subprocess.PIPE,
                env=dict(os.environ, LC_ALL="en_US.UTF-8"))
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
        status = "".join(messages)
        missing = re.search(r"lexemes do not span position (\d+) `(.*?)'!", status)
        if missing:
            return dict(id=key, status="lex", position=int(missing[1]), form=missing[2])
        if "NOTE: 1 readings" in status:
            return dict(id=key,status="ok")
        if re.search("taking too long|RAM limit|memory limit|exhausted|out of memory", status, re.I):
            return dict(id=key,status="limit")
        if "NOTE: 0 readings" not in status:
            raise RuntimeError(f"Unclassified result at {key}: {status[-300:]}")
        return dict(id=key,status="zero")

    try:
        with ThreadPoolExecutor(args.workers) as pool:
            yield from pool.map(parse, jobs)
    finally:
        for process in processes:
            process.stdin.close()
            process.stderr.read()
            process.wait()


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
    args = p.parse_args()
    jobs = list(corpus(args.gsd))+random.Random(1311).sample(list(corpus(args.hdt)),800)
    if len(dict(jobs)) != len(jobs):
        p.error("Duplicate sentence ID")
    if args.only:
        jobs = [(k,t) for k,t in jobs if k in args.only]
        if len(jobs)!=len(set(args.only)):
            p.error("ID outside evaluation sample")
    random.Random(42).shuffle(jobs)
    for row in measure(args,jobs):
        print(json.dumps(row,ensure_ascii=False),flush=True)


if __name__=="__main__":
    main()
