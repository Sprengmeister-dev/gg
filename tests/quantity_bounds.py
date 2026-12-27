"""Thresholds scope over cardinalities, not over a putative clock time."""
import re

CARD = {
    f'{prefix}{bound} als {number} {suffix}': (bound.lower(), value)
    for bound in ('mehr', 'weniger')
    for number, value in [('zehn', '10'), ('100', '100')]
    for prefix, suffix in [('Er hat ', 'Kinder.'), ('Er hilft ', 'Kindern.')]
}
for bound in ('Mehr', 'Weniger'):
    CARD[f'{bound} als zehn Kinder schlafen.'] = (bound.lower(), '10')
    CARD[f'{bound} als 100 Kinder schlafen.'] = (bound.lower(), '100')
    CARD[f'{bound} als zehn große Kinder schlafen.'] = (bound.lower(), '10')

EXPECTED = {
    'Mehr als eine Frau schläft.': 'more-than-one',
    'Er hat mehr als ein Kind.': 'more-than-one',
    'Er hilft mehr als einem Kind.': 'more-than-one',
    'Er braucht weniger als einen Tag.': 'less-than-one',
    'Mehr als ein Jahr ist vergangen.': 'more-than-one',
    'Er trinkt weniger Wasser.': 'less-mass-det',
    'Er trinkt mehr Bier.': 'more-mass-det',
    'Er hat weniger Zeit.': 'less-mass-det',
    'Er hat mehr Zeit.': 'more-mass-det',
    'Er hilft weniger Kindern.': 'less-count-det',
    'Er kauft mehr Bücher.': 'mehr_qua-d',
    'Er ist weniger müde.': 'less-degree',
    'Er ist weniger schnell.': 'less-degree',
    'Er sieht die weniger müde Frau.': 'less-degree',
    'Er arbeitet weniger.': 'less-event',
    'Er hat weniger.': 'less-quantity-object',
    'Er schläft weniger als zehn Stunden.': 'less-than-cardinal',
    'Um zehn Uhr kommt er.': 'clock_time',
    'Er zahlt weniger als eine Milliarde Euro.': 'less-than-amount',
    'Er hat mehr als eine Million Euro.': 'more-than-amount',
    'Er hat mehr als zehn Euro.': 'more-than-amount',
}
INVALID = [
    'Er hat weniger Kind.', 'Er hat mehr Kind.', 'Er sieht weniger Hund.',
    'Er hilft weniger Kinder.', 'Er hilft weniger als einem Kinder.',
    'Weniger als zehn Kinder schläft.', 'Mehr als zehn Kinder schläft.',
    'Mehr als zehn Kind schläft.', 'Er hat weniger als Kinder.',
    'Er hat mehr als Kinder.', 'Er hat mehr als weniger als drei Kinder.',
    'Er hat weniger als weniger als drei Kinder.', 'Er hat mehr als mehr als drei Kinder.',
    'Er ist weniger schöner.', 'Mehr als eine Frau schlafen.',
    'Er hat mehr als eine Kinder.', 'Mehr als drei Kinder schlafen',
]
# With a nominative standard this compares helpers. It cannot answer
# the question how many children receive help (dative Kindern).
STANDARDS = ['Er hilft weniger als zehn Kinder.', 'Er hilft weniger als drei Männer.']
SENTENCES = [*CARD, *EXPECTED, *INVALID, *STANDARDS]


def correct_scope(row, bound, value):
    comparison = re.search(fr'"_{bound}\+als_a_rel"<[^>]*> LBL: h\d+ ARG1: (h\d+) ', row)
    cardinal = re.search(fr'card_rel<[^>]*> LBL: (h\d+) CARG: "{value}" ARG1: (x\d+) ', row)
    return (comparison and cardinal and f'{comparison[1]} qeq {cardinal[1]} ' in row
            and re.search(fr'"_kind_n_rel"<[^>]*> LBL: h\d+ ARG0: {cardinal[2]} ', row)
            and 'clock_time' not in row and 'generic_year' not in row)


def check(rows):
    for text, readings in zip(SENTENCES, rows):
        if text in INVALID:
            if readings:
                yield f'{text} Unexpected quantity analysis.'
        elif text in STANDARDS:
            if not readings or any(' less-subject ' not in row or
                                   '_helfen_v_n-haben_rel' not in row or
                                   'less-than-cardinal' in row for row in readings):
                yield f'{text} Only a comparison of helpers is licensed.'
        elif text in CARD:
            if len(readings) != 1 or not correct_scope(readings[0], *CARD[text]):
                yield f'{text} Expected one bound on the cardinality of children.'
        elif not any(EXPECTED[text] in r for r in readings):
            yield f'{text} Missing {EXPECTED[text]}.'
        elif EXPECTED[text] in ('less-degree', 'less-than-amount', 'more-than-amount') and len(readings) != 1:
            yield f'{text} Spurious degree or threshold reading.'
