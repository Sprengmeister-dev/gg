"""Probe agreement and quantification in the reviewed nominal extensions."""
from pathlib import Path
import csv

from coord_root import SENTENCE_ROOTS
from pnc import quantified

ROOT = Path(__file__).resolve().parents[1]
with (ROOT/'scripts/abstracts.tsv').open(encoding='utf8') as source:
    NOUNS = {r['lemma']: r['predicate'] for r in csv.DictReader(source, delimiter='\t')
             if r['evidence'] == 'news-2022'}
with (ROOT/'scripts/abstracts.tsv').open(encoding='utf8') as source:
    MATERIAL = {r['lemma']: r['predicate'] for r in csv.DictReader(source, delimiter='\t')
                if r['evidence'] == 'material-review'}
if not NOUNS or not MATERIAL:
    raise ValueError('Missing reviewed noun senses')
# First person avoids two independently licensed verb inflections for 'braucht'.
POSITIVE = {f'Ich brauche {word}.': pred for word, pred in NOUNS.items()}
POSITIVE.update({f'{word} ist wichtig.': pred for word, pred in NOUNS.items()})
NEGATIVE = {f'{word} sind wichtig.': pred for word, pred in NOUNS.items()}
# Some forms are also regular plurals (Dünger, Spargel). Test the
# singular determination rule independently of those readings.
MASS_SG = {template.format(word): pred for word, pred in MATERIAL.items()
           for template in ('Ich brauche {}.', '{} ist wichtig.')}
# Aberglaube has an oblique singular in -n.
MASS_SG['Ich brauche Aberglauben.'] = MASS_SG.pop('Ich brauche Aberglaube.')
MASS_AGR = {f'{word} sind wichtig.': pred for word, pred in MATERIAL.items()}
CONTROL = [
    'Ich brauche Kleidung.', 'Die Kleidung ist neu.',
    'Wir brauchen frische Suppe.', 'Mit neuer Schutzkleidung arbeitet er.',
    'Ich brauche warmes Wasser.', 'Die Suppe ist heiß.', 'Ich sehe eine Suppe.',
    'Er hat zwei Suppen.', 'Er hat die Unstimmigkeiten geklärt.',
    'Die Plastik ist schön.', 'Das Plastik ist billig.', 'Die Kleidung ist teuer.',
    'Die Übung ist wichtig.', 'Die Übungen sind wichtig.', 'Er braucht eine Übung.',
    'Sie bekommt die Verstärkung.', 'Die Wirkung ist wichtig.', 'Er zeigt Wirkung.',
    'Frischen Treibstoff braucht er.', 'Er braucht viel Übung.', 'Er braucht frischen Treibstoff.', 'Er arbeitet mit großer Routine.',
]
BAD = [
    'Ich brauche Aberglaube.', 'Chaos sind wichtig.',
    'Mit neue Schutzkleidung arbeitet er.', 'Er braucht frischem Brennholz.',
    'Er trägt Schutzhelm.', 'Er braucht Telefon.', 'Er braucht Weinglas.',
    'Er braucht Auto.', 'Er braucht Mann.', 'Er braucht Frau.', 'Er braucht Helm.',
    'Er braucht einen Übung.',
    # In the middle field 'frischer' can also be a comparative adverb.
    'Frischer Treibstoff braucht er.', 'Er arbeitet mit frischen Treibstoff.',
    'Er braucht große Treibstoff.', 'Er braucht großen Übung.', 'Er arbeitet mit große Routine.',
    'Er braucht einer Übung.', 'Er braucht hellem Tageslicht.', 'Er braucht großen Tageslicht.',
]
GLASSES = ['Das Weinglas ist neu.', 'Die Weingläser sind neu.', 'Ich brauche ein Weinglas.']
SENSE_CHECK = {
    'Er braucht Totholz.': ('Totholz', '_totholz-w04794ee775_n_rel'),
    'Er braucht Schotter.': ('Schotter', '_schotter-w29c29bcfa4_n_rel'),
    'Er braucht Smalltalk.': ('Smalltalk', '_smalltalk-wd6313f027f_n_rel'),
}
SENTENCES = [*GLASSES, *SENSE_CHECK, *MASS_SG, *MASS_AGR, *POSITIVE, *NEGATIVE, *CONTROL, *BAD]


def run(parse, ace, image):
    rows = parse(ace, image, SENTENCES, roots=SENTENCE_ROOTS, trees=True)
    for text, readings in zip(SENTENCES, rows):
        if text in SENSE_CHECK:
            word, other = SENSE_CHECK[text]
            bare = [r for r in readings if ' empty-det-sg ' in r]
            if not any(MATERIAL[word] in r for r in bare) or any(other in r for r in bare):
                yield f'{text} Check which sense is licensed without an article.'
        elif text in GLASSES:
            if not readings or not all('_weinglas_n_rel' in r and '_glas-substance_n_rel' not in r
                                       for r in readings):
                yield f'{text} Missing countable vessel or spurious substance.'
        elif text in MASS_SG or text in MASS_AGR:
            pred = MASS_SG.get(text) or MASS_AGR[text]
            count = sum(' empty-det-sg ' in row and quantified(row, pred) for row in readings)
            if count != int(text in MASS_SG):
                yield f'{text} Found {count} quantified singulars for {pred}.'
        elif text in NEGATIVE:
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
