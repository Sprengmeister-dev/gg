"""Digit agreement, quantification and independent uses of numeric tokens."""
from coord_root import SENTENCE_ROOTS
from questions import linked

COUNT = {
    'Er sieht 1 schlafenden Mann.': 'mann',
    'Er sieht 1 lachenden Mann aus Berlin.': 'mann',
    'Er sieht 1 verletzten Mann.': 'mann',
    '1 Kind schläft.': 'kind', '1 kleines Kind schläft.': 'kind',
    '1 Mann kommt.': 'mann', '1 kleine Frau kommt.': 'frau',
    'Er sieht 1 kleinen Mann.': 'mann', 'Er sieht 1 Kind.': 'kind',
    'Er spricht mit 1 kleinem Kind.': 'kind', '1 Kind aus Berlin schläft.': 'kind',
    '1 Mann aus Berlin schläft.': 'mann', '1 Kind mit dem Ball schläft.': 'kind',
    '1 Kind des Mannes schläft.': 'kind',
}
BAD = ['Er sieht kommenden Mann.', 'Er sieht schlafenden Mann.', 'Er sieht bellenden Hund.',
       'Er sieht lachenden Mann aus Berlin.', 'Er sieht verletzten Mann.',
       'Er sieht schlafenden Mann mit Brille.', 'Er sieht kommenden Mann aus Berlin.',
       '1 Kinder schlafen.', '1 Männer kommen.', '1 Kinder aus Berlin schlafen.',
       '1 Kind schlafen.', '2 Kind schläft.', '0 Kind schläft.', 'Rund 1 Kinder schlafen.',
       '1 kleine Kind schläft.', 'Er sieht 1 kleiner Mann.', 'Er spricht mit 1 kleinen Kind.',
       'Eins Kind schläft.', 'Kleines Kind schläft.', 'Kind aus Berlin schläft.',
       'Kleines Kind aus Berlin schläft.', 'Eins Kind aus Berlin schläft.',
       'Schulkind aus Berlin schläft.', 'Er kommt um 30 Uhr.']
PLURAL = [f'{n} Kinder schlafen.' for n in ('0', '2', '11', '21', '1,5', '1 000', '1.000')]
CONTROL = ['Er sieht einen schlafenden Mann.', 'Er sieht den verletzten Mann.',
           'Er sieht schlafende Männer.', 'Er sieht den laufenden Hund.',
           'Er kommt um 1 Uhr.', 'Er kommt um 20 Uhr.', 'Er kommt um 24 Uhr.',
           'Am 1. Mai kommt er.', 'Am 20. Mai kommt er.', 'Er wohnt in Zimmer 1.',
           'Er wohnt in Zimmer 20.', 'Er schläft 1 Stunde.', 'Der Mann hat 1 Euro.',
           '1 Kilometer südlich vom Dorf schläft er.', 'Rund 20 Männer kommen.',
           'Die rund 20 Männer kommen.', 'Zwanzig Männer kommen.', 'Kinder schlafen.',
           'Eine Frau kommt.', 'Ein Kind aus Berlin schläft.']
SENTENCES = [*COUNT, *BAD, *PLURAL, *CONTROL]


def run(parse, ace, image):
    rows = parse(ace, image, SENTENCES, roots=SENTENCE_ROOTS, trees=True)
    for text, rs in zip(SENTENCES, rows):
        if text in BAD:
            if rs:
                yield f'{text} Unexpected sentence reading.'
        elif not rs:
            yield f'{text} Missing sentence reading.'
        elif text in COUNT and not all(
                ' digit-one-sg ' in r and 'CARG: "1"' in r and r.count('card_rel<') == 1
                and linked(r, 'card_rel', 'ARG1', f'_{COUNT[text]}_n_rel') for r in rs):
            yield f'{text} Missing or misattached singular cardinal.'
        elif text in PLURAL and not all(
                'NUM: pl' in r and linked(r, 'card_rel', 'ARG1', '_kind_n_rel') for r in rs):
            yield f'{text} Missing or misattached plural cardinal.'
        elif text in CONTROL and any(' digit-one-sg ' in r for r in rs) and text not in {
                'Er schläft 1 Stunde.', 'Der Mann hat 1 Euro.', '1 Kilometer südlich vom Dorf schläft er.'}:
            yield f'{text} Unexpected singular cardinal.'
