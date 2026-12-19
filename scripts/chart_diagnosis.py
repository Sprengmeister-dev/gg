"""Record ACE diagnostic traces for a CoNLL-U corpus or an ID manifest."""
import argparse
import csv
import gzip
import hashlib
import json
from itertools import chain
from pathlib import Path
from lexical_coverage import measure


def sentences(paths, manifest=None):
    wanted = None
    if manifest:
        with manifest.open(encoding="utf8") as f:
            rows = list(csv.DictReader(f, delimiter="\t"))
        wanted = {r["id"]: r["sample"] for r in rows}
        if len(rows) != len(wanted):
            raise ValueError("Duplicate manifest IDs")
    seen = set()
    for path in paths:
        with path.open(encoding="utf8") as f:
            meta, tokens = {}, []
            for line in chain(f, ("\n",)):
                if line.startswith("# "):
                    k, _, v = line[2:].rstrip().partition(" = ")
                    meta[k] = v
                elif line.strip():
                    if not line.startswith("#"):
                        tokens.append(line.rstrip().split("\t")[:8])
                elif tokens:
                    key = meta["sent_id"]
                    if wanted is None or key in wanted:
                        if key in seen or not meta["text"].strip():
                            raise ValueError(key)
                        seen.add(key)
                        yield dict(id=key, text=meta["text"], tokens=tokens,
                                   sample=wanted[key] if wanted else path.stem)
                    meta, tokens = {}, []

    if wanted and wanted.keys() - seen:
        raise ValueError(f"Missing IDs: {wanted.keys()-seen}")


def trace(out, key):
    return out / (hashlib.sha256(key.encode()).hexdigest()+".gz")


def main():
    p = argparse.ArgumentParser(description=__doc__)
    p.add_argument("paths", type=Path, nargs="+")
    p.add_argument("--manifest", type=Path)
    p.add_argument("--out", type=Path, required=True)
    p.add_argument("--ace", required=True)
    p.add_argument("--image", required=True)
    p.add_argument("--workers", type=int, default=4)
    p.add_argument("--timeout", type=int, default=14)
    p.add_argument("--memory", type=int, default=900)
    args = p.parse_args()
    args.out.mkdir(parents=True, exist_ok=True)
    data = list(sentences(args.paths, args.manifest))
    def observe(key, messages):
        with gzip.open(trace(args.out, key), "wt", compresslevel=2, encoding="utf8") as f:
            for line in messages:
                if line.startswith("@G\t"):
                    f.write(line[3:])
    with (args.out/"corpus.jsonl").open("w", encoding="utf8") as f:
        jobs = [(r["id"], r["text"]) for r in data]
        for n, (r, result) in enumerate(zip(data, measure(args, jobs, observe)), 1):
            if result["status"] in ("ok","zero"):
                with gzip.open(trace(args.out, r["id"])) as stream:
                    if not stream.read(1):
                        raise ValueError("Missing trace, use ace-diagnose")
            print(json.dumps({**r, **result}, ensure_ascii=False), file=f, flush=True)
            if n % 100 == 0 or n == len(data):
                print(n, flush=True)


if __name__ == "__main__":
    main()
