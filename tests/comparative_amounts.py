"""Comparative degree within the nominal, as distinct from temporal adverbs."""
from coord_root import SENTENCE_ROOTS
from coord_series import predicates

MODIFIERS = ('immer deutlich erheblich wesentlich spürbar viel weit etwas merklich '
             'beträchtlich weitaus bedeutend geringfügig').split()
AMOUNTS = {
    f'{degree.capitalize()} {direction} {tail}': (degree, direction, word)
    for degree in MODIFIERS for direction in ('mehr', 'weniger')
    for tail, word in [('Kinder schlafen.', 'kind'), ('Geld fehlt.', 'geld')]
}
AMOUNTS.update({
    'Er hilft immer mehr Menschen.': ('immer', 'mehr', 'mensch'),
    'Er sieht immer mehr Menschen.': ('immer', 'mehr', 'mensch'),
    'Mit immer mehr Menschen spricht er.': ('immer', 'mehr', 'mensch'),
    'Immer mehr junge Menschen kommen.': ('immer', 'mehr', 'mensch'),
    'Immer mehr Menschen leben in der Stadt.': ('immer', 'mehr', 'mensch'),
    'Immer mehr Menschen wollen in der Stadt leben.': ('immer', 'mehr', 'mensch'),
    'Immer mehr Menschen in Deutschland wollen gehen.': ('immer', 'mehr', 'mensch'),
})
FRACTIONS = [
    'Mehr als die Hälfte der Kinder schläft.', 'Weniger als die Hälfte der Kinder schläft.',
    'Mehr als die Hälfte der Menschen ist müde.', 'Er hilft mehr als der Hälfte der Kinder.',
    'Er kennt weniger als die Hälfte der Kinder.',
]
BAD = [
    'Immer mehr Kinder schläft.', 'Er hilft immer mehr Kinder.',
    'Deutlich mehr Kind schläft.', 'Immer weniger Hund schläft.',
    'Die Eltern mehr Kinder kommen.', 'Er fordert mehr schwung.',
    'Sehr mehr Kinder schlafen.', 'Deutlich die Kinder schlafen.',
    'Immer mehr mehr Kinder schlafen.', 'Deutlich weniger weniger Kinder schlafen.',
]
OTHER = ['Die Eltern vieler Kinder kommen.', 'Die Eltern weniger Kinder kommen.',
         'Die Eltern von mehr Kindern kommen.', 'Die Eltern mehr kleiner Kinder kommen.',
         'Er lebt seit zwei Tagen hier.', 'Er fordert mehr Schwung.', 'Er schläft immer.', 'Noch mehr Kinder schlafen.', 'Viele Kinder schlafen.',
         'Fast die Hälfte der Kinder schläft.', 'Mehr als ein Drittel der Kinder schläft.',
         'Weniger als zehn Kinder schlafen.', 'Sie arbeitet deutlich mehr als er.']
SENTENCES = [*AMOUNTS, *FRACTIONS, *BAD, *OTHER]


def nominal(row, degree, direction, word):
    eps = {p['name']: p for p in predicates(row)}
    noun = eps.get(f'_{word}_n_rel', {})
    mod = eps.get(f'_{degree}_a_grad_rel', {})
    quant = eps.get(f'_{direction}_q_qua_rel', {})
    return (noun and noun['ARG0'] == mod.get('ARG1') == quant.get('ARG0')
            and noun['LBL'] == mod.get('LBL'))


def fraction(row, direction):
    eps = {p['name']: p for p in predicates(row)}
    part = eps.get('_hälfte_n_rel', {})
    mod = eps.get(f'_{direction}+als_a_rel', {})
    return (part and part['ARG0'] == mod.get('ARG1') and part['LBL'] == mod.get('LBL')
            and ' imperative ' not in row)


def run(parse, ace, image):
    for text, rows in zip(SENTENCES, parse(ace, image, SENTENCES, roots=SENTENCE_ROOTS, trees=True)):
        if text in AMOUNTS:
            if not any(nominal(row, *AMOUNTS[text]) for row in rows):
                yield f'{text} Missing nominal degree.'
        elif text in FRACTIONS:
            if not any(fraction(r, 'mehr' if 'mehr' in text.lower() else 'weniger') for r in rows):
                yield f'{text} Missing threshold on the fraction.'
        elif text in BAD and rows:
            yield f'{text} Unexpected parse.'
        elif text in OTHER and (not rows or any(
                name in r for r in rows
                for name in ('-higher-amount ', '-lower-amount ', '-definite-fraction '))):
            yield f'{text} Expected independent analysis.'
