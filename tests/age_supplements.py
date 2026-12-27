"""Parenthesized numbers are properties of the appropriate person."""
import re

POSITIVE = {
    'Peter (34) schläft.': [('Peter', '34')],
    'Der Mann (34) schläft.': [('_mann_n_rel', '34')],
    'Der Mann (100) schläft.': [('_mann_n_rel', '100')],
    'Die Frau (25) kommt.': [('_frau_n_rel', '25')],
    'Anna Müller (39) spricht.': [('Müller', '39')],
    'Das Kind (7) spielt.': [('_kind_n_rel', '7')],
    'Er sieht Peter (34).': [('Peter', '34')],
    'Er sieht den Mann (34).': [('_mann_n_rel', '34')],
    'Ich helfe der Frau (35).': [('_frau_n_rel', '35')],
    'Peter (7) und Anna (8) schlafen.': [('Peter', '7'), ('Anna', '8')],
    'Peter (34) liebt Maria (27).': [('Peter', '34'), ('Maria', '27')],
    'Die Frau (32) liebt den Mann (34).': [('_frau_n_rel', '32'), ('_mann_n_rel', '34')],
}
NEGATIVE = [
    'Der Mann (34 schläft.', 'Der Mann 34) schläft.', 'Er sieht Peter 34).',
    'Er sieht Peter (34.', 'Der Mann (34) (35) schläft.', 'Der Mann (34) schlafen.',
    'Der Mann (34) schläft', 'Er sieht Peter (34)', 'Er sieht dem Mann (34).',
    'Ich helfe den Mann (34).',
]
CONTROL = ['Der Mann schläft.', 'Der Mann 34 schläft.', 'Er kommt 2023.', 'Die Ministerin (SPD) kommt.']
SENTENCES = [*POSITIVE, *NEGATIVE, *CONTROL]


def associated(row, person, years):
    if person.startswith('_'):
        expr = fr'"{person}"<[^>]+> LBL: (h\d+) ARG0: (x\d+)'
    else:
        expr = fr'named_rel<[^>]+> LBL: (h\d+) CARG: "{person}" ARG0: (x\d+)'
    head = re.search(expr, row)
    return head and re.search(fr'"parenthetic_number_rel"<\d+:\d+> LBL: {head[1]} '
                              fr'CARG: "{years}" ARG1: {head[2]} ', row)


def check(rows):
    for text, readings in zip(SENTENCES, rows):
        if text in NEGATIVE:
            if readings:
                yield f'{text} Unlicensed parenthesis.'
            continue
        if not readings:
            yield f'{text} No reading.'
        expected = POSITIVE.get(text, [])
        for row in readings:
            if (row.count('"parenthetic_number_rel"') != len(expected)
                    or not all(associated(row, *pair) for pair in expected)):
                yield f'{text} Wrong value or referent.'
