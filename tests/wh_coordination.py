"""Interrogative remnants, coordinated modifiers and overt boundaries."""
from itertools import permutations
import re

from coord_series import predicates

MODIFIERS = ('wann', 'wo', 'warum', 'wie')
FOLLOW = {
    first[0].upper() + first[1:] + comma + ' und ' + last + '?': last
    for first, last in [
        ('wann schläft er', 'wo'), ('wo schläft er', 'wann'),
        ('wer hat ihn gesehen', 'wann'), ('was hat er gekauft', 'warum'),
        ('wann kommt er', 'mit wem'), ('wo wohnt sie', 'seit wann'),
        ('wo wohnt sie', 'bis wann'), ('wo wohnt sie', 'ab wann'),
        ('wann kommt er', 'mit welcher Frau'), ('warum schläft er', 'wie'),
        ('wann schläft er', 'wie lange'), ('wann kommt er', 'wie schnell'),
        ('wann schliefen die Kinder', 'wo'), ('warum schläft er', 'wie oft'),
        ('wann, wo und warum schläft er', 'wie lange'),
    ] for comma in ('', ',')
}
SERIES = {
    (', '.join(words[:-1]) + ' und ' + words[-1]).capitalize() + ' schläft er?': words
    for size in (3, 4) for words in permutations(MODIFIERS, size)
}
SERIES.update({
    'Wann, wo und mit wem spielt er?': ('wann', 'wo', 'mit wem'),
    'Mit wem, wo und wann spielt er?': ('mit wem', 'wo', 'wann'),
    'Wo, wann und mit wem kommt er?': ('wo', 'wann', 'mit wem'),
    'Wann und mit wem kommt er?': ('wann', 'mit wem'),
    'Mit wem und wann kommt er?': ('mit wem', 'wann'),
    'Wann, wo und warum hast du ihn gesehen?': ('wann', 'wo', 'warum'),
})
BAD = [
    'Er schläft und wo?', 'Er schläft, und wo?', 'Schläft er und wann?',
    'Wann kommt er und mit ihm?', 'Wann kommt er und mit wen?',
    'Wann kommt er und mit der Frau?', 'Wann schläft er und mit?',
    'Wann schläft er und gestern?', 'Wann schläft er und müde?',
    'Wann schläft er und schnell?', 'Wann schläft er und der Mann?',
    'Wann schläft er und wo.', 'Wann schläft er und wo!', 'Wann schläft er, und wo',
    'Wann kommt er und, wo?', 'Wann schläft er, und, wo?',
    'Wo wohnt sie und seit, wann?', 'Wo wohnt sie und seit gestern?',
    'Wo wohnt sie und mit wann?', 'Wann schläft er und seit wo?',
    'Wann schläft er und mit warum?', 'Wann schläft er und mit wem.',
    'Wann, und wo schläft er?', 'Wann, wo, und warum schläft er?',
    'Wann wo und warum schläft er?', 'Wann, gestern und warum schläft er?',
    'Heute, wann und wo schläft er?', 'Wann, heute und gestern schläft er?',
    'Wann, wo und warum schläft er.', 'Wann, wo und warum schläft er',
    'Wann, wo und warum schläft er!', 'Wann und mit ihm kommt er?',
    'Er sah Frauen Männer und Kinder.',
]
CONTROL = {
    'Wann und wo schläft er?': 1, 'Wann schläft er?': 1, 'Und wo?': 2,
    'Wann schläft er, und wo schläft er?': 2, 'Wann schläft er und wo schläft sie?': 2,
    'Er sah Frauen, Männer und Kinder.': 2, 'Er fragt, wann und wo er schläft.': 1,
    'Seit wann wohnt sie hier?': 1, 'Ab wann schläft er?': 1, 'Bis wann bleibt er?': 1,
}
SENTENCES = [*FOLLOW, *SERIES, *BAD, *CONTROL]


def check(rows):
    for text, readings in zip(SENTENCES, rows):
        if text in BAD:
            if readings:
                yield f'{text} Unexpected parse.'
            continue
        if text in CONTROL:
            if len(readings) != CONTROL[text] or any(' wh-followup ' in r for r in readings):
                yield f'{text} Control changed ({len(readings)}).'
            continue
        if not readings:
            yield f'{text} Missing analysis.'
            continue
        if ('schläft er' in text or 'kommt er' in text) and len(readings) != 1:
            yield f'{text} Unexpected ambiguity ({len(readings)}).'
        for row in readings:
            eps = list(predicates(row))
            wh = [p['ARG0'] for p in eps if p['name'] == 'wh_q_rel']
            root = re.search(r'INDEX: (e\d+) \[ e [^\]]*SF: ques', row)
            count = len(SERIES[text]) if text in SERIES else (4 if text.startswith('Wann, wo') else 2)
            if not root or len(wh) != count or len(set(wh)) != count:
                yield f'{text} Check question force and distinct open values.'
                continue
            event = root[1]
            if text in FOLLOW:
                join = next((p for p in eps if p['ARG0'] == event and p['name'] == '_und_coord_rel'), None)
                if not join or ' wh-followup ' not in row:
                    yield f'{text} Missing elliptical link.'
                    continue
                event = join['L-INDEX']
                if not any(p.get('ARG1') == event and p['ARG0'] == join['R-INDEX']
                           and p['LBL'] == join['R-HNDL'] for p in eps):
                    yield f'{text} Remnant not linked to antecedent.'
            else:
                if len([p for p in eps if p['name'] == 'implicit_coord_rel']) != count - 2:
                    yield f'{text} Wrong number of list boundaries.'
                if any(not any(p.get('ARG2') == x and p.get('ARG1') == event for p in eps) for x in wh):
                    yield f'{text} Expected a common event for all modifiers.'
            if not any(p['ARG0'] == event and '_v_' in p['name'] for p in eps):
                yield f'{text} Missing overt antecedent.'
