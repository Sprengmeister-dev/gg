"""Measure recovery of specific GG chart spans on the unchanged original texts."""
import argparse
import csv
from pathlib import Path
from lexical_coverage import measure
from localize import align, chart, diagnose, load, trim


def prepositions(row):
    if row['stage']!='local':
        return []
    return sorted({(s['a'],s['b']) for s in row['sites'] if s['name']=='case ADP ← NOUN'})


def compare(args):
    pending = {}
    def observe(key, messages):
        pending[key] = [s[3:] for s in messages if s.startswith('@G\t')]
    baseline = load(args.baseline)
    selected = [r for r in baseline if r['gaps'] or prepositions(r)]
    if not args.targets_only:
        selected.extend(r for r in baseline if not r['gaps'] and not prepositions(r))
    jobs = [(r['id'],r['text']) for r in selected]
    for row, result in zip(selected, measure(args,jobs,observe)):
        text = row['text']
        lines = pending.pop(row['id'])
        if not lines and result['status'] in ('ok','zero'):
            raise ValueError("Missing chart trace. Use ace-diagnose.")
        current = dict(row, **result)
        diagnose(current, lines)
        words = align(row)
        targets = prepositions(row)
        gaps = {trim(text,*words[i]['span']) for i in row['gaps']}
        complete = result['status'] in ('ok','zero') and lines and lines[0].startswith("B\t")
        spans = chart(lines,text)[0] if complete else {}
        recovered = [(a,b) for a,b in gaps if any(x<=a and b<=y for x,y in spans)]
        def encode(items):
            return '|'.join(f'{a}-{b}' for a,b in sorted(items))
        yield dict(id=row['id'], sample=row['sample'], before=row['status'], after=result['status'],
                   stage=row['stage'], current=current['stage'], gaps=encode(gaps),
                   covered=encode(recovered), pp=encode(targets),
                   joined=encode(s for s in targets if s in spans))


if __name__=='__main__':
    p=argparse.ArgumentParser(description=__doc__)
    p.add_argument('baseline',type=Path)
    p.add_argument('--ace',required=True)
    p.add_argument('--image',required=True)
    p.add_argument('--workers',type=int,default=4)
    p.add_argument('--timeout',type=int,default=14)
    p.add_argument('--memory',type=int,default=900)
    p.add_argument('--targets-only',action='store_true')
    args=p.parse_args()
    import sys
    for i, result in enumerate(compare(args)):
        if i==0:
            writer=csv.DictWriter(sys.stdout,fieldnames=list(result),delimiter='\t',lineterminator='\n')
            writer.writeheader()
        writer.writerow(result)
        sys.stdout.flush()
