"""Inflection, predication, umlaut and agreement in lexical N+A compounds."""
from pathlib import Path
import sys
from coord_root import SENTENCE_ROOTS

sys.path.insert(0, str(Path(__file__).resolve().parents[1]))
from scripts import compound_properties as source

TARGETS = {
    'Der formstärkste Mann schläft.': 'formstark',
    'Der Mann ist formstärker als die Frau.': 'formstark',
    'Der laufstärkste Mann schläft.': 'laufstark',
    'Der Mann ist laufstärker.': 'laufstark',
    'Die verkehrsreichste Straße ist lang.': 'verkehrsreich',
    'Der verkehrsärmste Mann schläft.': 'verkehrsarm',
    'Der formschwächste Mann schläft.': 'formschwach',
    'Der finanzstärkste Verein gewinnt.': 'finanzstark',
}
BAD = ['Der formstarkste Mann schläft.', 'Der formstärkeste Mann schläft.',
       'Die verkehrsarmste Straße ist lang.', 'Er ist formstarker als sie.',
       'Der finanzstarkste Verein gewinnt.', 'Er ist formschwacher als sie.']
for lemma in source.inventory():
    TARGETS[f'Das {lemma}e Haus ist groß.'] = lemma
    TARGETS[f'Das Haus ist {lemma}.'] = lemma
    BAD.append(f'Das {lemma}en Haus ist groß.')
    BAD.append(f'Das Haus ist {lemma}e.')
SENTENCES = [*TARGETS, *BAD]


def run(parse, ace, image):
    if source.render() != source.OUTPUT.read_text(encoding='utf8'):
        yield 'Stale compound property lexicon.'
    rows = parse(ace, image, SENTENCES, roots=SENTENCE_ROOTS)
    for text, analyses in zip(SENTENCES, rows):
        if text in TARGETS:
            if not any(f'_{TARGETS[text]}_a_rel' in row for row in analyses):
                yield f'Missing property: {text}'
        elif analyses:
            yield f'Unexpected inflection: {text}'
