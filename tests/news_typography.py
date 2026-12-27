"""Orthographic equivalents must preserve values, case and sentence boundaries."""
from coord_root import SENTENCE_ROOTS

AMOUNTS = {
    '35\u2009750': '35750', "35'750": '35750', '35’750': '35750',
    '2\u200a500': '2500', '2\xa0500': '2500', '3\u202f500': '3500',
    '1.000.000': '1000000', '1’000’000': '1000000',
    '1\u2009000\u2009000\u2009000': '1000000000', '3’500,50': '3500,50',
}
GOOD = {f'Er zahlt {form} Euro.': f'CARG: "{n}"' for form, n in AMOUNTS.items()}
GOOD.update({f'Das Thermometer zeigt {form}.': '_grad+celsius_n_rel'
             for form in ('25°C', '25 °C', '25,5 °C', '25\u202f°C')})
GOOD.update({'Das Ma\u0308dchen schläft.': '_schlafen_v_n-haben_rel',
             'Peter schläft ‒ er ist müde.': '_schlafen_v_n-haben_rel',
             'Wie geht‘s dir?': 'SF: ', 'Was soll‘s werden?': 'SF: ',
             'Wenn’s regnet, kommt er.': 'SF: ', "Soll's losgehen?": 'SF: '})
BAD = [f'Er zahlt {form} Euro.' for form in
       ('7’50', "1'23'456", '1.234’567', '35’750’5', '7000’000', '00’123', '12.50')]
BAD += ['Das Thermometer zeigt 5°c.', 'Das Thermometer zeigt 5 °.',
        'Das ma\u0308dchen schläft.', 'Das Ma\u0308dchen schlafen.',
        'Peter schläft ‒ er sind müde.']
SENTENCES = [*GOOD, *BAD]


def run(parse, ace, image):
    rows = parse(ace, image, SENTENCES, roots=SENTENCE_ROOTS)
    for text, readings in zip(SENTENCES, rows):
        if text in BAD:
            if readings:
                yield f'Unexpected repair: {text}'
        elif not readings or any(GOOD[text] not in r for r in readings):
            yield f'Missing analysis or wrong value: {text}'
