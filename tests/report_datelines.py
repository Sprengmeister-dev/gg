"""Geographical datelines must introduce a complete, normally spelled report."""
import re

from proper_names import named_arguments
from coord_root import SENTENCE_ROOTS
from questions import linked

AGENCIES = {
    'New York (dpa) - Die Frau schläft.': ('New York', 'dpa'),
    'Potsdam (dpa/bb) - Der Mann schläft.': ('Potsdam', 'dpa/bb'),
    'Kaiserslautern (ots) - Peter schläft.': ('Kaiserslautern', 'ots'),
    'München (dpa) – Er kommt.': ('München', 'dpa'),
    'Berlin (AFP) – Der Mann schläft.': ('Berlin', 'AFP'),
    'Wien (APA) – Wer kommt?': ('Wien', 'APA'),
}
REPORTS = {
    **{text: place for text, (place, _) in AGENCIES.items()},
    'Leipzig (Sachsen) – Die Frau schläft.': 'Leipzig',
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
BAD = ['Berlin (dpa/xyz) – Peter schläft.', 'Peter (dpa) – Die Frau schläft.', 'Wien (dpa) – der Mann schläft.',
       'Wien (dpa) – Der Mann schlafen.', 'Wien (dpa) – Der Mann schläft',
       'Wien (dpa) – Das Kind.', 'Wien (dpa) – Dass er kommt.',
       'Wien (dpa – Die Frau schläft.', 'Wien dpa) – Die Frau schläft.',
       'Wien (dpa) Peter schläft.', 'Wien (dpa) (dpa) – Peter schläft.',
       'Wien (dpa) – Der Mann Schläft.', 'Wien (xy) – Die Frau schläft.',
       'Peter – Die Frau schläft.', 'Hans – Peter schläft.', 'Der Mann – Peter schläft.',
       'Wetter – Peter schläft.', 'Qzxoria – Peter schläft.', 'Wien – Die Frau schlafen.',
       'Wien – Das Kind.', 'Wien – Dass das Kind schläft.', 'Wien – der Mann schläft.',
       'Wien, Peter schläft.', 'Wien – Der Mann Schläft.', 'Wien – Der Mann schläft']
SENTENCES = [*REPORTS, *CONTROLS, *BAD]


def origin(row, place):
    # Both the report and the dateline may contain named_rel.
    ref = named_arguments(row).get(place)
    return ref and re.search(fr'"dateline_rel"<[^>]*> [^>]*?ARG2: {ref} ', row)


def run(parse, ace, image):
    rows = parse(ace, image, SENTENCES, roots=SENTENCE_ROOTS, trees=True)
    for text, readings in zip(SENTENCES, rows):
        if text in BAD:
            if readings:
                yield f'Unexpected dateline or spelling: {text}'
        elif text in REPORTS:
            rule = ' agency-dateline ' if text in AGENCIES else ' news-dateline '
            if text in AGENCIES:
                name = AGENCIES[text][1]
                if not readings or any(
                        ' wire-marker ' not in r or f'CARG: "{name}"' not in r or
                        not linked(r, 'wire_service_rel', 'ARG1', 'dateline_rel') or
                        not origin(r, REPORTS[text])
                        for r in readings):
                    yield f'Missing or misattached agency: {text}'
            elif any('wire_service_rel' in r for r in readings):
                yield f'Invented agency: {text}'
            if not any(rule in r and 'dateline_rel' in r
                       and REPORTS[text] in r and ('SF: ques' in r or 'SF: pol-ques' in r
                                                  or not text.endswith('?')) for r in readings):
                yield f'Dateline missing or lost question: {text}'
            if text == 'Wien – Der Mann schläft.' and not any(
                    linked(r, 'dateline_rel', 'ARG2', 'named_rel') and
                    linked(r, 'dateline_rel', 'ARG1', '_schlafen_v_n-haben_rel') for r in readings):
                yield 'Dateline not linked to the report and its source.'
        elif not readings or any('dateline_rel' in r for r in readings):
            yield f'Changed ordinary punctuation: {text}'
