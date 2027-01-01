"""A listed left unit must not decompose into unrelated referents."""
from pathlib import Path
import re
import sys

from coord_root import SENTENCE_ROOTS
from questions import linked

sys.path.insert(0, str(Path(__file__).resolve().parents[1]))
from scripts import nominal_families as families

BASE = families.TARGET.read_text(encoding='utf8')
PRED = dict(re.findall(r'%prefix \(\* (\w+)\)\s+compound-stem-lrule .*?PRED "([^"]+)"', BASE))
UNITS = {a+b for a, b in families.LEXICAL_UNITS}
PARTS = {x for pair in families.LEXICAL_UNITS for x in pair}
TEST = {f'Das {word.capitalize()}museum ist teuer.': word for word in sorted(UNITS | PARTS)}
# The stored lexical item takes precedence. Probe the unlisted
# combination separately so that productive morphology is exercised.
STORED = {}
for part in ('Kunst', 'Landes'):
    text = f'Das {part}museum ist teuer.'
    STORED[text] = f'_{part.lower()}museum_n_rel'
    TEST[f'Das {part}projekt ist teuer.'] = TEST.pop(text)
SENTENCES = [*TEST, *STORED]


def run(parse, ace, image):
    if families.block_reanalysis(BASE) != BASE:
        yield 'Stale lexical blocking constraints.'
    rows = parse(ace, image, SENTENCES, roots=SENTENCE_ROOTS, trees=True)
    for text, readings in zip(SENTENCES, rows):
        if text in STORED:
            if not readings or any(STORED[text] not in r or 'compound_rel' in r for r in readings):
                yield f'Stored predicate lost in {text}'
            continue
        left = TEST[text]
        head = '_projekt_n_rel' if text.endswith('projekt ist teuer.') else '_museum_n_rel'
        if not any(linked(r, 'compound_rel', 'ARG1', head) and
                   linked(r, 'compound_rel', 'ARG2', PRED[left]) for r in readings):
            yield f'Compound unavailable in {text}'
        if left in UNITS and any(r.count('compound_rel') > 1 for r in readings):
            yield f'Unexpected segmentation in {text}'
