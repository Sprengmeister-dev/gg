"""Antecedent retrieval for a postfield clause elaborating an NP."""
from coord_root import SENTENCE_ROOTS
from questions import linked

REMOTE = {
    'Er zieht die Möglichkeit in Betracht, dass er kommt.': 'möglichkeit',
    'Er zieht die Idee in Betracht, dass er kommt.': 'idee',
    'Er zieht den Vorschlag in Betracht, dass er kommt.': 'vorschlag',
    'Er nimmt die Tatsache in Kauf, dass sie kommt.': 'tatsache',
    'Er hat den Antrag gestellt, dass sie kommt.': 'antrag',
    'Er hat die Behauptung aufgestellt, dass sie kommt.': 'behauptung',
    'Er hat das Gerücht gehört, dass sie kommt.': 'gerücht',
    'Er hat die Nachricht bekommen, dass sie kommt.': 'nachricht',
    'Er hat die gute Idee gehabt, dass er kommt.': 'idee',
    'Die Möglichkeit besteht, dass er kommt.': 'möglichkeit',
}
LOCAL = [
    'Er zieht die Idee, dass er kommt, in Betracht.',
    'Die Möglichkeit, dass er kommt, besteht.',
    'Er hat die Idee, dass sie kommt.', 'Er zieht in Betracht, dass er kommt.',
    'Er zieht es in Betracht, dass er kommt.', 'Er sieht den Vorschlag.',
    'Der Mann, der mich fragte, sah mich.',
    'Der Mann ist gekommen, den ich kenne.', 'Der Mann glaubt, dass er kommt.',
    'Er hat das Buch gelesen, das ich kenne.',
]
BAD = [
    'Sie zieht den Mann in Betracht, dass er kommt.',
    'Sie zieht ihn in Betracht, dass er kommt.',
    'Er zieht die Frau in Betracht, dass sie kommt.',
    'Er zieht den Tisch in Betracht, dass er kommt.',
    'Er zieht Peter in Betracht, dass er kommt.',
    'Sie zieht die Möglichkeit in Betracht dass er kommt.',
    'Sie zieht die Möglichkeit in Betracht, dass kommt er.',
    'Er zieht die Idee in Betracht, dass er kommen.',
]
FREE = ['Er läuft so schnell, dass er den Bus erreicht.',
        'Er schläft so fest, dass er nichts hört.',
        'Er schreit so, dass alle ihn hören.', 'Sie war so müde, dass sie schlief.',
        'Wir müssen uns beeilen, dass wir den Zug noch erreichen.']
SENTENCES = [*REMOTE, *LOCAL, *FREE, *BAD]


def run(parse, ace, image):
    for text, rows in zip(SENTENCES, parse(ace, image, SENTENCES, roots=SENTENCE_ROOTS, trees=True)):
        if bool(rows) != (text not in BAD):
            yield f'{text} Unexpected acceptability.'
        anchored = [r for r in rows if ' h-content-extraposed ' in r]
        if text in REMOTE:
            noun = f'_{REMOTE[text]}_n_rel'
            if not anchored or any(' bind-anc-' not in r or
                                   not linked(r, 'nominal_content_rel', 'ARG1', noun)
                                   for r in anchored):
                yield f'{text} Wrong nominal anchor.'
        elif anchored:
            yield f'{text} Redundant extraposition.'
