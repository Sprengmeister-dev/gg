"""A name does not license the ordinary count reading or its inflection."""
from pathlib import Path
import sys

from coord_root import SENTENCE_ROOTS

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT))
from scripts.appellatives import SENSES

SLOTS = {}
for row in (ROOT/'reviewed-nouns.tab').read_text().splitlines():
    if not row or row.startswith(';'):
        continue
    form, rule, stem = row.split()
    word = stem.capitalize()
    if word not in SENSES:
        continue
    _, _, cases, number = rule.split('-')
    for case in ('ngda' if cases == 'c' else cases):
        SLOTS.setdefault((word, number, case), set()).add(form.capitalize())

GOOD = {}
BAD = {}
for word, record in SENSES.items():
    gender = record['gender']
    art = {'m': 'Ein', 'n': 'Ein', 'f': 'Eine'}[gender]
    wrong = 'Die' if gender != 'f' else 'Das'
    GOOD[f'{art} {word} fehlt.'] = word
    BAD[f'{wrong} {word} fehlt.'] = word
    for form in SLOTS[word, 'p', 'n']:
        GOOD[f'Zwei {form} fehlen.'] = word
    for form in SLOTS[word, 'p', 'd']:
        GOOD[f'Er spricht von den {form}.'] = word
    for form in SLOTS[word, 'p', 'n'] - SLOTS[word, 'p', 'd']:
        BAD[f'Er spricht von den {form}.'] = word
    for form in SLOTS[word, 's', 'g']:
        art = 'der' if gender == 'f' else 'des'
        GOOD[f'Der Name {art} {form} fehlt.'] = word
BAD['Zwei Hammer fehlen.'] = 'Hammer'
BAD['Zwei Bachs fehlen.'] = 'Bach'
BAD['Zwei Novums fehlen.'] = 'Novum'
GOOD['Das ist ein Novum.'] = 'Novum'
GOOD['Er sieht einen Hammer.'] = 'Hammer'
GOOD['Er sieht einen Bach.'] = 'Bach'
CONTROL = ['Peter Müller kommt.', 'Peter Schneider kommt.', 'Er kennt Peter Müller.']
SENTENCES = [*GOOD, *BAD, *CONTROL]


def run(parse, ace, image):
    rows = parse(ace, image, SENTENCES, trees=True, roots=SENTENCE_ROOTS)
    for text, readings in zip(SENTENCES, rows):
        if text in CONTROL:
            if not any('named_rel' in row for row in readings):
                yield f'{text} Missing name reading.'
            continue
        word = GOOD.get(text, BAD.get(text))
        pred = SENSES[word]['predicate']
        own = [r for r in readings if f'common-{word.lower()}-n ' in r]
        if text in BAD and own:
            yield f'{text} Spurious count noun reading.'
        if text in GOOD and (not own or any(f'"{pred}"' not in r for r in own)):
            yield f'{text} Missing count noun predicate {pred}.'
