"""Project UD attachments onto ACE charts and compare failures with successes."""
import argparse
from collections import Counter, defaultdict
import hashlib
from itertools import chain
import gzip
import json
from pathlib import Path

from chart_diagnosis import trace
from lexical_coverage import measure


def align(row):
    """Match surface forms exactly, sharing contracted spans across UD nodes."""
    text = row["text"]
    offset, words, spans = 0, {}, {}
    for fields in row["tokens"]:
        key, form, lemma, pos, _, feats, head, rel = fields
        if "." in key:
            continue
        ids = list(map(int, key.split("-")))
        i = ids[0]
        if i not in spans:
            while offset < len(text) and text[offset].isspace():
                offset += 1
            if not text.startswith(form, offset):
                return {}
            for n in range(i, ids[-1]+1):
                spans[n] = (offset, offset+len(form))
            offset += len(form)
        if len(ids) == 1:
            words[i] = dict(form=form, lemma=lemma, pos=pos, rel=rel, head=int(head),
                            feats=dict(f.split("=", 1) for f in feats.split("|") if "=" in f),
                            span=spans[i])
    return words if not text[offset:].strip() else {}


def trim(text, a, b):
    while a < b and not text[a].isalnum():
        a += 1
    while a < b and not text[b-1].isalnum():
        b -= 1
    return a, b


def chart(lines, text):
    starts, ends, edges, failed = {}, {}, {}, defaultdict(list)
    size = lost = 0
    for line in lines:
        kind, *v = line.rstrip("\n").split("\t")
        if kind == "B":
            size, lost = map(int, v)
        elif kind == "V":
            i, a, b = map(int, v)
            starts[i], ends[i] = a, b
        elif kind == "P":
            edges[int(v[0]), int(v[1])] = v[3:]
        elif kind == "F":
            failed[tuple(map(int, v[:3]))].append(v[3:])
    spans = defaultdict(list)
    paths = {0: []}
    for (i, k), heads in sorted(edges.items()):
        a, b = starts[i], ends[k]
        if 0 <= a < b <= len(text):
            x, y = trim(text, a, b)
            if x < y:
                spans[x, y].append((i, k))
        if i in paths and (k not in paths or len(paths[k]) > len(paths[i])+1):
            paths[k] = paths[i]+[[a,b,heads]]
    return spans, failed, paths.get(size-1, []), lost


def projections(words):
    """Grow connected intervals around a head by complete adjacent dependents."""
    children = defaultdict(list)
    order = []
    for i, w in words.items():
        if w["pos"] != "PUNCT":
            children[w["head"]].append(i)
            order.append(i)
    index = {i: j for j, i in enumerate(order)}
    blocks = {}
    for i in order:
        nodes, todo = set(), [i]
        while todo:
            j = todo.pop()
            if j in nodes:
                raise ValueError("Cyclic dependency")
            nodes.add(j)
            todo.extend(children[j])
        a, b = min(map(index.get, nodes)), max(map(index.get, nodes))+1
        if b-a == len(nodes):
            blocks[i] = a, b
    for h in order:
        deps = [j for j in children[h] if j in blocks]
        seen, todo = set(), [(index[h], index[h]+1)]
        while todo:
            a, b = todo.pop()
            if (a,b) in seen:
                continue
            seen.add((a,b))
            for j in deps:
                c, d = blocks[j]
                if d == a or b == c:
                    x, y = min(a,c), max(b,d)
                    todo.append((x,y))
                    yield h, j, order[x:max(a,c)], order[max(a,c):y]


def substitute(w):
    f = w["feats"]
    case, gender = f.get("Case"), f.get("Gender")
    if w["pos"] != "NOUN" or case not in ("Nom","Acc","Dat","Gen"):
        return None
    if f.get("Number") == "Plur":
        return "Kindern" if case == "Dat" else "Kinder"
    if f.get("Number") == "Sing":
        return dict(Masc="Mannes" if case=="Gen" else "Mann", Fem="Frau",
                    Neut="Kindes" if case=="Gen" else "Kind").get(gender)


def candidates(text, words, spans, failed):
    def interval(ids):
        lo, hi = ids[0], ids[-1]
        a, b = words[lo]["span"][0], words[hi]["span"][1]
        if (lo-1 in words and words[lo-1]["span"][1] > a or
                hi+1 in words and words[hi+1]["span"][0] < b):
            return None
        return trim(text, a, b)

    for h, j, left, right in projections(words):
        l, r = interval(left), interval(right)
        if not l or not r or l not in spans or r not in spans:
            continue
        splits = [(i,m,k) for i,m in spans[l] for n,k in spans[r] if m==n]
        if not splits:
            continue
        head, dep = words[h], words[j]
        name = dep["rel"]+" "+(dep["pos"]+" ← "+head["pos"] if j<h else head["pos"]+" → "+dep["pos"])
        a, b = l[0], r[1]
        missing = (a,b) not in spans
        hits = [e for split in splits for e in failed.get(split, [])]
        yield dict(name=name, a=a, b=b, cut=r[0], head=h, dep=j, missing=missing,
                   hits=hits, ids=left+right)


def minimal(options):
    missing = [c for c in options if c["missing"]]
    return [c for c in missing if not any(
        c["a"]<=d["a"] and d["b"]<=c["b"] and
        (d["a"],d["b"])!=(c["a"],c["b"]) for d in missing)]


def diagnose(row, lines):
    row.update(gaps=[], cover=[], options=[], sites=[], lost=0)
    status = row["status"]
    if status not in ("ok", "zero"):
        row["stage"] = status
        return
    text = row["text"]
    it = iter(lines)
    first = next(it, "")
    if not first.startswith("B\t"):
        row["stage"] = "ok" if status == "ok" else "unknown"
        return
    spans, failed, cover, lost = chart(chain((first,),it), text)
    words = align(row)
    options = list(candidates(text, words, spans, failed))
    sites = minimal(options)
    gaps = []
    if not cover:
        for i, w in words.items():
            x, y = trim(text, *w["span"])
            if x < y and not any(a<=x and y<=b for a,b in spans):
                gaps.append(i)
    stage = ("ok" if status == "ok" else "full" if len(cover)==1 else
             "unmapped" if not words else "gap" if gaps else "local" if sites else
             "partial" if cover else "unknown")
    row.update(gaps=gaps, cover=cover, options=options, sites=sites, lost=lost, stage=stage)


def probes(row):
    if row["stage"] not in ("local", "gap"):
        return
    words, text = align(row), row["text"]
    suspects = set(row["gaps"]) or {i for s in row["sites"] for i in (s["head"],s["dep"])}
    groups = defaultdict(list)
    for i, w in words.items():
        a, b = w["span"]
        replacement = substitute(w)
        if not replacement or replacement == w["form"] or text[a:b] != w["form"]:
            continue
        groups[i in suspects].append(dict(id=row["id"], token=i, old=w["form"],
            new=replacement, text=text[:a]+replacement+text[b:]))
    if not groups[True]:
        return
    # Select one pair per sentence, independently of ACE outcomes.
    for flag in (True, False):
        if groups[flag]:
            chosen = min(groups[flag], key=lambda t: hashlib.sha256(
                (t["id"]+"/"+str(t["token"])).encode()).digest())
            yield dict(chosen, arm="target" if flag else "control")


def load(out):
    rows = []
    with (out/"corpus.jsonl").open(encoding="utf8") as f:
        for line in f:
            row = json.loads(line)
            with gzip.open(trace(out, row["id"]), "rt", encoding="utf8") as lines:
                diagnose(row, lines)
            rows.append(row)
    return rows


def main():
    p = argparse.ArgumentParser(description=__doc__)
    p.add_argument("out", type=Path)
    p.add_argument("--ace")
    p.add_argument("--image")
    p.add_argument("--workers", type=int, default=4)
    p.add_argument("--timeout", type=int, default=14)
    p.add_argument("--memory", type=int, default=900)
    args = p.parse_args()
    rows = load(args.out)
    print(Counter(r["stage"] for r in rows), flush=True)
    tests = [t for r in rows for t in probes(r)]
    print(len(tests), "probes", flush=True)
    if args.ace:
        if not args.image:
            p.error("Provide --image with --ace")
        jobs = [(t["id"], t["text"]) for t in tests]
        with (args.out/"probes.jsonl").open("w", encoding="utf8") as f:
            for t, result in zip(tests, measure(args,jobs)):
                print(json.dumps({**t, **result}, ensure_ascii=False), file=f, flush=True)


if __name__=="__main__":
    main()
