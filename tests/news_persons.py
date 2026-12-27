"""Stress bound first names, without rejecting homonymous possessives."""
from pathlib import Path

from coord_root import SENTENCE_ROOTS

NAMES = (Path(__file__).resolve().parents[1] / 'scripts/news_given_names.txt').read_text(
    encoding='utf8').split()
FAMILY = 'Radeligx'
PAIRS = {f'{n} {FAMILY} schläft.': n for n in NAMES}
PLURAL = {f'{n} {FAMILY} schlafen.' for n in NAMES}
HOMOGRAPHS = {f'{n} Tisch schläft.' for n in NAMES}
CONTROLS = {
    'Marios Tisch ist groß.': 'np-to-det',
    'Giannis Tisch ist groß.': 'np-to-det',
    'Jodie Kelley schläft.': 'registered-first-name',
    'Gigi Birofio schläft.': 'registered-first-name',
    'Sadio Mane und Anna Müller schlafen.': 'coord',
    'Trainer Sadio Mane schläft.': 'titel-name-rule',
    'Er kennt Viviane Raddatz.': 'registered-first-name',
    'Vital Heynen schläft.': 'personal-name-after-guess',
    'Er kennt Vital Heynen.': 'personal-name-after-guess',
    'Die Frau ist vital.': '_vital_a_rel',
}
BAD = ['Jodie Kelley schlafen.', 'Gigi Birofio schlafen.', 'Trainer Sadio Mane schlafen.',
       'Sadio Mane und Anna Müller schläft.', 'Wolodymyr Tisch schläft.',
       'Er ist Vital.', 'Sadio radeligx schläft.', 'Er kennt sadio Radeligx.']
# Each ACE batch must contain a positive control. Whole negative
# batches otherwise have the same return code as a parser failure.
SENTENCES = [s for name in NAMES for s in (
    f'{name} {FAMILY} schläft.', f'{name} {FAMILY} schlafen.', f'{name} Tisch schläft.')]
SENTENCES.extend([*CONTROLS, *BAD])


def run(parse, ace, image):
    for start in range(0, len(SENTENCES), 100):
        batch = SENTENCES[start:start + 100]
        rows = parse(ace, image, batch, roots=SENTENCE_ROOTS, trees=True)
        if len(rows) != len(batch):
            raise ValueError('Incomplete first-name test')
        for text, readings in zip(batch, rows):
            if text in PAIRS:
                if not any(' registered-first-name ' in r and
                           f'CARG: "{PAIRS[text]}"' in r and f'CARG: "{FAMILY}"' in r
                           for r in readings):
                    yield f'{text} Missing first name or family name.'
            elif text in PLURAL:
                # A homonymous possessive refers to a separate subject.
                # The number restriction belongs to the name construction.
                if any(' registered-first-name ' in r for r in readings):
                    yield f'{text} Single person licensed a plural verb.'
            elif text in HOMOGRAPHS:
                if any(' registered-first-name ' in r for r in readings):
                    yield f'{text} Common noun misread as a family name.'
            elif text in CONTROLS:
                if not any(CONTROLS[text] in r for r in readings):
                    yield f'{text} Missing {CONTROLS[text]}.'
            elif readings:
                yield f'{text} Unexpected reading.'
