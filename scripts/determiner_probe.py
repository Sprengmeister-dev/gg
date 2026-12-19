"""Independent follow-up for adjacent adposition and singular noun sites."""
import argparse
import json
from pathlib import Path

from lexical_coverage import measure
from localize import align, load


def variants(row):
    if row["stage"] != "local":
        return
    words, text = align(row), row["text"]
    articles = dict(Nom=("der","die","das"),Acc=("den","die","das"),
                    Dat=("dem","der","dem"),Gen=("des","der","des"))
    genders = ("Masc","Fem","Neut")
    seen = set()
    for site in row["sites"]:
        h, d = site["head"], site["dep"]
        head, dep = words[h], words[d]
        if not (head["pos"]=="NOUN" and dep["pos"]=="ADP" and dep["rel"]=="case"
                and h==d+1 and len(site["ids"])==2 and h not in seen):
            continue
        f = head["feats"]
        if f.get("Number")!="Sing" or f.get("Case") not in articles or f.get("Gender") not in genders:
            continue
        a = head["span"][0]
        if not text[dep["span"][1]:a].isspace():
            continue
        if any(w["head"]==h and w["rel"].split(":")[0]=="det" for w in words.values()):
            continue
        seen.add(h)
        article = articles[f["Case"]][genders.index(f["Gender"])]
        yield dict(id=row["id"], token=h, article=article, text=text[:a]+article+" "+text[a:])


if __name__=="__main__":
    p=argparse.ArgumentParser(description=__doc__)
    p.add_argument("out",type=Path)
    p.add_argument("--ace",required=True)
    p.add_argument("--image",required=True)
    p.add_argument("--workers",type=int,default=2)
    p.add_argument("--timeout",type=int,default=14)
    p.add_argument("--memory",type=int,default=900)
    args=p.parse_args()
    tests=[v for r in load(args.out) for v in variants(r)]
    jobs=[(t["id"],t["text"]) for t in tests]
    with (args.out/"articles.jsonl").open("w", encoding="utf8") as f:
        for t, result in zip(tests,measure(args,jobs)):
            print(json.dumps({**t, **result}, ensure_ascii=False),file=f,flush=True)
