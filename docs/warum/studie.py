"""Reproduce the ACE scope study from docs/warum in the GG repository."""
import argparse
import csv
from collections import Counter
import hashlib
import json
import os
from pathlib import Path
import re
import subprocess
import sys

HERE = Path(__file__).resolve().parent
ROOT = HERE.parents[1]
OUT = ROOT / 'build' / 'warum'
OUT.mkdir(parents=True, exist_ok=True)
ACE = Path(os.environ.get('ACE_REPO', ROOT.parent / 'ace')).resolve()
BUILD = ACE / 'build'
sys.path.insert(0, str(ACE / 'explorer'))
from mrs_groups import read_mrs, canonical

TARGET = 'Warum hast du es mir nicht gesagt?'
# Each row has the same subject, the same complements and a simple lexical verb.
# Each tensed form appears both in a matrix question and below 'Ich frage mich'.
PARADIGMS = [
    ('sagen', 'du es mir', 'sagst', 'sagtest', 'hast', 'hattest', 'gesagt'),
    ('sagen', 'du das', 'sagst', 'sagtest', 'hast', 'hattest', 'gesagt'),
    ('sehen', 'du ihn', 'siehst', 'sahst', 'hast', 'hattest', 'gesehen'),
    ('lesen', 'du das Buch', 'liest', 'lasest', 'hast', 'hattest', 'gelesen'),
    ('schlafen', 'er', 'schläft', 'schlief', 'hat', 'hatte', 'geschlafen'),
    ('kommen', 'er', 'kommt', 'kam', 'ist', 'war', 'gekommen'),
    ('helfen', 'er ihr', 'hilft', 'half', 'hat', 'hatte', 'geholfen'),
    ('fragen', 'sie ihn', 'fragt', 'fragte', 'hat', 'hatte', 'gefragt'),
]
TENSES = ('Präsens', 'Präteritum', 'Perfekt', 'Plusquamperfekt')


def stimuli():
    for i, (v, args, *forms) in enumerate(PARADIGMS, 1):
        for j, (tense, finite) in enumerate(zip(TENSES, forms)):
            for emb in (False, True):
                for neg in (True, False):
                    vp = args + (' nicht' if neg else '') + (' '+forms[4] if j >= 2 else '')
                    s = (f'Ich frage mich, warum {vp} {finite}.' if emb
                         else f'Warum {finite} {vp}?')
                    yield (str(i), v, 'eingebettet' if emb else 'direkt', tense, str(int(neg)), s)
    for line in (HERE / 'Kontraste.tsv').read_text().splitlines():
        if not line or line.startswith('#'):
            continue
        kind, text = line.split('\t')
        yield ('K', kind, '-', '-', str(int(bool(re.search(r'\bnicht\b',text)))), text)


def run(ace, image, texts):
    proc = subprocess.run([ace, '-g', image, '-n', '501', '--timeout', '15',
                           '--max-chart-megabytes', '900','--max-unpack-megabytes', '900'],
                          env=dict(os.environ, LC_ALL='en_US.UTF-8'), check=True,
                          capture_output=True, input='\n'.join(texts)+'\n', encoding='utf8')
    if re.search('RAM limit|exhausted|taking too long|too much RAM', proc.stderr):
        raise RuntimeError(proc.stderr[-1600:])
    groups = []
    for line in proc.stdout.splitlines():
        if line.startswith(('SKIP:', 'SENT:')):
            groups.append([])
        elif line.startswith('[ LTOP:'):
            groups[-1].append(line.split(' ; ',1))
    if len(groups)!=len(texts) or any(len(g)>=501 for g in groups):
        raise RuntimeError('Incomplete run')
    return groups


def inspect(mrs):
    variables, facts = read_mrs(mrs)
    rel = [(p.strip('"'),dict(args)) for k,p,args in facts if k=='relation']
    causes = [r for p,r in rel if p=='_cause_a_rel']
    negs = [r for p,r in rel if p=='_neg_a_rel']
    qeq = {dict(a)['left']:dict(a)['right'] for k,p,a in facts if k=='HCONS:' and p=='qeq'}
    meta = {}
    if len(causes)!=1:
        return 'X',meta
    c = causes[0]
    e = c['ARG1:']
    meta.update(why=c['LBL:'], event=e, target=[(p,r['LBL:']) for p,r in rel if r.get('ARG0:')==e],
                reason=c['ARG2:'], wh=[r['ARG0:'] for p,r in rel if p=='wh_q_rel'])
    if not negs:
        return ('K' if any(p=='_neg_x_rel' for p,r in rel) else 'P'),meta
    if len(negs)!=1:
        return 'X',meta
    n = negs[0]
    end = qeq.get(n['ARG1:'])
    meta.update(neg=n['LBL:'], hole=n['ARG1:'], qeq=end)
    # Pure label diagnostics, independent of rank and choice of event identifiers.
    if end and c['LBL:']==n['LBL:']!=end:
        return 'A',meta
    if c['LBL:']==end and c['LBL:']!=n['LBL:']:
        return 'I',meta
    return 'X',meta


def main():
    ap=argparse.ArgumentParser(description=__doc__)
    ap.add_argument('name')
    ap.add_argument('image',type=Path,nargs='?',default=BUILD/'gg.dat')
    ap.add_argument('--ace',type=Path,default=BUILD/'ace')
    opt=ap.parse_args()
    ss=list(stimuli())
    assert len({r[-1] for r in ss})==len(ss)
    results=run(opt.ace,opt.image,[r[-1] for r in ss])
    with open(OUT/(opt.name+'.tsv'),'w',encoding='utf8') as f, open(OUT/(opt.name+'-Belege.jsonl'),'w',encoding='utf8') as evidence:
        w=csv.writer(f,delimiter='\t',lineterminator='\n')
        w.writerow('Set Verb Form Tempus nicht Satz Bäume Gruppen A I P K X'.split())
        for case, rows in zip(ss,results):
            groups={}
            for rank,(mrs,tree) in enumerate(rows,1):
                key=canonical(*read_mrs(mrs))
                code,meta=inspect(mrs)
                idx,prev=groups.setdefault(key,(len(groups)+1,code))
                assert prev==code
                rules=re.findall(r'\(\d+ ([^ ]+) ',tree)
                data=dict(text=case[-1],rank=rank,group=idx,code=code,**meta,rules=rules,mrs=mrs)
                if case[-1]==TARGET:
                    data['tree']=tree
                print(json.dumps(data,ensure_ascii=False),file=evidence)
            counts=Counter(c for i,c in groups.values())
            w.writerow([*case,len(rows),len(groups),*(counts[c] for c in 'AIPKX')])
    print(opt.name,len(results),sum(map(bool,results)),sum(map(len,results)),
          hashlib.sha256(opt.image.read_bytes()).hexdigest())


if __name__=='__main__':
    main()
