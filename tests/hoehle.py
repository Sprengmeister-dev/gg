"""Höhle (1983), selected contrasts. Check syntactic licensing and role identity."""
import re
from coord_ellipsis import FRAMES, events


def patterns(verb, left, right):
    return {
        f'Ich glaube, dass Peter {left} {verb} und Maria {right}.': 'gapping-final',
        f'Ich glaube, dass Peter {left} und Maria {right} {verb}.': 'sharing-final',
    }


GRID, CROSSED = {}, {}
for verb, _, left, right in FRAMES:
    wrong = 'ihn' if left.startswith('dem ') else 'ihm'
    GRID.update(patterns(verb, left, right))
    CROSSED.update(patterns(verb, wrong, right))
    CROSSED.update(patterns(verb, left, wrong))

TARGET = 'Ich glaube, daß Karl den Kater füttert und Heinz den Hund.'
FEED = {
    TARGET: 'gapping-final',
    TARGET.replace('daß', 'dass'): 'gapping-final',
    'Ich glaube, dass Karl den Kater und Heinz den Hund füttert.': 'sharing-final',
    'Den Kater füttert Karl und den Hund Heinz.': 'coord-fronted-gap',
    'Karl füttert den Kater, aber Heinz den Hund.': 'gapping-finite',
}
POSITIVE = {
    **GRID, **FEED,
    'Er trank den roten und ich den weissen.': 'gapping-finite',
    'Er trank den roten und ich den weißen.': 'gapping-finite',
    'Er sieht ihn oder ich.': 'split-subject',
    'Seine Tante füttert den Hund oder sein Onkel.': 'split-subject',
    'Seine Tante hat den Hund gefüttert oder den Kater.': 'split-object',
    'Den Hund gefüttert hat seine Tante oder den Ochsen getränkt.': 'coord-split-vp',
    'Er gibt dem Mann den Hund und sie der Frau die Katze.': 'gapping-transfer',
    'Ich glaube, dass ihn Heinz seiner Tante und Karl seinem Onkel zeigt.': 'coord-shared-theme',
    'Ich glaube, dass Heinz die Briefmarken seiner Tante zeigt und die Puppen seinem Onkel.': 'gapping-three-final',
    'Weder Karl liebt den Hund noch Heinz.': 'coord-correlative',
    'Sowohl Karl liebt den Hund als auch Heinz.': 'coord-correlative',
}
SGF = {
    'Hoffentlich sieht uns keiner und zeigt uns an.': 'sgf-coord',
    'Das Buch liest er und schläft.': 'sgf-coord',
    'Heute schläft er nicht, sondern lacht.': 'sgf-coord',
    'Heute lacht er oder weint.': 'sgf-coord',
    'Heute sehe ich ihn und liebe mich.': 'sgf-coord',
    'Wenn du in ein Kaufhaus gehst und hast kein Geld, kannst du dir nichts kaufen.': 'sgf-mixed',
    'Als er kam und sah den Hund, ging ich.': 'sgf-mixed',
}
NEGATIVE = [
    TARGET.replace('den Hund', 'dem Hund'), TARGET.replace('und Heinz', 'und dass Heinz'),
    TARGET.replace('Ich', 'ich'), TARGET[:-1], TARGET.replace(',', ''),
    'Ich glaube, dass er ihn sieht und ich sich.',
    'Ich glaube, dass er den Kater und ich den Hund füttert.',
    'Er trinkt Bier aber Maria Wein.', 'Er sieht ihn oder mir.',
    'Weder Karl liebt den Hund als auch Heinz.', 'Sowohl Karl liebt den Hund als auch Heinz den Kater.',
    'Den Hund gefüttert ist er und die Katze gestreichelt.',
    'Den Hund gefüttert hat er und der Katze gestreichelt.',
    'Er gibt dem Mann den Hund und sie den Vater die Katze.',
    'Er sieht dem Mann den Hund und sie der Frau die Katze.',
    'Ich glaube, dass er das Buch dem Mann zeigt und die Zeitung den Mann.',
    'Was liest er und schläft?', 'Heute schläft er, sondern lacht.',
    'Heute schläft er nicht sondern lacht.', 'Heute kommt er, aber weint.',
    'Heute sehe ich ihn und liebt ihn.', 'Heute sehe ich ihn und liebe sich.',
    'Wenn du in ein Kaufhaus gehst und hat kein Geld, kannst du dir nichts kaufen.',
    'Wenn er kommt oder hat Zeit, liest er.', 'Ich glaube, dass er kommt und hat Geld.',
]
CONTROL = {
    'Peter trinkt Bier oder Wein.': 'coord-ellipsis',
    'Wenn er lacht und weint, geht sie.': 'sgf-mixed',
    'Weil er kommt und hat Geld, gehe ich.': 'sgf-mixed',
    'Heute kommt er, weint aber.': 'remnant-aber',
}
SENTENCES = [*POSITIVE, *SGF, *NEGATIVE, *CONTROL, *CROSSED]


def roles(text, rule, row):
    (v, span, a), (w, other, b) = events(row)
    if a['ARG0'] == b['ARG0'] or a['LBL'] == b['LBL']:
        yield 'conflated events'
    if rule == 'coord-split-vp':
        if other == '-1:-1' or not v.startswith('_füttern_v_') or not w.startswith('_tränken_v_'):
            yield 'expected two overt predicates'
    elif v != w or span == '-1:-1' or other != '-1:-1':
        yield 'wrong predicate copy'
    shared = {
        'split-object': 'ARG1', 'coord-split-vp': 'ARG1', 'gapping-three-final': 'ARG1',
        'split-subject': 'ARG2', 'coord-correlative': 'ARG2', 'coord-shared-theme': 'ARG2',
    }.get(rule)
    for key in ('ARG1', 'ARG2'):
        if (a[key] == b[key]) != (key == shared):
            yield f'incorrect sharing of {key}'
    if rule in ('gapping-transfer', 'coord-shared-theme', 'gapping-three-final') and a['ARG3'] == b['ARG3']:
        yield 'conflated recipients'
    if text in FEED:
        if not v.startswith('_füttern_v_'):
            yield 'wrong verb'
        for ep, name, obj in [(a, 'Karl', 'kater'), (b, 'Heinz', 'hund')]:
            if not re.search(fr'CARG: "{name}" ARG0: {ep["ARG1"].lower()}\b', row):
                yield f'wrong subject for {name}'
            if not re.search(fr'"_{obj}_n_rel"<[^>]+> LBL: h\d+ ARG0: {ep["ARG2"].lower()}\b', row):
                yield f'wrong object for {name}'


def check(rows):
    for text, readings in zip(SENTENCES, rows):
        if text in NEGATIVE:
            if readings:
                yield f'{text} Unexpected reading ({len(readings)}).'
            continue
        if text in CONTROL or text in CROSSED:
            forbidden = CONTROL.get(text, 'coord-final-gap')
            if any(f' {forbidden} ' in r for r in readings) or (text in CONTROL and not readings):
                yield f'{text} Failed control for {forbidden}.'
            if text.startswith('Peter trinkt') and len(readings) != 1:
                yield f'{text} Extra NP readings.'
            continue
        rule = POSITIVE.get(text) or SGF[text]
        matches = [r for r in readings if f' {rule} ' in r]
        if not matches:
            yield f'{text} Missing {rule}.'
        if text in SGF:
            continue
        if text in FEED and len(readings) != (2 if text.startswith('Ich glaube') else 1):
            yield f'{text} Unexpected number of readings ({len(readings)}).'
        for row in matches:
            try:
                for error in roles(text, rule, row):
                    yield f'{text} {error}.'
            except (KeyError, ValueError) as error:
                yield f'{text} Invalid coordination ({error}).'
