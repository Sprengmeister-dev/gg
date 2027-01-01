"""Each AP has its own relation. The coordination shares its subject."""
import re

from coord_root import SENTENCE_ROOTS
from questions import linked

WEATHER = [f'{first} wird {degree}warm und sonnig.'
           for first in ('Das Wetter', 'Wir lachen, denn das Wetter')
           for degree in ('', 'sehr ', 'bombig ')]
CHANGE = ['Peter wird müde und krank.', 'Peter wird sehr müde und krank.',
          'Er kommt, denn Peter wird müde und krank.']
KEEP = ['Das Wetter ist warm und sonnig.', 'Peter bleibt müde und krank.',
        'Er kommt müde und krank.', 'Er kommt müde, denn er hat wenig geschlafen.',
        'Er lacht, denn Peter kommt müde und krank.', 'Die Stimmung ist bombig.',
        'Er ist verletzt Weltmeister geworden.']
BAD = ['Peter werden müde und krank.', 'Peter wird müde und kranken.',
       'Peter wird müde und.', 'Das Wetter wird warm und sonnig']
SENTENCES = WEATHER + CHANGE + KEEP + BAD


def connected(row, text):
    if ' coord-comp-prd ' not in row:
        return False
    first, second, bearer = (('warm', 'sonnig', '_wetter_n_rel') if text in WEATHER
                             else ('müde', 'krank', 'named_rel'))
    if not all(linked(row, f'_{adj}_a_rel', 'ARG1', bearer) for adj in (first, second)):
        return False
    for degree in ('bombig', 'sehr'):
        # Narrow scope and scope over both graded properties are possible.
        if degree in text and not any(linked(row, f'_{degree}_a_rel', 'ARG1', target)
                                      for target in (f'_{first}_a_rel', '_und_coord_rel')):
            return False
    change = re.search(r'_werden_v_sein_rel"?<[^>]*> LBL: h\d+ ARG1: (h\d+)', row)
    result = re.search(r'_und_coord_rel"?<[^>]*> LBL: (h\d+)', row)
    return change and result and f'{change[1]} qeq {result[1]}' in row


def run(parse, ace, image):
    rows = parse(ace, image, SENTENCES, trees=True, roots=SENTENCE_ROOTS)
    for text, readings in zip(SENTENCES, rows):
        if text in BAD:
            if readings:
                yield f'Unexpected property coordination in {text}'
        elif not readings:
            yield f'Missing analysis in {text}'
        elif text not in KEEP and not all(connected(r, text) for r in readings):
            yield f'Detached or incorrectly scoped property in {text}'
        elif text not in KEEP:
            for degree in ('bombig', 'sehr'):
                first = 'warm' if text in WEATHER else 'müde'
                if degree in text and not any(linked(r, f'_{degree}_a_rel', 'ARG1', f'_{first}_a_rel')
                                              for r in readings):
                    yield f'Missing narrow scope in {text}'
