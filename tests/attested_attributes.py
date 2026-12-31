"""Closed attributive inventory, including inflection and head agreement."""
from pathlib import Path
import sys

from coord_root import SENTENCE_ROOTS
from questions import linked

sys.path.insert(0, str(Path(__file__).resolve().parents[1]))
from scripts import news_attributes as source

FORMS = {f'Das {stem}e Haus ist groß.': (stem, 'haus') for stem in source.reviewed()}
BAD = [f'Das {stem}en Haus ist groß.' for stem in source.reviewed()]
FORMS.update({
    'Die klimapolitischen Fragen sind wichtig.': ('klimapolitisch', 'frage'),
    'Er kennt den geschiedenen Mann.': ('geschieden', 'mann'),
    'Sie hilft dem geschiedenen Mann.': ('geschieden', 'mann'),
    'Der überhitzte Motor läuft.': ('überhitzt', 'motor'),
    'Ein leerstehendes Haus ist teuer.': ('leerstehend', 'haus'),
})
BAD.extend(['Er kennt den geschiedener Mann.', 'Ein leerstehendem Haus ist teuer.',
            'Der Mann klimapolitisch arbeitet.', 'Er hat eine klimapolitisch Frage.'])
SENTENCES = [*FORMS, *BAD]


def run(parse, ace, image):
    if source.render(source.reviewed()) != source.TARGET.read_text(encoding='utf8'):
        yield 'Stale attributive stem inventory.'
    rows = parse(ace, image, SENTENCES, roots=SENTENCE_ROOTS)
    for text, readings in zip(SENTENCES, rows):
        if text in FORMS:
            stem, head = FORMS[text]
            if not any(linked(r, f'_{stem}_a_rel', 'ARG1', f'_{head}_n_rel') for r in readings):
                yield f'Missing attributive modifier in {text}'
        elif readings:
            yield f'Unexpected adjective form in {text}'
