"""Genitive denominators are independent of the outside case of the rate."""
from coord_root import SENTENCE_ROOTS
from questions import linked

SHARES = {
    'Die zehn Prozent der Stimmen fehlen.': '_stimme_n_rel',
    'Er zahlt die fünf Prozent der Summe.': '_summe_n_rel',
    'Er erzielte 65,7 Prozent der Stimmen.': '_stimme_n_rel',
    'Er kennt drei Prozent aller Kinder.': '_kind_n_rel',
    'Er kennt fünf Prozent der Männer.': '_mann_n_rel',
    'Er hilft drei Prozent der Kinder.': '_kind_n_rel',
    'Drei Prozent der Stimmen fehlen.': '_stimme_n_rel',
    'Er kennt ein Prozent der Bevölkerung.': '_bevölkerung_n_rel',
    'Ein Prozent der Stimmen fehlt.': '_stimme_n_rel',
    'Ein Prozent der Bevölkerung fehlt.': '_bevölkerung_n_rel',
}
DETERMINED = [
    'Er zahlt die fünf Euro.', 'Er zahlt diese 50 Euro.', 'Er zahlt diese drei Cent.',
    'Er zahlt die fünf Pfund.', 'Die fünf Prozent fehlen.', 'Die geforderten 10,5 Prozent fehlen.',
    'Er kommt mit den fünf Euro.', 'Die genannten fünf Euro fehlen.',
    'Statt der fünf Euro zahlt er zwei Euro.', 'Statt genannter fünf Euro zahlt er drei Euro.',
]
ORDINARY = [
    'Statt der fünf Männer kommen drei Frauen.', 'Er zahlt statt des Mannes fünf Euro.',
    'Er zahlt statt drei Euro fünf Euro.', 'Er zahlt statt der Kinder fünf Euro.',
    'Drei Prozent fehlen.', 'Die Prozente fehlen.', 'Das Ergebnis liegt bei fünf Prozent.',
    'Er kennt 20 Prozent.', 'Er kennt drei Prozent von den Männern.',
    'Er zahlt zwei Cent.', 'Er zahlt einen Cent.', 'Er zahlt drei Cents.',
    'Er kauft ein Pfund Butter.', 'Er kauft zwei Pfund Butter.', 'Er zahlt ein Pfund.',
    'Er zahlt drei Milliarden Pfund.', 'Er zahlt vier Millionen Euro.',
    'Der Musiker spielt.', 'Die Musiker spielen.', 'Er kennt diesen Musiker.',
    'Er kennt diese drei Musiker.', 'Er hilft den Musikern.', 'Der Name des Musikers fehlt.',
]
BAD = [
    'Er zahlt die drei fünf Euro.', 'Er zahlt einen 50 Euro.', 'Er zahlt die drei Euros.',
    'Er zahlt dem 50 Euro.', 'Er zahlt das 50 Euro.', 'Die fünf Prozent fehlt.',
    'Er zahlt statt den Mann fünf Euro.',
    'Er kennt zwei Prozent drei Prozent.', 'Er kennt zwei Prozent drei Euro.',
    'Er kennt zwei Prozent die Männer.', 'Er kennt drei Prozent den Mann.',
    'Er kennt Prozent der Männer.', 'Drei Prozent der Männer kommt.',
    'Er kennt drei Prozent Männer.', 'Er kennt eine Prozent der Männer.',
    'Er zahlt zwei Centen.', 'Er kauft zwei Pfund die Butter.',
    'Er kennt den Musikern.', 'Er kennt drei Musikern.', 'Er hilft drei Musiker.',
    'Der Musikern spielt.', 'Er zahlt einen Prozent.', 'Eine Prozent fehlt.',
]
# Eren is a regional noun. Its compound is not a Musiker paradigm.
OTHER = ['Er zahlt die fünf, Euro.', 'Er kennt drei Prozent, der Männer.', 'Die Musikeren spielen.']
SENTENCES = [*SHARES, *DETERMINED, *ORDINARY, *BAD, *OTHER]


def run(parse, ace, image):
    rows = parse(ace, image, SENTENCES, roots=SENTENCE_ROOTS, trees=True)
    for text, readings in zip(SENTENCES, rows):
        if text not in OTHER and bool(readings) != (text not in BAD):
            yield f'{text} Unexpected reading count {len(readings)}.'
        if text == 'Die Musikeren spielen.' and any('_musiker_n_rel' in r for r in readings):
            yield f'{text} Spurious weak plural.'
        if text in DETERMINED and not any(' specified-amount ' in r for r in readings):
            yield f'{text} Missing numeral and measure.'
        if text == 'Er zahlt die fünf Euro.' and any(
                not linked(r, 'card_rel', 'ARG1', '_euro_n_currency_rel') or r.count('card_rel') != 1
                or 'udef_q_rel' in r for r in readings):
            yield f'{text} Check cardinal, quantifier and currency.'
        if text in OTHER and any(' specified-amount ' in r for r in readings):
            yield f'{text} Unit must be adjacent.'
        if text in SHARES:
            if not any('fraction-genitive ' in r and
                       linked(r, 'fraction_of_rel', 'ARG1', '_prozent_n_rel') and
                       linked(r, 'fraction_of_rel', 'ARG2', SHARES[text]) for r in readings):
                yield f'{text} Missing proportion or denominator.'
        elif any('fraction-genitive ' in r for r in readings):
            yield f'{text} Spurious genitive.'
