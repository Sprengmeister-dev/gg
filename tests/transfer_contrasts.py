"""Cross lexical fillers with valence and punctuation, independently of news data."""

from itertools import product
from coord_root import SENTENCE_ROOTS


def cases():
    # The embedded clause occupies the content slot. An overt recipient
    # cannot occupy it as an accusative object as well.
    for subject, pair, part, clause in product(
            ('Die Lehrerin hat', 'Wir haben'),
            (('mir', 'mich'), ('dir', 'dich'), ('dem Arzt', 'den Arzt'), ('dem Kind', 'das Kind')),
            ('mitgeteilt', 'ausgerichtet', 'vorgeschrieben', 'angeboten'),
            ('dass Paul kommt', 'dass die Eltern warten')):
        dative, accusative = pair
        yield f'{subject} {dative} {part}, {clause}.', True
        yield f'{subject} {accusative} {part}, {clause}.', False

    # Move the clause as a unit, then vary one property at a time.
    for subject, verbs in product(('Anna', 'der Bruder', 'meine Schwester'),
                                  (('schläft', 'schlafen'), ('liest', 'lesen'))):
        singular, plural = verbs
        initial = subject[0].upper() + subject[1:]
        for verb, sep, valid in [(singular, ',', True), (singular, '', False), (plural, ',', False)]:
            yield f'Auch wenn er {verb}{sep} kommt {subject}.', valid
            yield f'{initial} kommt{sep} auch wenn er {verb}.', valid

    # The lower verb has its own direct object in every example.
    for patient, pair, verb in product(
            ('ihn', 'die Frau', 'den Jungen'),
            (('dem Vater', 'den Vater'), ('dem Lehrer', 'den Lehrer'), ('ihr', 'sie')),
            ('gelingt', 'misslingt')):
        dative, accusative = pair
        yield f'Es {verb} {dative}, {patient} zu finden.', True
        yield f'Es {verb} {accusative}, {patient} zu finden.', False


EXPECTED = dict(cases())
SENTENCES = list(EXPECTED)
assert len(SENTENCES) == 200 and sum(EXPECTED.values()) == 94


def run(parse, ace, image):
    rows = parse(ace, image, SENTENCES, roots=SENTENCE_ROOTS, trees=True)
    for text, analyses in zip(SENTENCES, rows):
        if bool(analyses) != EXPECTED[text]:
            yield f'{text} Expected acceptance {EXPECTED[text]}, got {len(analyses)} readings.'
