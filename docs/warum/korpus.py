"""Count local UD tokens and direct dependencies. This is not scope annotation."""
from studie import BUILD, OUT, hashlib, csv

with (OUT/'Korpus.tsv').open('w', encoding='utf8') as out:
    table=csv.writer(out,delimiter='\t',lineterminator='\n')
    table.writerow(['Datei','Satz-ID','Fragewort','Kopfindex Fragewort','Kopfindex nicht','gemeinsamer Kopf'])
    for name in ('gsd-train.conllu', 'gsd.conllu', 'hdt.conllu'):
        path = BUILD/'coverage'/name
        data=path.read_bytes()
        n=wh=both=shared=0
        for block in data.decode().split('\n\n'):
            words=[l.split('\t') for l in block.splitlines() if l and l[0].isdigit() and l.split('\t')[0].isdigit()]
            if not words:continue
            n+=1
            idx=next(l.split(' = ')[-1] for l in block.splitlines() if l.startswith('# sent_id ='))
            why=[w for w in words if w[1].lower() in {'warum','wieso','weshalb','weswegen'}]
            neg=[w for w in words if w[1].lower()=='nicht']
            if not why:continue
            wh+=1
            if not neg:continue
            both+=1
            same=({w[6] for w in why}&{w[6] for w in neg})-{'0'}
            shared+=bool(same)
            table.writerow([path.name,idx,','.join(w[1] for w in why),','.join(w[6] for w in why),
                            ','.join(w[6] for w in neg),','.join(sorted(same)) or '–'])
        print(path.name,n,wh,both,shared,hashlib.sha256(data).hexdigest())
