"""Speech-time anchoring versus ordinary adjective and noun combinations."""
from coord_root import SENTENCE_ROOTS
from questions import linked

DEICTIC = {
    'Er kommt kommende Woche.': 'kommend',
    'Er kam vergangene Woche.': 'vergangen',
    'Er kommt kommenden Montag.': 'kommend',
    'Er kam vergangenen Mittwoch.': 'vergangen',
    'Er arbeitet seit vergangener Woche.': 'vergangen',
    'Er arbeitet ab kommendem Jahr.': 'kommend',
    'Er plant für kommendes Wochenende.': 'kommend',
    'Er kam vorletzten Freitag.': 'vorletzt',
    'Er kam vorletztes Jahr.': 'vorletzt',
    'Er kam vorletzte Woche.': 'vorletzt',
}
POINTS = {f'Er kommt {p} Mitternacht.': p for p in ['vor', 'seit', 'ab', 'um']}
CONTROL = ['Sie kam Ende letzten Jahres.', 'Er kommt Anfang kommenden Jahres.',
           'Sie kommt Mitte nächsten Monats.', 'Er kam Ende dieses Jahres.',
           'Sie kam Ende des letzten Jahres.', 'Er kommt Anfang übernächsten Jahres.',
           'Sie kam Anfang vergangener Woche.', 'Sie kommt nächstes Jahr.',
           'Er kommt nächste Woche.', 'Er kam letzten Freitag.', 'Er arbeitet seit vorigem Jahr.',
           'Er kommt in der kommenden Woche.', 'Er kam in der vergangenen Woche.',
           'Er kommt gegen Mitternacht.', 'Er kam nach Mitternacht.', 'Er kommt bis Mitternacht.',
           'Die kommende Woche ist wichtig.', 'Der kommende Zug ist schnell.']
BAD = [
    'Sie kam Ende letztes Jahres.', 'Er kommt Anfang nächstes Jahres.',
    'Er kam Anfang vergangenes Jahres.', 'Sie kommt nächstes Monats.',
    'Er arbeitet seit vergangene Woche.', 'Er arbeitet seit vergangenem Woche.',
    'Er arbeitet ab kommenden Jahr.', 'Er kam vergangener Montag.',
    'Er kommt kommende Monat.', 'Er kommt kommendes Woche.', 'Er kommt vorletzter Woche.',
    'Er kommt vor Tischbein.', 'Er kommt um Fahrrad.', 'Er arbeitet seit vergangener Tür.',
    'Er kommt kommende Frau.', 'Er sieht kommenden Mann.', 'Er liest vergangenes Buch.',
    'Er kommt vor Mitternächte.', 'Er kommt vor mitternacht.',
]
SENTENCES = [*DEICTIC, *POINTS, *CONTROL, *BAD]


def run(parse, ace, image):
    rows = parse(ace, image, SENTENCES, roots=SENTENCE_ROOTS, trees=True)
    for text, readings in zip(SENTENCES, rows):
        if text in BAD:
            if readings:
                yield f'Unexpected calendar reading in {text}'
        elif not readings:
            yield f'Missing calendar reading in {text}'
        elif text in DEICTIC:
            if not any(f'_{DEICTIC[text]}_q_rel' in r for r in readings):
                yield f'Missing temporal anchor in {text}'
        elif text in POINTS:
            if not any(linked(r, f'_{POINTS[text]}_p_time_rel', 'ARG2', '_mitternacht_n_rel')
                       for r in readings):
                yield f'Missing time point in {text}'
