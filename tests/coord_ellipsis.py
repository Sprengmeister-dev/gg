"""Check licensed and crossed frames, including the actual silent predicate."""
import re

# Two-place verb, participle and two compatible arguments.
FRAMES = [
    ('trinkt', 'getrunken', 'Bier', 'Wein'),
    ('liest', 'gelesen', 'das Buch', 'die Zeitung'),
    ('sieht', 'gesehen', 'den Mann', 'die Frau'),
    ('kauft', 'gekauft', 'den Apfel', 'die Birne'),
    ('isst', 'gegessen', 'den Apfel', 'die Birne'),
    ('schreibt', 'geschrieben', 'den Brief', 'das Buch'),
    ('sucht', 'gesucht', 'den Mann', 'die Frau'),
    ('verkauft', 'verkauft', 'das Haus', 'den Wagen'),
    ('besucht', 'besucht', 'den Vater', 'die Mutter'),
    ('liebt', 'geliebt', 'den Hund', 'die Katze'),
    ('hört', 'gehört', 'den Mann', 'die Frau'),
    ('trägt', 'getragen', 'das Buch', 'den Hund'),
    ('hilft', 'geholfen', 'dem Mann', 'der Frau'),
    ('dankt', 'gedankt', 'dem Kind', 'der Frau'),
]


def patterns(verb, part, left, right):
    return {
        f'Peter {verb} {left} und Maria {right}.': 'gapping-finite',
        f'Peter hat {left} {part} und Maria {right}.': 'gapping-perfect',
        f'Peter hat {left} und Maria {right} {part}.': 'right-node-sharing',
        f'Peter hat {left} und Maria hat {right} {part}.': 'remnant-aux-pair',
    }


GRID, CROSSED = {}, {}
for verb, part, left, right in FRAMES:
    wrong = 'ihn' if left.startswith('dem ') else 'ihm'
    GRID.update(patterns(verb, part, left, right))
    CROSSED.update(patterns(verb, part, wrong, right))
    CROSSED.update(patterns(verb, part, left, wrong))

TARGET = 'Er hat roten und sie weissen getrunken.'
COLORS = [
    TARGET, TARGET.replace('ss', 'ß'), 'Er trinkt roten und sie weissen.',
    'Er hat roten getrunken und sie weissen.',
]
POSITIVE = [
    'Er hat roten und sie hat weissen getrunken.',
    'Er hat roten und sie haben weissen getrunken.',
    'Ich trinke Bier und du Wein.', 'Ich habe Bier und du Wein getrunken.',
    'Er trinkt Bier und wir Wein.', 'Er trinkt Bier und du Milch.',
    'Ich helfe ihm und er mir.', 'Er sieht sich und ich mich.',
    'Peter trank Bier und Maria Wein.', 'Peter hatte Bier und Maria Wein getrunken.',
    'Peter trinkt Bier oder Maria Wein.', 'Peter trinkt Bier, und Maria Wein.',
    'Der Mann sieht die Frau und das Kind den Hund.',
    'Peter lief einen Marathon und Maria eine Runde.',
    'Er hat roten Wein und sie weissen Wein getrunken.',
]
SHARED = [
    'Peter kauft und Maria liest das Buch.', 'Er sieht und sie hört ihn.',
    'Er hilft und sie dankt dem Mann.', 'Peter sieht und wir hören ihn.',
]
# These must have no tree at all.
NEGATIVE = [
    'Er hat roten und sie weissen getrunken', 'er hat roten und sie weissen getrunken.',
    'Er trinkt Bier und sie wein.', 'Er trinkt Bier und, Maria Wein.',
    'Er trinkt, Bier und Maria Wein.', 'Er hat Bier und sie Wein, getrunken.',
    'Er trinkt Bier und mir Wein.', 'Ich trinkt Bier und du Wein.',
    'Er haben Bier und sie Wein getrunken.', 'Er hat Bier und sie hast Wein getrunken.',
    'Er ist Bier und sie Wein getrunken.', 'Er hat Bier und sie Wein trinken.',
    'Peter schläft Bier und Maria Wein.', 'Peter lief einen Marathon und Maria den Mann.',
    'Er sieht den Mann und ich sich.', 'Peter gibt ihm und sie mir.',
    'Peter sagt ihm und Maria mir.',
]
# Some of these have unrelated parses, e.g. an intransitive first verb.
NO_NEW = [
    'Peter hilft und Maria sieht den Mann.', 'Er sieht und sie hilft ihm.',
    'Peter schläft und Maria liest das Buch.', 'Er hat Bier und sie ist Wein getrunken.',
    'Peter trinkt Bier und Wein.', 'Er trinkt roten und sie trinkt weissen.',
    'Er hat roten getrunken und sie hat weissen getrunken.',
    'Peter lief schneller.', 'Peter ist müde und hungrig.', 'Der Hund schläft.',
]
SENTENCES = list(GRID) + list(CROSSED) + COLORS + POSITIVE + SHARED + NEGATIVE + NO_NEW


def events(row):
    # Check both index and handle links within a single MRS.
    mrs = row.partition(' ; ')[0]
    flat = re.sub(r' ([exi]\d+) \[ [exi] [^\]]*\]', r' \1', mrs)
    eps, coord = {}, {}
    for pred, span, fields in re.findall(r'\[ "([^"]+)"<([^>]+)> ([^\]]+)\]', flat):
        args = dict(re.findall(r'([\w-]+): (\w+)', fields.upper()))
        if '_v_' in pred:
            eps[args['ARG0']] = (pred, span, args)
        if '_coord_' in pred and args.get('L-INDEX', '').startswith('E'):
            coord = args
    left, right = [eps[coord[k+'-INDEX']] for k in ('L', 'R')]
    for side, (_, _, ep) in zip(('L', 'R'), (left, right)):
        if ep['LBL'] != coord[side+'-HNDL']:
            raise ValueError('wrong handle')
    return left, right


def check(rows):
    for text, readings in zip(SENTENCES, rows):
        new = [r for r in readings if ' coord-ellipsis ' in r or ' coord-shared-object ' in r]
        if text in NEGATIVE:
            if readings:
                yield f'{text} Expected no reading, got {len(readings)}.'
            continue
        if text in NO_NEW or text in CROSSED:
            if new:
                yield f'{text} Unexpected parallel construction.'
            continue
        if not new or ((text in GRID or text in SHARED) and len(new) != 1):
            yield f'{text} Wrong number of parallel readings ({len(new)}).'
        if text in COLORS:
            if len(readings) != 2 or len(new) != 2 or not all(
                sum(' '+form+' ' in r for r in new) == 1 for form in ('sie-pis-fem', 'sie-pis-pl')
            ):
                yield f'{text} Expected precisely singular and plural sie.'
        for row in new:
            try:
                (v, span, a), (w, other, b) = events(row)
                if a['ARG0'] == b['ARG0'] or a['ARG1'] == b['ARG1'] or a['LBL'] == b['LBL']:
                    yield f'{text} Conflated clauses.'
                if (a['ARG2'] == b['ARG2']) != (text in SHARED):
                    yield f'{text} Incorrect object sharing.'
                if text in SHARED:
                    if other == '-1:-1' or ' coord-shared-object ' not in row:
                        yield f'{text} Missing overt predicate.'
                elif v != w or span == '-1:-1' or other != '-1:-1':
                    yield f'{text} Incorrect reconstruction.'
                if text in GRID and f' {GRID[text]} ' not in row:
                    yield f'{text} Wrong construction.'
                if text in COLORS:
                    if v != '_trinken_v_n-a-haben_rel' or row.count('abstr_nom_rel') != 2:
                        yield f'{text} Missing drink or nominal ellipsis.'
                    for color, obj in (('rot', a['ARG2']), ('weiß', b['ARG2'])):
                        if not re.search(f'"_{color}_a_rel"<[^>]+> LBL: h[0-9]+ ARG1: {obj.lower()} ', row):
                            yield f'{text} Wrong color attachment.'
                    if 'getrunken' in text and row.partition(' ; ')[0].count('PERF: +') != 2:
                        yield f'{text} Both events must be perfect.'
            except (KeyError, ValueError) as err:
                yield f'{text} Invalid coordination MRS ({err}).'
