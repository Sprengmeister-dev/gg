"""Separable finite verbs, obligatory objects and non-finite word forms."""
from pathlib import Path

from coord_root import SENTENCE_ROOTS
from questions import linked


FORMS = {}
for row in Path(__file__).with_suffix('.tsv').read_text(encoding='utf8').splitlines():
    pred, present, past, perfect, final = row.split('\t')
    for text in (present, past, perfect, final):
        if text in FORMS:
            raise ValueError(f'Duplicate particle probe {text}')
        FORMS[text] = pred

ROLES = {
    'Er steht dem Mann nahe.': '_mann_n_rel',
    'Er steht der Frau bei.': '_frau_n_rel',
    'Er hat dem Mann nahegestanden.': '_mann_n_rel',
    'Er hat dem Mann gegenübergestanden.': '_mann_n_rel',
    'Er hat das Spiel mitverfolgt.': '_spiel_n_rel',
    'Er hat das Buch fertiggeschrieben.': '_buch_n_rel',
    'Er hat den Mann wiedergesehen.': '_mann_n_rel',
}

# Some complements can instead be adjuncts of an independent base verb.
EXCLUDE = {
    'Er steht den Mann nahe.': '_nahe+stehen_v_',
    'Er steht den Mann bei.': '_bei+stehen_v_',
    'Er hält den Mann stand.': '_stand+halten_v_',
    'Er hat den Mann nahegestanden.': '_nahe+stehen_v_',
    'Er hat dem Mann wiedergesehen.': '_wieder+sehen_v_',
    'Er würdigt dem Mann herab.': '_herab+würdigen_v_',
    'Er hat dem Mann herabgewürdigt.': '_herab+würdigen_v_',
    'Er hat dem Mann beigestanden.': '_nahe+stehen_v_',
}
BAD = [
    'Er hat das Geld verbratet.', 'Er hat das Fleisch gebratet.',
    'Er hat das Fleisch bgeraten.', 'Er hat das Fleisch angebgeraten.',
    'Er hat das Geld geverbraten.', 'Er hat das Geld verbgeraten.',
    'Er hat das Geld verbriet.',
    'Er hat dem Mann genahegestanden.', 'Er hat dem Mann beisteht.',
    'Er hat das Spiel mitgeverfolgt.', 'Er hat das Projekt gegengefinanziert.',
    'Er hat dem Druck gestandhalten.', 'Er hat dem Druck standgehält.',
    'Er hat das Hotel wiedergeeröffnet.', 'Er hat den Schmerz nachgeempfunden.',
    'Er hat den Mann herabgewürdigen.', 'Er ist dem Druck standgehalten.',
    'Ich weiß, dass er dem Mann nahe steht nahe.',
]
SENTENCES = [*FORMS, *EXCLUDE, *BAD]


def run(parse, ace, image):
    rows = parse(ace, image, SENTENCES, roots=SENTENCE_ROOTS, trees=True)
    if len(rows) != len(SENTENCES):
        raise ValueError('Incomplete verb paradigm test')
    for text, readings in zip(SENTENCES, rows):
        if text in FORMS:
            pred = FORMS[text]
            if not any(pred in r and (text not in ROLES or
                       linked(r, pred, 'ARG2', ROLES[text])) for r in readings):
                yield f'Missing {pred} or object in {text}'
        elif text in EXCLUDE:
            if any(EXCLUDE[text] in r for r in readings):
                yield f'Unexpected argument or particle in {text}'
        elif readings:
            yield f'Unexpected form in {text}'
