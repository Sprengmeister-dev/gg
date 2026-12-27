"""Case marking belongs to the cardinal or to the preceding determiner."""
import re
from coord_root import SENTENCE_ROOTS

GEN = {
    'Er kennt den Vater zweier Kinder.': ('vater', 'kind', '2'),
    'Er kennt die Mutter dreier Kinder.': ('mutter', 'kind', '3'),
    'Die Mutter zweier Kinder schläft.': ('mutter', 'kind', '2'),
    'Er kennt den Vater zweier kleiner Kinder.': ('vater', 'kind', '2'),
    'Die Mutter dreier kleiner Kinder schläft.': ('mutter', 'kind', '3'),
    'Das Spiel zweier Mannschaften beginnt.': ('spiel', 'mannschaft', '2'),
}
OTHER = ['Wegen zweier Fehler fehlt er.', 'Wegen dreier Fehler fehlt er.']
PLAIN = [
    'Zwei Kinder schlafen.', 'Drei Kinder schlafen.', 'Er kennt zwei Kinder.',
    'Er hilft drei Kindern.', 'Die Mutter der zwei Kinder schläft.',
    'Er kennt die Mutter der drei Kinder.', 'Er kennt die Mutter dieser zwei Kinder.',
    'Das Spiel der zwei Mannschaften beginnt.', 'Das Spiel der drei Mannschaften beginnt.',
    'Kapitel zwei ist interessant.', 'Die Nummer zwei ist klein.', 'Er schläft um zwei Uhr.',
    'Zwei der Kinder schlafen.', 'Drei der Kinder schlafen.',
]
BAD = [
    'Er kennt den Vater zwei Kinder.', 'Er kennt die Mutter drei Kinder.',
    'Das Spiel zwei Mannschaften beginnt.', 'Das Spiel der zweier Mannschaften beginnt.',
    'Er kennt die Mutter dieser zweier Kinder.', 'Er kennt den Vater zweier Kindes.',
    'Er kennt den Vater zweier Kindern.', 'Er kennt den Vater zweier kleinen Kinder.',
    'Er kennt die Mutter dreier kleinen Kinder.', 'Die Mutter dreier Kinder schlafen.',
    'Zweier Kinder schlafen.', 'Dreier Kinder schlafen.', 'Er hat dreier Autos.',
    'Er hilft zweier Kindern.', 'Er fährt mit zweier Kindern.', 'Er kennt zweier Kinder.',
    'Kapitel zweier ist interessant.', 'Die Nummer zweier ist klein.',
    'Er schläft um zweier Uhr.', 'Er schläft um dreier Uhr.',
]
SENTENCES = [*GEN, *OTHER, *PLAIN, *BAD]


def attached(row, parent, child, cardinal):
    h = re.search(fr'"_{parent}_n[^"]*"<[^>]+> LBL: h\d+ ARG0: (x\d+) ', row)
    n = re.search(fr'"_{child}_n[^"]*"<[^>]+> LBL: (h\d+) ARG0: (x\d+) ', row)
    return (h and n and 'card_gen_infl_rule' in row and 'numbered-noun-rule-1' not in row and
            re.search(fr'card_rel<[^>]+> LBL: {n[1]} CARG: "{cardinal}" ARG1: {n[2]} ', row) and
            re.search(fr'"poss_rel"<[^>]+> LBL: h\d+ ARG1: {h[1]} .*?ARG2: {n[2]} ', row))


def run(parse, ace, image):
    output = parse(ace, image, SENTENCES, roots=SENTENCE_ROOTS, trees=True)
    for text, rows in zip(SENTENCES, output):
        if text in BAD:
            if rows:
                yield f'{text} Incorrect genitive licensed'
        elif not rows:
            yield f'{text} Missing reading'
        elif text in GEN and not all(attached(r, *GEN[text]) for r in rows):
            yield f'{text} Incorrect quantification or attachment'
        elif text in PLAIN and any('card_gen_infl_rule' in r for r in rows):
            yield f'{text} Unexpected genitive suffix'
        elif text in OTHER and not any('card_gen_infl_rule' in r for r in rows):
            yield f'{text} Missing genitive after preposition'
