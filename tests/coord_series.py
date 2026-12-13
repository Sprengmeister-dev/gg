"""Repeated ellipsis, contrasting lexical functions and joint right edges."""
import re

from coord_ellipsis import FRAMES


def series(verb, participle, a, b, c):
    return {
        f'Peter {verb} {a}, Maria {b} und Karl {c}.': 'series-v2',
        f'Peter {verb} {a} und Maria {b} und Karl {c}.': 'series-v2',
        f'Peter hat {a} {participle}, Maria {b} und Karl {c}.': 'series-v2',
        f'Peter hat {a}, Maria {b} und Karl {c} {participle}.': 'series-v2',
        f'Ich glaube, dass Peter {a} {verb}, Maria {b} und Karl {c}.': 'series-final',
        f'Ich glaube, dass Peter {a}, Maria {b} und Karl {c} {verb}.': 'series-share',
    }


GRID, CROSSED = {}, {}
for verb, part, left, right in FRAMES:
    dat = left.startswith('dem ')
    other, wrong = ('dem Vater', 'ihn') if dat else ('den Hund', 'ihm')
    GRID.update(series(verb, part, left, right, other))
    CROSSED.update(series(verb, part, left, wrong, other))
    CROSSED.update(series(verb, part, left, right, wrong))

EXTRA = {
    'Peter trinkt Bier, Maria Wein.': ('remnant-comma', 2),
    'Peter trinkt Bier, Maria Wein, Hans Wasser und Karl Tee.': ('series-v2', 4),
    'Peter trinkt Bier, Maria Wein, Hans Wasser, Karl Tee und Anna Milch.': ('series-v2', 5),
    'Ich trinke Bier, du Wein, er Wasser.': ('series-v2', 3),
    'Ich sehe mich, du dich und er sich.': ('series-v2', 3),
    'Peter trinkt Bier oder Maria Wein oder Hans Wasser.': ('series-v2', 3),
    'Den Kater füttert Karl, den Hund Heinz und die Katze Maria.': ('series-inverse', 3),
    'Peter gibt Hans das Buch, Karl dem Kind die Zeitung und Heinz der Frau den Brief.': ('series-transfer', 3),
    'Peter hat Bier, Maria hat Wein und ich habe Tee getrunken.': ('series-perfect', 3),
    'Peter hat Bier und Maria hat Wein und ich habe Tee getrunken.': ('series-perfect', 3),
    'Ich glaube, dass Peter Bier getrunken hat und Maria Wein.': ('cluster-gap', 2),
    'Ich glaube, dass Peter Bier getrunken hat, Maria Wein und Karl Tee.': ('cluster-gap', 3),
    'Ich glaube, dass Peter Bier, Maria Wein und Karl Tee getrunken hat.': ('cluster-share', 3),
    'Er hat das Buch gekauft und sie die Zeitung gelesen.': ('coord-parts', 2),
    'Er hat den Mann gesehen und ich ihm geholfen.': ('coord-parts', 2),
    'Peter kauft, Maria liest und Hans verkauft das Buch.': ('series-object', 3),
    'Peter kauft und Maria liest und Hans verkauft das Buch.': ('series-object', 3),
    'Peter hilft, Maria dankt und Hans hilft dem Mann.': ('series-object', 3),
}
EDGE = {
    'Karl tritt für die große und Heinz tritt für die kleine Lösung ein.': 'coord-particle-edge',
    'Karl tritt für die grosse und Heinz tritt für die kleine Lösung ein.': 'coord-particle-edge',
    'Ich trete für die rote und du trittst für die grüne Partei ein.': 'coord-particle-edge',
    'Ich glaube, daß Karl für die große und sie glaubt, daß er für die kleine Lösung eintritt.': 'coord-verbal-edge',
    'Ich glaube, dass Karl für die große und du glaubst, dass Heinz für die kleine Lösung eintritt.': 'coord-verbal-edge',
}
SUBJECT = {
    'Er kommt und hat Zeit.': 'coord-atb-internal',
    'Er sieht den Hund und kommt.': 'coord-atb-external',
    'Wir kommen und haben Zeit.': 'coord-atb-internal',
    'Wenn er kommt und Zeit hat, gehe ich.': 'coord-final-internal',
    'Wenn er Geld hat und kommt, gehe ich.': 'coord-final-external',
}
NO_RULE = {
    # 'Wein und Hans' can be an object NP. An incomplete third clause cannot.
    'Peter trinkt Bier, Maria Wein und Hans.': 'series-v2',
    'Peter kauft, Maria hilft und Hans verkauft das Buch.': 'series-object',
    'Peter hat Bier, Maria hast Wein und ich habe Tee getrunken.': 'series-perfect',
    'Peter tritt für das große und Maria tritt für die kleine Lösung ein.': 'coord-particle-edge',
    'Peter tritt für die große und Maria tritt in die kleine Lösung ein.': 'coord-particle-edge',
    'Karl tritt für die große und Heinz tritt für die kleine Lösung aus.': 'coord-particle-edge',
    'Ich glaube dass Karl für die große und sie glaubt, dass er für die kleine Lösung eintritt.': 'coord-verbal-edge',
    'Ich glaube, dass Karl für die große und sie glaubt, dass ich für die kleine Lösung eintritt.': 'coord-verbal-edge',
    'Peter gibt Hans das Buch, Karl den Mann die Zeitung und Heinz der Frau den Brief.': 'series-transfer',
    'Peter trinkt Bier und Wein und Wasser.': 'coord-ellipsis',
    'Er hat das Buch gekauft und sie dem Mann gelesen.': 'coord-parts',
    'Er hat das Buch gekauft und sie die Zeitung lesen.': 'coord-parts',
}
NEGATIVE = [
    'Peter trinkt Bier Maria Wein und Hans Wasser.', 'Peter trinkt Bier, Maria Wein und Hans Wasser',
    'peter trinkt Bier, Maria Wein und Hans Wasser.', 'Peter trinkt Bier, Maria Wein und ich.',
    'Peter trinkt Bier, Maria Wein und.', 'Peter trinkt Bier, Maria Wein und dem Mann.',
    'Ich sehe mich, du dich und ich sich.', 'Peter lief einen Marathon und Maria eine Runde und Karl den Mann.',
    'Ich glaube, dass Peter Bier, ich Wein und Hans Tee trinkt.',
    'Ich glaube, dass Peter Bier, Maria Wein und ich Tee trinkt.',
    'Ich glaube, dass Peter Bier getrunken ist und Maria Wein.',
    'Er kommt und haben Zeit.', 'Ich komme und sehe sich.',
]
CONTROL = ['Peter schläft und lacht.', 'Er lacht und hat Geld.', 'Peter kommt und geht.',
           'Er hilft mir und geht.', 'Peter trinkt Bier und Maria Wein.', 'Peter trinkt Bier oder Wein.']
SENTENCES = [*GRID, *CROSSED, *EXTRA, *EDGE, *SUBJECT, *NO_RULE, *NEGATIVE, *CONTROL]


def predicates(row):
    flat = re.sub(r' ([exi]\d+) \[ [exi] [^\]]*\]', r' \1', row.partition(' ; ')[0])
    for name, span, fields in re.findall(r'\[ "?([^"<> ]+)"?<([^>]+)> ([^\]]+)\]', flat):
        yield dict(name=name, span=span, **{k.upper(): v for k, v in re.findall(r'([\w-]+): (\w+)', fields)})


def chain(eps):
    # Walk both indices and labels. EP order reflects construction order.
    nodes = {p['ARG0']: p for p in eps if '_v_' in p['name'] or 'L-INDEX' in p}
    joins = [p for p in nodes.values() if 'L-INDEX' in p and p['L-INDEX'].startswith('e')]
    first, = [p for p in joins if not any(q['R-INDEX'] == p['ARG0'] for q in joins)]
    members = []
    while 'L-INDEX' in first:
        joins.remove(first)
        a, b = [nodes[first[k+'-INDEX']] for k in ('L', 'R')]
        if a['LBL'] != first['L-HNDL'] or b['LBL'] != first['R-HNDL']:
            raise ValueError('unlinked handle')
        members.append(a)
        first = b
    if joins:
        raise ValueError('disconnected coordination')
    return members + [first]


def validate(text, rule, n, row):
    eps = list(predicates(row))
    vs = chain(eps)
    if len(vs) != n or len({v['ARG0'] for v in vs}) != n or len({v['LBL'] for v in vs}) != n:
        yield 'event count or identity'
    if rule in SUBJECT.values():
        if vs[0]['ARG1'] != vs[1]['ARG1']:
            yield 'missing shared subject'
        return
    if rule in EDGE.values():
        if rule == 'coord-verbal-edge':
            vs = [next(v for v in eps if '_v_' in v['name'] and v['LBL'] == m['ARG2']) for m in vs]
        if not all(v['name'] == '_ein+treten_v_n-für-sein_rel' for v in vs):
            yield 'missing selected PP'
        if (vs[0]['span'] == '-1:-1') != (rule == 'coord-verbal-edge'):
            yield 'wrong verb anchor'
        noun = '_partei_n_rel' if 'Partei' in text else '_lösung_n_rel'
        for i, v in enumerate(vs):
            part, = [p for p in eps if p['name'] == '_ein_x_sel_rel' and p['ARG1'] == v['ARG0']]
            obj, = [p for p in eps if p['name'] == noun and p['ARG0'] == v['ARG2']]
            if (obj['span'] == '-1:-1') != (i == 0) or part['LBL'] != v['LBL']:
                yield 'incorrect shared edge'
            if not any(p.get('ARG1') == v['ARG2'] and p['LBL'] == obj['LBL'] and '_a_' in p['name'] for p in eps):
                yield 'adjective not attached to its own object'
    elif rule not in ('coord-parts', 'series-object'):
        if len({v['name'] for v in vs}) != 1 or [v['span'] != '-1:-1' for v in vs] != [True]+[False]*(n-1):
            yield 'incorrect verb recovery'
    elif any(v['span'] == '-1:-1' for v in vs):
        yield 'lost overt verb'
    if len({v['ARG1'] for v in vs}) != n or len({v['ARG2'] for v in vs}) != (1 if rule == 'series-object' else n):
        yield 'incorrect participant sharing'
    if rule == 'series-transfer' and len({v['ARG3'] for v in vs}) != n:
        yield 'recipient sharing'
    if 'getrunken' in text and row.count('PERF: +') != n:
        yield 'perfect missing'
    if text in GRID:
        for name, v in zip(('Peter', 'Maria', 'Karl'), vs):
            if not re.search(fr'CARG: "{name}" ARG0: {v["ARG1"]}\b', row):
                yield 'wrong subject order'


def check(rows):
    for text, readings in zip(SENTENCES, rows):
        if text in NEGATIVE or text in CONTROL:
            if len(readings) != int(text in CONTROL):
                yield f'{text} Unexpected reading count {len(readings)}.'
            continue
        if text in NO_RULE or text in CROSSED:
            rule = NO_RULE.get(text, CROSSED.get(text))
            if any(f' {rule} ' in row for row in readings):
                yield f'{text} Unexpected {rule}.'
            continue
        rule, n = EXTRA.get(text, (GRID.get(text) or EDGE.get(text) or SUBJECT.get(text), 3 if text in GRID else 2))
        hits = [row for row in readings if f' {rule} ' in row]
        if not hits or ((text in EDGE or text in SUBJECT) and len(hits) != 1):
            yield f'{text} Found {len(hits)} readings with {rule}.'
        for row in hits:
            try:
                for error in validate(text, rule, n, row):
                    yield f'{text} {error}.'
            except (KeyError, ValueError, StopIteration, RuntimeError) as error:
                yield f'{text} Broken MRS ({error}).'
