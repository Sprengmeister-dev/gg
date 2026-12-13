"""Recompute the scope contrasts and check the proposed diagnosis."""
from studie import *
from collections import defaultdict

def load(name):
    with (OUT/(name+'-Belege.jsonl')).open() as f:
        m=defaultdict(list)
        for line in f:
            d=json.loads(line)
            m[d['text']].append(d)
    return m

def signature(d, relocate=False):
    variables, facts = read_mrs(d['mrs'])
    if relocate:
        assert d['code']=='I'
        facts=[(k,p,tuple((role,d['neg'] if role=='LBL:' else value) for role,value in args))
               if k=='relation' and p.strip('"')=='_cause_a_rel' else (k,p,args)
               for k,p,args in facts]
    return canonical(variables,facts)

def paired(rows):
    # Strict control: keep every other fact, argument and property fixed.
    outside={signature(d) for d in rows if d['code']=='A'}
    return [d for d in rows if d['code']=='I' and signature(d,True) in outside]

def summarize(rows):
    if not rows:
        return '–'
    return ''.join(k for k in 'AIPKX' if any(d['code']==k for d in rows))

def main():
    models={n:load(n) for n in ['GG1311','GG1314','F','E']}
    current=models['GG1314']
    target=current[TARGET]
    with (OUT/'Zielsatz.jsonl').open('w', encoding='utf8') as out:
        for row in target:
            print(json.dumps(row, ensure_ascii=False), file=out)
    assert [d['group'] for d in target]==[1,1,1,2]
    assert len(paired(target))==3
    steps={'isect-slash-intro-vfin':'W','scop-h':'N','eps-vcomp-0':'E'}
    paths=[''.join(steps[x] for x in reversed(d['rules']) if x in steps) for d in target]
    assert paths==['EWN','WEN','WNE','NEW']
    with (OUT/'Zielsatz.txt').open('w',encoding='utf8') as f:
        print(TARGET+'\nGG 1314   ACE 0.9.34',file=f)
        print('W = isect-slash-intro-vfin, N = scop-h, E = eps-vcomp-0 (von unten nach oben)',file=f)
        for d,path in zip(target,paths):
            print('Baum',d['rank'],'   Gruppe',d['group'],d['code'],'  ',path,
                  '    LBL(Grund)',d['why'],'    LBL(nicht)',d['neg'],
                  '   ',d['hole'],'qeq',d['qeq'],file=f)
        for i in [0,3]:
            d=target[i]
            print(f"\nGruppe {d['group']}    Baum {d['rank']}\n",file=f)
            print(d['mrs'].replace(' ] RELS:', ' ]RELS:').replace(' ]  [ ',' ]\n  [ ').replace('RELS: < [','\nRELS: <\n  [').replace(' > HCONS:', ' >\nHCONS:'),file=f)
    for d in target:
        assert d['wh']==[d['reason']]
        assert d['target']==[['_sagen_v_n-a-d-haben_rel',d['qeq']]]
        assert 'haben-aux-gen' in d['rules'] and 'sagen-ditr-var' in d['rules']
    print('Alle drei inneren Bäume ergeben nach Versetzen genau eines Labels Gruppe 2.')
    print('Signaturen bei synthetischen verneinten Tests, ohne Vollverb haben:')
    core=[c for c in stimuli() if c[0]!='K' and c[4]=='1']
    assert len(core)==64
    with (OUT/'Vergleich.tsv').open('w') as out:
        w=csv.writer(out,delimiter='\t',lineterminator='\n')
        w.writerow(['Set','Form','Tempus','Satz',*models,'Paar_GG1314'])
        for n,data in models.items():
            for form in ['direkt','eingebettet']:
                for t in [0,1]:
                    a=Counter()
                    for _,_,f,tense,_,s in core:
                        if f==form and (tense in TENSES[2:])==t:
                            a[summarize([d for d in data[s] if 'haben-t' not in d['rules']])]+=1
                    print(n,form,'zusammengesetzt' if t else 'einfach',dict(a))
        for idx,_,f,tense,_,s in core:
            vals=[[d for d in data[s] if 'haben-t' not in d['rules']] for data in models.values()]
            w.writerow([idx,f,tense,s,*map(summarize,vals),int(bool(paired(vals[1])))])
    print('Kontrollen einschließlich Vollverb haben:')
    for n,data in models.items():
        print(n,'Tests / geparst / Bäume / Gruppen',len(list(stimuli())),
              sum(bool(v) for v in data.values()),sum(map(len,data.values())),
              sum(len(set(d['group'] for d in v)) for v in data.values()))
        print('Zielsatz',Counter(d['code'] for d in data[TARGET]))
    for name in ['F','E']:
        lost=added=0
        for *_,s in stimuli():
            a={signature(d) for d in current[s]}
            b={signature(d) for d in models[name][s]}
            lost+=len(a-b)
            added+=len(b-a)
        print(name,'Gruppen entfernt / ergänzt',lost,added)
    for cond in ('direkt','eingebettet'):
        ss=[s for _,_,f,t,_,s in core if f==cond and t in TENSES[2:] and current[s]]
        print(cond,'Labelpaare',sum(bool(paired(current[s])) for s in ss),'von',len(ss))
    # Idealized deletion is not a recommendation. Test how often it would empty a sentence.
    sentences=[s for *_,s in core if current[s]]
    print('Bei Löschung aller I ohne Alternative:',sum(summarize(current[s])=='I' for s in sentences),'von',len(sentences))

if __name__=='__main__':
    main()
