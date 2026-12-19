"""Export an offline inspector and text-free tables from local diagnostic data."""
import argparse
from collections import Counter, defaultdict
import csv
import json
from pathlib import Path

from determiner_probe import variants
from localize import align, load, probes, trim


def signature(hit):
    _, rule, arg, path, a, b = hit
    return (rule, arg, path, *sorted((a,b)))


def rank(rows):
    # Each sentence votes at most once per category. Exclude whole sentences
    # where failure to build a sign would almost directly predict the outcome.
    counts = defaultdict(lambda: defaultdict(Counter))
    ordinary = Counter()
    for row in rows:
        if not row["cover"]:
            continue
        words = align(row)
        n = sum(w["pos"]!="PUNCT" for w in words.values())
        group = (row["id"].partition("-")[0], (n-1)//7)
        whole = trim(row["text"],0,len(row["text"]))
        observed, missing, successful_hits = set(), set(), set()
        for c in row["options"]:
            if not c["missing"] and row["status"]=="ok":
                successful_hits.update(map(signature,c["hits"]))
            if (c["a"],c["b"])==whole:
                continue
            observed.add(c["name"])
            if c["missing"] and c in row["sites"]:
                missing.add(c["name"])
        ordinary.update(successful_hits)
        for name in observed:
            cell = counts[name][group]
            cell[row["status"]] += 1
            if name in missing:
                cell[row["status"]+"_miss"] += 1
    ranking = []
    for name, groups in counts.items():
        total = sum(groups.values(),Counter())
        matched = [g for g in groups.values() if g["ok"]>=3 and g["zero"]]
        excess = sum(g["zero_miss"]-g["zero"]*g["ok_miss"]/g["ok"] for g in matched)
        ranking.append(dict(name=name, zero=total["zero"], miss=total["zero_miss"],
                            ok=total["ok"], noise=total["ok_miss"],
                            compared=sum(g["zero"] for g in matched),
                            score=round(excess,2)))
    return sorted(ranking,key=lambda x:(-x["score"],x["name"])), ordinary


def table(path, records):
    with path.open("w",encoding="utf8",newline="") as f:
        writer = csv.DictWriter(f, fieldnames=list(records[0]),delimiter="\t",lineterminator="\n")
        writer.writeheader()
        writer.writerows(records)


def render(rows, experiments, out, articles=(), roots=()):
    ranking, ordinary = rank(rows)
    forest = {t["id"]: t["status"] for t in roots}
    if roots and (len(roots)!=len(forest) or set(forest)!={r["id"] for r in rows if r["stage"]=="full"}):
        raise ValueError("Mismatched root probes")
    by_id = defaultdict(dict)
    expected = {(t["id"],t["arm"]):t for r in rows for t in probes(r)}
    for t in experiments:
        if t["arm"] in by_id[t["id"]]:
            raise ValueError("Duplicate probe")
        original = expected.pop((t["id"],t["arm"]))
        if any(t[k]!=v for k,v in original.items()):
            raise ValueError("Stale probes")
        by_id[t["id"]][t["arm"]] = t
    if experiments and expected:
        raise ValueError("Incomplete probes")
    insertions = defaultdict(list)
    expected = {(t["id"],t["token"]):t for r in rows for t in variants(r)}
    for t in articles:
        original = expected.pop((t["id"],t["token"]))
        if any(t[k]!=v for k,v in original.items()):
            raise ValueError("Stale article probes")
        insertions[t["id"]].append(t)
    if articles and expected:
        raise ValueError("Incomplete article probes")
    items, records = [], []
    for r in rows:
        words = align(r)
        sites = [dict(s) for s in r["sites"]] if r["stage"] in ("local","ok","full") else []
        root = forest.get(r["id"],"")
        changes = insertions[r["id"]]
        tests = by_id[r["id"]]
        gaps = sorted({words[i]["span"] for i in r["gaps"]})
        records.append(dict(id=r["id"], sample=r["sample"], status=r["status"],
             stage=r["stage"], forest=root, parts=len(r["cover"]), dropped=r["lost"],
             gaps="|".join(f"{a}-{b}" for a,b in gaps),
             candidates="|".join(f'{s["a"]}-{s["cut"]}-{s["b"]} {s["name"]}' for s in sites),
             witnesses=sum(bool(c["hits"]) for c in sites),
             target=tests.get("target",{}).get("status",""),
             articles="|".join(str(t["token"])+"="+t["status"] for t in changes),
             control=tests.get("control",{}).get("status","")))
        for c in sites:
            c["hits"] = [[*h, ordinary[signature(h)]] for h in c["hits"]]
            for key in ("dep","head"):
                c[key] = words[c[key]]["form"]
        item = {k:r.get(k) for k in ("id","sample","text","stage","cover","form","position","lost")}
        if root in ("ok","zero"):
            item["stage"]="unpack" if root=="ok" else "root"
        items.append(dict(item, gaps=gaps, sites=sites, tests=tests, articles=changes))
    table(out/"sentences.tsv", records)
    if ranking:
        table(out/"ranking.tsv", ranking)
    data = json.dumps([items,ranking],ensure_ascii=False).replace("<","\\u003c")
    template = Path(__file__).with_name("diagnosis.html").read_text(encoding="utf8")
    (out/"index.html").write_text(template.replace("/*DATA*/",data),encoding="utf8")
    print(Counter(r["stage"] for r in rows))
    print(Counter((r["target"],r["control"]) for r in records))
    print("Local sites with witnesses:",sum(bool(r["witnesses"]) for r in records if r["stage"]=="local"))
    print("Dropped:",sum(r["dropped"] for r in records))


if __name__=="__main__":
    p=argparse.ArgumentParser(description=__doc__)
    p.add_argument("out",type=Path)
    args=p.parse_args()
    def read(name):
        path=args.out/name
        return [json.loads(s) for s in path.read_text(encoding="utf8").splitlines()] if path.exists() else []
    render(load(args.out),read("probes.jsonl"),args.out,read("articles.jsonl"),read("roots.jsonl"))
