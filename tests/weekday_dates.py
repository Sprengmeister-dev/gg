"""Appositive dates inside a PP with a fused definite article."""
import re
from coord_root import SENTENCE_ROOTS
from pnc import quantified
from questions import linked

WEEK = ['Montag', 'Dienstag', 'Mittwoch', 'Donnerstag', 'Freitag', 'Samstag', 'Sonntag', 'Sonnabend']
MONTHS = dict(zip('Januar Februar März April Mai Juni Juli August September Oktober November Dezember'.split(),
                  (31, 29, 31, 30, 31, 30, 31, 31, 30, 31, 30, 31)))
DATES = {f'Er kommt am {day} (28. Juni).': 'weekday-date' for day in WEEK}
for name, last in MONTHS.items():
    DATES[f'Am Mittwoch ({last}. {name}) kommt er.'] = 'weekday-date'
DATES.update({
    'Am Mittwoch, 28. Juni, kommt er.': 'weekday-date-comma',
    'Er kommt am Mittwoch, 28. Juni.': 'weekday-date-comma',
    'Am Mittwoch, 28. Juni 2023, kommt er.': 'weekday-date-comma',
    'Er kommt am Donnerstag (29. Februar 2024).': 'weekday-date',
})
POSITIVE = [
    'Er kommt am Mittwoch (28. Juni) nach Hause.', 'Er kommt am Mittwoch (28. Juni 2023).',
    'Er kommt am Mittwochabend (2. Mai).', 'Er kommt am Mittwoch (28. Juni) um 12 Uhr.',
    'Er kommt am Mittwoch (28. Juni) und am Freitag (30. Juni).',
    'Er kommt am Mittwoch (28. Juni) oder am Donnerstag (29. Juni).',
    'Das Spiel am Mittwoch (28. Juni) ist schön.',
]
CONTROLS = [
    'Er kommt am Mittwoch.', 'Er kommt am 28. Juni.', 'Er kommt am 28. Juni 2023.',
    'Er kommt bis Mittwoch (28. Juni).', 'Er kommt am Mittwoch (dem 28. Juni).',
    'Er kommt am Mittwoch, dem 28. Juni.', 'Er kommt am Mittwoch, den 28. Juni.',
    'Die 32. Sitzung beginnt.', *[f'Er sieht den {n}. Mann.' for n in range(29, 33)],
]
# Independent attachments (e.g. an asyndetic coordination of two
# adjuncts) can still mask bad punctuation. Test the construction too.
OTHER = [
    'Er kommt am Mittwoch 28. Juni.', 'Am Mittwoch 28. Juni kommt er.',
    'Er kommt am Mittwoch, 28. Juni nach Hause.', 'Er ist am Montag, 1. Januar hier.',
    'Am Montag, 1. Januar ist er hier.',
]
NEGATIVE = [
    'Er kommt am Mittwoch (31. Juni 2023).', 'Er kommt am Mittwoch (32. Mai 2023).',
    'Er ist am Montag, 31. Juni, hier.', 'Er ist am Montag, 32. März, hier.',
    'Er kommt am Mittwoch (1. Mai) (1. Mai).',
    *[f'Am Mittwoch ({last + 1}. {name}) kommt er.' for name, last in MONTHS.items()],
    'Er kommt am Mittwoch (0. Juni).', 'Er kommt am Mittwoch (100. Mai).',
    'Er kommt am Mittwoch (28. Juni.', 'Er kommt am Mittwoch 28. Juni).',
    'Er kommt am Mittwoch (1 Mai).', 'Er kommt am Mittwoch (1. mai).',
    'Er kommt am mittwoch (1. Mai).', 'Er kommt am Mittwoch (1. Mai) (2. Mai).',
    'Er kommt am Mittwoch (Juni).', 'Er kommt am Mittwoch (nächsten Juni).',
    'Er kommt am Mittwoch (1. Mai] nach Hause.',
]
SENTENCES = [*DATES, *POSITIVE, *CONTROLS, *NEGATIVE, *OTHER]


def bound(row):
    return (linked(row, '_an_p_loc_rel', 'ARG2', 'dofw_rel')
            and linked(row, 'appos_rel', 'ARG1', 'dofw_rel')
            and linked(row, 'appos_rel', 'ARG2', 'mofy_rel')
            and linked(row, 'ord_rel', 'ARG1', 'mofy_rel')
            and quantified(row, 'mofy_rel')
            and '--MONTH-DAYS' not in row)


def run(parse, ace, image):
    rows = parse(ace, image, SENTENCES, roots=SENTENCE_ROOTS, trees=True)
    for text, readings in zip(SENTENCES, rows):
        if text not in OTHER and bool(readings) != (text not in NEGATIVE):
            yield f'{text} Wrong calendar range, spelling or punctuation.'
        if text in DATES:
            matches = [r for r in readings if f' {DATES[text]} ' in r]
            if len(matches) != 1 or not bound(matches[0]):
                yield f'{text} Missing, duplicated or unbound appositive date.'
        if text in POSITIVE and not any(' weekday-date ' in r for r in readings):
            yield f'{text} Expected an appositive attached to the weekday.'
        if text in DATES and '202' in text and any('yofc_rel' not in r or 'numbered-noun-rule-1' in r for r in matches):
            yield f'{text} Year lost or interpreted as an arbitrary identifier.'
        if text in CONTROLS + OTHER and any(re.search(r' weekday-date(?:-comma)? ', r) for r in readings):
            yield f'{text} Unintended appositive analysis.'
