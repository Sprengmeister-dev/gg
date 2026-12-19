"""Build the local, text-bearing view of the comparison. No remote assets."""
import argparse
from collections import Counter
import csv
from html import escape
import json
from pathlib import Path


def intervals(s):
    return {tuple(map(int, v.split('-'))) for v in s.split('|') if v}


def highlighted(text, old, new):
    bounds = sorted({0,len(text)} | {i for span in old for i in span})
    result = []
    for a,b in zip(bounds,bounds[1:]):
        sites={s for s in old if s[0]<=a and b<=s[1]}
        part=escape(text[a:b])
        if sites:
            cls='green' if sites<=new else 'yellow'
            part=f'<mark class="{cls}">{part}</mark>'
        result.append(part)
    return ''.join(result)


FOCUS = dict(name='Namen und Fachausdrücke', schreibung='Schreibung',
             grenze='Zeichen und Satzgrenzen', lexik='Wortschatz und Flexion',
             ellipse='Ergänzungsstriche', limit='Ressourcenlimit')


def render(corpus, rows, target, focus=None):
    if len(rows)!=len(corpus) or set(corpus)!={r['id'] for r in rows}:
        raise ValueError("Incomplete comparison")
    if focus is not None and set(focus)!={r['id'] for r in rows if r['gaps']!=r['covered']}:
        raise ValueError("Review changed residuals before reusing the manual classification")
    labels=dict(ok='Lesart',zero='Keine Lesart',lex='Wortlücke',limit='Limit')
    counts=Counter((r['before'],r['after']) for r in rows)
    gained=sum(n for (a,b),n in counts.items() if a!='ok' and b=='ok')
    lost=sum(n for (a,b),n in counts.items() if a=='ok' and b!='ok')
    parts=[]
    for r in rows:
        k=r['id']
        a,b=r['before'],r['after']
        kind='gap' if r['gaps'] else 'pp' if r['pp'] else 'other'
        old=intervals(r['gaps'] or r['pp'])
        new=intervals(r['covered'] or r['joined'])
        if not new<=old:
            raise ValueError(k)
        state='plus' if a!='ok' and b=='ok' else 'minus' if a=='ok' and b!='ok' else 'same'
        flag='hit' if new else 'none' if old else ''
        topic=(focus or {}).get(k,'')
        desc={'gap':'Wortabdeckung','pp':'Präposition und Nomen','other':'Vergleich'}[kind]
        if old:
            desc+=f' · {len(new)}/{len(old)}' if b!='limit' else ' · offen'
        if topic:
            desc+=' · Prüfbereich: '+FOCUS[topic]
        parts.append(f'<article class="{kind} {state} {flag} {topic}"><small>{escape(k)} · {desc}</small>'
                     f'<strong>{labels[a]} → {labels[b]}</strong>'
                     f'<p>{highlighted(corpus[k],old,new)}</p></article>')
    head="""<!doctype html><html lang="de"><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1">
<title>GG · Korpusvergleich</title><style>
body{margin:auto;padding:3vw;max-width:980px;background:#eff3f5;color:#182c41;font:17px/1.55 system-ui}
h1{line-height:1.15}article,header{background:white;border-radius:16px;padding:1.2rem;margin:12px 0}
header{position:sticky;top:0;box-shadow:0 4px 14px #223c5110}mark{padding:2px 0;border-radius:4px}
.yellow{background:#ffecb4}.green{background:#a6efdb}strong{float:right;font-size:14px}
.plus strong{color:#00634b}.minus strong{color:#af2840}small{color:#48677e}p{margin:8px 0 0}
select,input{font:inherit;padding:.3rem;max-width:100%;border:1px solid #a2b2be;border-radius:6px;background:white;color:inherit}
@media(max-width:720px){strong{float:none;display:block}header{position:static}}</style>
<h1>GG · Korpusvergleich</h1>"""
    head+=f'<b>{len(rows)} Eingaben · {gained} neue Treffer · {lost} entfallene Treffer</b>'
    head+="""<p>Links steht das Ergebnis von GG 1335, rechts der neue Stand.
<mark class="green">Grün</mark> zeigt wieder vorhandene Kanten.
<mark class="yellow">Gelb</mark> zeigt offene Stellen, auch bei abgebrochener Suche.
Eine Kante kann Teil einer anderen Lesart sein. Auch Fragmente zählen als Treffer.</p>
<header><input type="search" placeholder="Text oder ID" aria-label="Suchen">
<select aria-label="Zielgruppe"><option value="">Alle Gruppen</option><option value="gap">Wortabdeckung</option><option value="pp">Präposition und Nomen</option></select>
<select aria-label="Ergebnis"><option value="">Alle Ergebnisse</option><option selected value="plus">Neue Treffer</option>
<option value="minus">Entfallene Treffer</option><option value="hit">Kante vorhanden</option><option value="none">Keine Kante ergänzt</option></select>
"""
    if focus:
        head+='<select aria-label="Offene Wortstellen"><option value="">Alle Prüfbereiche</option>'
        head+=''.join(f'<option value="{k}">{v}</option>' for k,v in FOCUS.items())+'</select>'
    head+='<span id="n" aria-live="polite"></span></header><main>'
    tail="""</main><script>
const [query,...filters]=document.querySelectorAll('input,select'),items=[...document.querySelectorAll('article')];
function update(){let n=0;for(const r of items){
r.hidden=!filters.every(e=>!e.value||r.classList.contains(e.value))||
!r.textContent.toLowerCase().includes(query.value.toLowerCase());if(!r.hidden)n++}
document.getElementById('n').textContent=' · '+n}
query.oninput=update;for(const e of filters)e.onchange=update;
if(filters[2])filters[2].onchange=()=>{if(filters[2].value){filters[0].value='gap';filters[1].value=''}update()};
update()
</script></html>"""
    target.write_text(head+''.join(parts)+tail,encoding='utf8')


if __name__=='__main__':
    p=argparse.ArgumentParser(description=__doc__)
    p.add_argument('--residuals',type=Path)
    for key in ('corpus','table','target'):
        p.add_argument(key,type=Path)
    args=p.parse_args()
    with args.corpus.open(encoding='utf8') as f:
        texts={r['id']:r['text'] for r in map(json.loads,f)}
    focus=None
    if args.residuals:
        with args.residuals.open(encoding='utf8') as f:
            focus={r['id']:r['focus'] for r in csv.DictReader(f,delimiter='\t')}
    with args.table.open(encoding='utf8') as f:
        render(texts,list(csv.DictReader(f,delimiter='\t')),args.target,focus)
