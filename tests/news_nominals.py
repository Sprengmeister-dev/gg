"""Probe agreement and quantification in the independent 2022 nominal extension."""
from pathlib import Path
import csv

from coord_root import SENTENCE_ROOTS
from pnc import quantified

ROOT = Path(__file__).resolve().parents[1]
with (ROOT/'scripts/abstracts.tsv').open(encoding='utf8') as source:
    NOUNS = {r['lemma']: r['predicate'] for r in csv.DictReader(source, delimiter='\t')
             if r['evidence'] == 'news-2022'}
if not NOUNS:
    raise ValueError('Missing reviewed noun senses')
# First person avoids two independently licensed verb inflections for 'braucht'.
POSITIVE = {f'Ich brauche {word}.': pred for word, pred in NOUNS.items()}
POSITIVE.update({f'{word} ist wichtig.': pred for word, pred in NOUNS.items()})
NEGATIVE = {f'{word} sind wichtig.': pred for word, pred in NOUNS.items()}
CONTROL = [
    'Die Übung ist wichtig.', 'Die Übungen sind wichtig.', 'Er braucht eine Übung.',
    'Sie bekommt die Verstärkung.', 'Die Wirkung ist wichtig.', 'Er zeigt Wirkung.',
    'Frischen Treibstoff braucht er.', 'Er braucht viel Übung.', 'Er braucht frischen Treibstoff.', 'Er arbeitet mit großer Routine.',
]
BAD = [
    'Er braucht Auto.', 'Er braucht Mann.', 'Er braucht Frau.', 'Er braucht Helm.',
    'Er braucht einen Übung.',
    # In the middle field 'frischer' can also be a comparative adverb.
    'Frischer Treibstoff braucht er.', 'Er arbeitet mit frischen Treibstoff.',
    'Er braucht große Treibstoff.', 'Er braucht großen Übung.', 'Er arbeitet mit große Routine.',
    'Er braucht einer Übung.', 'Er braucht hellem Tageslicht.', 'Er braucht großen Tageslicht.',
]
SENTENCES = [*POSITIVE, *NEGATIVE, *CONTROL, *BAD]


def run(parse, ace, image):
    rows = parse(ace, image, SENTENCES, roots=SENTENCE_ROOTS, trees=True)
    for text, readings in zip(SENTENCES, rows):
        if text in NEGATIVE:
            if any(quantified(r, NEGATIVE[text]) for r in readings):
                yield f'{text} Bare singular used as plural subject.'
        elif text in BAD:
            if readings:
                yield f'{text} Unexpected acceptance.'
        elif text in POSITIVE:
            pred = POSITIVE[text]
            if sum(quantified(r, pred) for r in readings) != 1:
                yield f'{text} Expected one quantified {pred}.'
        elif not readings:
            yield f'{text} Missing ordinary use.'
