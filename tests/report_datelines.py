"""Geographical datelines must introduce a complete, normally spelled report."""
from coord_root import SENTENCE_ROOTS
from questions import linked

REPORTS = {
    'Wien – Peter schläft.': 'Wien',
    'Wien – Der Mann schläft.': 'Wien',
    'Berlin - Peter schläft.': 'Berlin',
    'München – Wer schläft?': 'München',
    'Bonn – Regnet es?': 'Bonn',
    'Bern – Heute scheint die Sonne.': 'Bern',
    'Berlin – Der Mann schläft in München.': 'Berlin',
    'New York – Die Frau kommt.': 'New York',
    'Bad Homburg – Der Mann schläft.': 'Bad Homburg',
}
CONTROLS = ['Die Wahl: Wer gewinnt?', 'Peter schläft – er ist müde.',
            'Berlin: Die Kinder spielen.', 'Peter schläft - er ist müde.']
BAD = ['Peter – Die Frau schläft.', 'Hans – Peter schläft.', 'Der Mann – Peter schläft.',
       'Wetter – Peter schläft.', 'Qzxoria – Peter schläft.', 'Wien – Die Frau schlafen.',
       'Wien – Das Kind.', 'Wien – Dass das Kind schläft.', 'Wien – der Mann schläft.',
       'Wien, Peter schläft.', 'Wien – Der Mann Schläft.', 'Wien – Der Mann schläft']
SENTENCES = [*REPORTS, *CONTROLS, *BAD]


def run(parse, ace, image):
    rows = parse(ace, image, SENTENCES, roots=SENTENCE_ROOTS, trees=True)
    for text, readings in zip(SENTENCES, rows):
        if text in BAD:
            if readings:
                yield f'Unexpected dateline or spelling: {text}'
        elif text in REPORTS:
            if not any(' news-dateline ' in r and 'dateline_rel' in r
                       and REPORTS[text] in r and ('SF: ques' in r or 'SF: pol-ques' in r
                                                  or not text.endswith('?')) for r in readings):
                yield f'Dateline missing or lost question: {text}'
            if text == 'Wien – Der Mann schläft.' and not any(
                    linked(r, 'dateline_rel', 'ARG2', 'named_rel') and
                    linked(r, 'dateline_rel', 'ARG1', '_schlafen_v_n-haben_rel') for r in readings):
                yield 'Dateline not linked to the report and its source.'
        elif not readings or any('dateline_rel' in r for r in readings):
            yield f'Changed ordinary punctuation: {text}'
