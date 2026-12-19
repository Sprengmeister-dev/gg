"""Check full-span zero results against ACE's packed forest root test."""
import argparse
import json
from pathlib import Path

from lexical_coverage import measure
from localize import load


if __name__=="__main__":
    p=argparse.ArgumentParser(description=__doc__)
    p.add_argument("out",type=Path)
    p.add_argument("--ace",required=True)
    p.add_argument("--image",required=True)
    p.add_argument("--workers",type=int,default=2)
    p.add_argument("--timeout",type=int,default=14)
    p.add_argument("--memory",type=int,default=900)
    args=p.parse_args()
    jobs=[(r["id"],r["text"]) for r in load(args.out) if r["stage"]=="full"]
    with (args.out/"roots.jsonl").open("w", encoding="utf8") as f:
        for result in measure(args,jobs,forest=True):
            print(json.dumps(result),file=f,flush=True)
