"""Agreement, selection and MRS links in two kinds of nominal combination."""
from pathlib import Path
import re
import sys

from coord_root import SENTENCE_ROOTS
from proper_names import named_arguments
from questions import linked

# Keep the regression modules ahead of identically named generators.
sys.path.append(str(Path(__file__).resolve().parents[1] / 'scripts'))
from name_homographs import FAMILY, GIVEN

PAIRS = {f'Peter {n} schläft.': ('Peter', n) for n in FAMILY}
PAIRS.update({f'{n} Müller schläft.': (n, 'Müller') for n in GIVEN})
PAIRS.update({f'{a} {b} schläft.': (a, b) for a, b in (
    ('Thomas', 'Mann'), ('Rishi', 'Sunak'), ('Carlo', 'Masala'),
    ('Anna', 'Wiese'), ('Marco', 'Rose'), ('Jude', 'Bellingham'))})
OBJECTS = {f'Er {verb} {first} {last}.': (first, last, pred)
           for first, last in [('Rishi', 'Sunak'), ('Carlo', 'Masala'), ('Anna', 'Wiese'),
                               ('Marco', 'Rose'), ('Jude', 'Bellingham')]
           for verb, pred in [('sieht', 'sehen'), ('hilft', 'helfen')]}
FREE = sorted({f'{n} schläft.' for n in FAMILY + GIVEN})
DURATIONS = ('Arbeit Ausbildung Berufserfahrung Erfahrung Geduld Mitgliedschaft Pause Praxis '
             'Ruhe Training Verspätung Verzögerung Vorbereitung Wartezeit Vorsprung Rückstand Abstand').split()
SCORES = ['Vorsprung', 'Rückstand', 'Abstand']
MEASURES = {f'Er hat drei Monate {n}.': ('monat', n.lower()) for n in DURATIONS}
MEASURES.update({f'Er hat zwei Punkte {n}.': ('punkt', n.lower()) for n in SCORES})
MEASURES.update({
    'Zwei Jahre Haft sind lang.': ('jahr', 'haft_n_custody'),
    'Zwei Jahre Haft ist lang.': ('jahr', 'haft_n_custody'),
    'Zwei Jahre Arbeit sind lang.': ('jahr', 'arbeit'),
    'Zwei Jahre Arbeit ist lang.': ('jahr', 'arbeit'),
    'Mit drei Jahren Erfahrung kommt er.': ('jahr', 'erfahrung'),
    'Drei Jahre Erfahrung sind wichtig.': ('jahr', 'erfahrung'),
    'Er hat einen Punkt Vorsprung.': ('punkt', 'vorsprung'),
    'Mit zwei Punkten Vorsprung gewinnt er.': ('punkt', 'vorsprung'),
    'Zwei Punkte Vorsprung ist wichtig.': ('punkt', 'vorsprung'),
    'Zwei Punkte Vorsprung sind wichtig.': ('punkt', 'vorsprung'),
    'Er hat drei Sekunden Rückstand.': ('sekunde', 'rückstand'),
    'Er hat drei Minuten Verspätung.': ('minute', 'verspätung'),
})
INVALID = [
    'Berlin: Peter schlafen.', 'Neue Wahl: Der Mann schlafen.',
    'Er sieht Junge, Mutter sowie Kind.', 'Er glaubt den Mann für Maria.',
    'Peter Haus schläft.', 'Peter Apfel schläft.', 'Rishi Haus schläft.',
    'Peter Buch schlafen.', 'Carlo Masala schlafen.', 'Rishi Sunak schlafen.',
    'Müller Buch schläft.', 'Er sieht Peter buch.', 'Er sieht roman Müller.',
    'Er hat Punkte Vorsprung.', 'Er hat zwei Punkte Haft.', 'Er hat zwei Punkte Ausbildung.',
    'Er hat drei Liter Verspätung.', 'Er hat zwei Liter Vorsprung.', 'Er hat zwei Kilo Erfahrung.',
    'Er hat drei Tage Buch.', 'Mit drei Jahre Erfahrung kommt er.',
    'Mit zwei Punkte Vorsprung gewinnt er.', 'Er hat zwei Wochen guten Arbeit.',
    'Er arbeitet mit zwei Jahren gute Erfahrung.', 'Er hat drei Punkten Vorsprung.',
    'Er hat zwei Punkt Vorsprung.', 'Mit einem Punkte Vorsprung gewinnen er.',
]
ORDINARY = ['Berlin: Die Kinder spielen.', 'Er wohnt in Berlin.', 'Der Roman ist gut.', 'Das Buch ist gut.', 'Die Rose ist schön.',
            'Das Kind schläft.', 'Der Mann schläft.', 'Er liest den Roman.',
            'Er hat einen Vorsprung.', 'Er hat drei Punkte.', 'Die Punkte sind wichtig.']
SENTENCES = [*PAIRS, *OBJECTS, *FREE, *MEASURES, *INVALID, *ORDINARY]


def person(row, given, family, verb='schlafen'):
    names = named_arguments(row)
    if given not in names or family not in names:
        return False
    person_id = names[family]
    role = 'ARG1' if verb == 'schlafen' else 'ARG2'
    return bool(re.search(fr'"compound_rel"<[^>]+> LBL: h\d+ ARG1: {person_id} .*?ARG2: {names[given]} ', row)
                and re.search(fr'"_{verb}_[^"]+"<[^>]+> LBL: h\d+ .*?{role}: {person_id} ', row))


def run(parse, ace, image):
    rows = parse(ace, image, SENTENCES, trees=True, roots=SENTENCE_ROOTS)
    for text, rs in zip(SENTENCES, rows):
        if text in PAIRS or text in OBJECTS:
            expected = PAIRS.get(text) or OBJECTS[text]
            n = sum(person(r, *expected) for r in rs)
            if n != 1:
                yield f'{text} Expected one linked name, got {n}.'
        elif text in FREE:
            if any(' homograph-' in r for r in rs):
                yield f'{text} Bound name used alone.'
        elif text in MEASURES:
            unit, content = MEASURES[text]
            pred = '_haft_n_custody_rel' if content == 'haft_n_custody' else f'_{content}_n_rel'
            n = sum(bool(linked(r, 'unspec_mod_rel', 'ARG1', pred)
                         and linked(r, 'unspec_mod_rel', 'ARG2', f'_{unit}_n_rel')) for r in rs)
            if n != 1:
                yield f'{text} Expected one measure link, got {n}.'
        elif text in INVALID:
            if rs:
                yield f'{text} Unexpected analysis.'
        elif text == 'Berlin: Die Kinder spielen.':
            if not rs or any(' nominal-topic-frame ' not in r or ' recursive-nom-coord ' in r for r in rs):
                yield f'{text} A colon cannot coordinate its topic with the next subject.'
        elif not rs or any(' homograph-' in r for r in rs):
            yield f'{text} Missing ordinary use or unexpected name.'
