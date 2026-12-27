"""Cross two diagnostics at a comma-delimited finite subordinate clause.

Keep both the substituted frame and the extracted clause separate from
coverage scores. Neither diagnostic string is a proposed repair.
"""
import argparse
from collections import Counter
import json
from pathlib import Path

from lexical_coverage import measure
from localize import align
from news_constituents import project
from news_coverage import SENTENCE_ROOTS, split

# Relative form and reference noun must be compatible. The role of the
# relative pronoun inside the clause can differ from that of its antecedent.
ANTECEDENTS = dict(Masc='Der Mann', Fem='Die Frau', Neut='Das Kind', Plur='Die Kinder')
ADVERBIALS = set('weil als bevor nachdem falls wenn obwohl während sobald solange bis damit '
                 'indem da seit seitdem ehe sofern obgleich zumal sodass'.split())


def frames(words, ids, rel, head):
    first = words[ids[0]]
    form = first['form'].lower()
    if rel == 'acl:relcl' or (rel == 'acl' and first['pos'] == 'PRON'
                               and first['feats'].get('PronType') == 'Rel'):
        if head not in words or words[head]['pos'] not in ('NOUN', 'PROPN', 'PRON'):
            return
        feats = words[head]['feats']
        num = 'Plur' if feats.get('Number') == 'Plur' else feats.get('Gender')
        if num in ANTECEDENTS:
            subj = ANTECEDENTS[num]
            yield 'relative', subj+', {}, '+('kommen.' if num == 'Plur' else 'kommt.'), (
                {'Masc':'der kommt', 'Fem':'die kommt', 'Neut':'das kommt', 'Plur':'die kommen'}[num])
    elif form in ('dass', 'ob'):
        yield form, 'Er weiß, {}.', form+' er kommt'
    elif form in ADVERBIALS and first['pos'] == 'SCONJ':
        yield 'adverbial', 'Er wartet, {}.', form+' er kommt'
    elif form in ('wann','warum','wie','wo','wer','was','wieso','woher','wohin','weshalb','womit'):
        yield 'question', 'Er weiß, {}.', 'wann er kommt'


def diagnostics(row):
    words = align(row)
    text = row['text']
    if ',' not in text or any(c in text for c in '„“”»«"()[]:;'):
        return
    for i, word in words.items():
        rel = word['rel']
        if rel not in ('acl:relcl', 'acl', 'advcl', 'ccomp', 'csubj', 'csubj:pass', 'xcomp'):
            continue
        span = project(words, i)
        if not span:
            continue
        ids, a, b = span
        if not (not a or text[:a].endswith(', ')) or not (
                text[b:].startswith(', ') or text[b:] in ('.','!','?')):
            continue
        if not any(words[k]['feats'].get('VerbForm') == 'Fin' for k in ids):
            continue
        for kind, carrier, replacement in frames(words, ids, rel, word['head']):
            if not a and kind == 'relative':
                continue
            clause = text[a:b]
            if not a:
                clause = clause[0].lower()+clause[1:]
                replacement = replacement[0].upper()+replacement[1:]
            yield dict(first=a, last=b, kind=kind, body=carrier.format(clause),
                       frame=text[:a]+replacement+text[b:])


def run(args):
    dev, _ = split(args.archive)
    cases, jobs = [], []
    with args.annotations.open(encoding='utf8') as annotations, args.scores.open(encoding='utf8') as scores:
        for n, line in enumerate(scores):
            row, score = json.loads(next(annotations)), json.loads(line)
            if ((row['id'], row['text']) != dev[n] or score['id'] != row['id']
                    or score['roots'] != 'sentence'):
                raise ValueError('Mismatched development data')
            if score['status'] in ('ok', 'zero'):
                for case in diagnostics(row):
                    for arm in ('frame', 'body'):
                        jobs.append(((len(cases), arm), case.pop(arm)))
                    cases.append(dict(case, id=row['id'], original=score['status']))
    with args.output.open('x', encoding='utf8') as out:
        for result in measure(args, jobs, roots=SENTENCE_ROOTS):
            i, arm = result['id']
            case = cases[i]
            case[arm] = result['status']
            if 'body' in case and 'frame' in case:
                print(json.dumps(case), file=out, flush=True)
    print(Counter((c['kind'], c['original'], c['body'], c['frame']) for c in cases))


if __name__ == '__main__':
    p = argparse.ArgumentParser(description=__doc__)
    for key in ('archive','annotations','scores','image','output'):
        p.add_argument(key, type=Path)
    p.add_argument('--ace', required=True)
    p.add_argument('--workers', type=int, default=1)
    p.add_argument('--memory', type=int, default=900)
    p.add_argument('--timeout', type=int, default=14)
    run(p.parse_args())
