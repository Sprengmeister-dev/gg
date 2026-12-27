"""Temporal endpoints licensed by a preposition, with the endpoint as its ground."""
from coord_root import SENTENCE_ROOTS
from questions import linked

ENDPOINTS = {
    'Ab sofort gilt die Regel.': ('ab', 'sofort'),
    'Ab dann gilt die Regel.': ('ab', 'dann'),
    'Seit damals gilt die Regel.': ('seit', 'damals'),
    'Bis eben galt die Regel.': ('bis', 'eben'),
    'Bis dann gilt die Regel.': ('bis', 'dann'),
    'Bis dahin gilt die Regel.': ('bis', 'dahin'),
    'Die Maßnahmen gelten ab sofort.': ('ab', 'sofort'),
    'Er arbeitet ab dann.': ('ab', 'dann'),
    'Er arbeitet seit damals.': ('seit', 'damals'),
    'Er arbeitet bis dahin.': ('bis', 'dahin'),
    'Er arbeitet bis dann.': ('bis', 'dann'),
    'Die am Montag beschlossenen Maßnahmen gelten ab sofort.': ('ab', 'sofort'),
}
RANGES = ['Von gestern bis heute war er hier.', 'Von damals bis heute gilt die Regel.',
          'Von Montag bis heute gilt die Regel.', 'Von nun bis morgen gilt die Regel.',
          'Von Montag bis Freitag arbeitet er.', 'Von München bis Berlin fährt er.']
OTHER = ['Von nun an gilt die Regel.', 'Von da an gilt die Regel.', 'Von damals an gilt die Regel.',
         'Bis vor wenigen Tagen galt die Regel.', 'Ab morgen gilt die Regel.',
         'Von jetzt an gilt die Regel.', 'Er arbeitet sofort.', 'Damals arbeitete er.',
         'Dann kommt er.', 'Die Regel gilt schon lange.']
BAD = ['Ab nie gilt die Regel.', 'Ab schnell gilt die Regel.', 'Seit sofort gilt die Regel.',
       'Bis sofort gilt die Regel.', 'Ab dahin gilt die Regel.', 'Seit dann gilt die Regel.',
       'Von sofort an gilt die Regel.', 'Ab sehr gilt die Regel.', 'Seit dahin gilt die Regel.']
MIXED = ['Von Berlin bis heute gilt die Regel.']
SENTENCES = [*ENDPOINTS, *RANGES, *OTHER, *BAD, *MIXED]


def run(parse, ace, image):
    rows = parse(ace, image, SENTENCES, roots=SENTENCE_ROOTS, trees=True)
    for text, readings in zip(SENTENCES, rows):
        if text in BAD:
            if readings:
                yield f'Unexpected boundary in {text}'
        elif text in MIXED:
            if any(' von-bis ' in r for r in readings):
                yield f'Mixed spatial and temporal range in {text}'
        elif not readings:
            yield f'Missing analysis in {text}'
        elif text in ENDPOINTS:
            prep, word = ENDPOINTS[text]
            if not any(linked(r, f'_{prep}_p_setting_rel', 'ARG2', 'time_rel')
                       and linked(r, f'_{word}_a_rel', 'ARG1', 'time_rel') for r in readings):
                yield f'Unbound temporal endpoint in {text}'
        elif text in RANGES and not any('_von-bis_p_rel' in r for r in readings):
            yield f'Missing interval in {text}'
