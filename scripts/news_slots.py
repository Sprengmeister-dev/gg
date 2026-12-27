"""Test single inflected forms in syntactic environments, never as a fallback.

In particular a proper-name analysis does not establish the availability
of an ordinary plural noun. Keep the original form (including the case of
letters) except for a sentence-initial adjective moved inside the carrier.
"""
import argparse
import json
from pathlib import Path

from lexical_coverage import measure
from localize import align
from news_coverage import SENTENCE_ROOTS, split

ARTICLES = {
    'Masc': ('der', 'den', 'dem', 'des'),
    'Fem': ('die', 'die', 'der', 'der'),
    'Neut': ('das', 'das', 'dem', 'des'),
    'Plur': ('die', 'die', 'den', 'der'),
}
CASES = ('Nom', 'Acc', 'Dat', 'Gen')
ADJECTIVES = (('en', 'Die {} Männer kommen.'), ('e', 'Eine {} Frau kommt.'),
              ('er', 'Ein {} Mann kommt.'), ('es', 'Ein {} Kind kommt.'),
              ('em', 'Er spricht mit {} Personal.'))


def nominal_case(i, words):
    # HDT often puts inflection on the article or adposition. Avoid
    # treating every unmarked nmod or every verb object as genitive/accusative.
    word = words[i]
    values = {w['feats']['Case'] for w in words.values()
              if w['head'] == i and w['rel'] in ('case', 'det')
              and 'Case' in w['feats']}
    if 'Case' in word['feats']:
        values.add(word['feats']['Case'])
    if word['rel'].startswith('nsubj'):
        values.add('Nom')
    if len(values) == 1:
        return next(iter(values))


def slots(row):
    words = align(row)
    for i, word in words.items():
        form = word['form']
        if not form.replace('-', '').isalpha():
            continue
        pos, feats = word['pos'], word['feats']
        if pos in ('ADJ','ADV'):
            if not word['span'][0]:
                form = form[0].lower()+form[1:]
            if word['rel'] == 'amod' and pos == 'ADJ':
                for suffix, template in ADJECTIVES:
                    if form.endswith(suffix):
                        yield i, 'attribute', template.format(form)
                        break
            elif word['rel'] == 'advmod':
                yield i, 'adverb', f'Er arbeitet {form}.'
            elif pos == 'ADJ' and word['rel'] in ('root','conj','ccomp','xcomp','advcl'):
                yield i, 'predicate', f'Die Männer sind {form}.'
        if pos != 'NOUN' or not form[0].isupper():
            continue
        number = feats.get('Number')
        gender = 'Plur' if number == 'Plur' else feats.get('Gender')
        case = nominal_case(i, words)
        if case not in CASES or gender not in ARTICLES or number not in ('Sing','Plur'):
            continue
        article = ARTICLES[gender][CASES.index(case)]
        order = {'Gen':'Der Name {} fehlt.', 'Dat':'Er hilft {}.',
                 'Acc':'Er sieht {}.', 'Nom':'{} kommen.' if number == 'Plur' else '{} kommt.'}
        phrase = (article.title() if case == 'Nom' else article)+' '+form
        yield i, case+'-'+gender, order[case].format(phrase)


def name_slots(row):
    """Probe adjacent name candidates without assuming every capital is a name.

    Restrict candidates to annotated names, appositions and foreign names.
    The accusative carrier has no directional or dative PP alternative.
    A preceding determiner may be required in the source. Record that
    condition separately since the articleless probe may then fail.
    """
    words = align(row)
    run = []
    for i in [*words, None]:
        word = words.get(i)
        candidate = (word and word['pos'] in ('NOUN', 'PROPN', 'X', 'ADJ')
                     and word['form'][:1].isupper() and word['form'].replace('-', '').isalpha())
        if candidate and (not run or
                          row['text'][words[run[-1]]['span'][1]:word['span'][0]] == ' '):
            run.append(i)
            continue
        if 2 <= len(run) <= 5:
            group = [words[j] for j in run]
            if (any(t['pos'] in ('PROPN', 'X') for t in group)
                    or any(t['rel'] in ('appos', 'flat', 'flat:name') for t in group)):
                link = 'bound' if any(t['head'] in run and t['rel'] == 'det'
                                      for t in words.values()) else 'free'
                for start in ([0, 1] if len(run) >= 3 else [0]):
                    j = run[start]
                    first, last = words[j]['span'][0], group[-1]['span'][1]
                    tag = f'{link}-{len(run)}-' + ('tail' if start else 'full')
                    yield j, tag, 'Er kennt '+row['text'][first:last]+'.'
        run = [i] if candidate else []


def run(args):
    prepare = name_slots if args.names else slots
    dev, _ = split(args.archive)
    by_text = {}
    with args.annotations.open(encoding='utf8') as annotations, args.scores.open(encoding='utf8') as scores:
        for n, line in enumerate(scores):
            row, score = json.loads(next(annotations)), json.loads(line)
            if ((row['id'], row['text']) != dev[n] or score['id'] != row['id']
                    or score['roots'] != 'sentence'):
                raise ValueError('Mismatched development data')
            if score['status'] in ('ok','zero','lex'):
                for i, kind, text in prepare(row):
                    by_text.setdefault(text, []).append(dict(
                        id=row['id'], original=score['status'], index=i, kind=kind))
    print(len(by_text), 'distinct probes', flush=True)
    jobs = list(enumerate(by_text))
    with args.output.open('x', encoding='utf8') as out:
        for r in measure(args, jobs, roots=SENTENCE_ROOTS):
            for origin in by_text[jobs[r['id']][1]]:
                print(json.dumps(dict(origin, probe=r['status'])), file=out, flush=True)


if __name__ == '__main__':
    p = argparse.ArgumentParser(description=__doc__)
    for key in ('archive', 'annotations', 'scores', 'image', 'output'):
        p.add_argument(key, type=Path)
    p.add_argument('--names', action='store_true', help='Probe name and title spans')
    p.add_argument('--ace', required=True)
    p.add_argument('--workers', type=int, default=1)
    p.add_argument('--memory', type=int, default=900)
    p.add_argument('--timeout', type=int, default=14)
    run(p.parse_args())
