"""Check auxiliary selection at the lexical reading, including homographs."""
from pathlib import Path

from coord_root import SENTENCE_ROOTS


TARGETS = {}
OPPOSITE = {}
for line in Path(__file__).with_suffix('.tsv').read_text(encoding='utf8').splitlines():
    predicate, text = line.split('\t')
    opposite = text.replace(' ist ', ' hat ').replace(' sind ', ' haben ')
    assert opposite != text and text not in TARGETS and predicate.endswith('-sein_rel')
    TARGETS[text] = predicate
    OPPOSITE[opposite] = predicate.removesuffix('-sein_rel')

# Some contrasts have other lexical readings (gelangt from langen, e.g.
# in die Tasche langen). These must never use the tested predicate with haben.
REJECT = {
    'Er hat an mir vorbeigegangen.', 'Er hat dem Mann gefolgt.',
    'Er hat der Frage nachgegangen.', 'Er hat der Aufgabe nachgekommen.',
    'Die Preise haben gestiegen.', 'Er hat dem Mann hinterhergelaufen.',
    'Er hat bei ihr untergekommen.', 'Er hat vor der Gefahr zurückgeschreckt.',
    'Er hat auf die Frage eingegangen.', 'Er hat zurückgetreten.',
    'Er ist in den Verein eingetreten worden.', 'Die Kinder haben zusammengekommen.',
    'Er ist den Mann gefolgt.', 'Er ist mich nachgekommen.',
    'Er ist den Mann hinterhergelaufen.',
}
KEEP = {
    'Es hat geeilt.', 'Er hat in die Tasche gelangt.', 'Es hat gelangt.',
    'Sie hat das Kind geweckt.', 'Er hat das Auto gefahren.', 'Er hat die Frage gestellt.',
    'Dem Antrag wurde gefolgt.', 'Ich weiß, dass er dem Mann gefolgt ist.',
    'Die Sonne ist aufgegangen.', 'Er hat die Tür geöffnet.', 'Der Preis steigt.',
    'Die gestiegenen Preise sind hoch.', 'Er ist der Frage nachgegangen.',
    'Er schreckte vor der Gefahr zurück.', 'Er schreckt vor der Gefahr zurück.',
}
SENTENCES = list(dict.fromkeys([*TARGETS, *OPPOSITE, *sorted(REJECT | KEEP)]))


def run(parse, ace, image):
    rows = parse(ace, image, SENTENCES, roots=SENTENCE_ROOTS, trees=True)
    for text, items in zip(SENTENCES, rows):
        if text in TARGETS and not any(TARGETS[text] in row and ' sein-aux-gen ' in row
                                       for row in items):
            yield f'{text} Missing perfect with {TARGETS[text]}.'
        if text in OPPOSITE:
            stem = OPPOSITE[text]
            if any(stem + '-haben_rel' in row or
                   (stem + '-sein_rel' in row and ' haben-aux-gen ' in row) for row in items):
                yield f'{text} Incorrect auxiliary for {stem}.'
        if (text in REJECT and items) or (text in KEEP and not items):
            yield f'{text} Unexpected acceptance or loss.'
