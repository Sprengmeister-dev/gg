"""Number-based words. Check the actual inflection and the numerical value."""
from coord_root import SENTENCE_ROOTS
from questions import linked

DECADES = {}
BAD = []
for value in ('80', '1960', '1990', '2000', '2030'):
    for join in ('-', ' ', ''):
        stem = value + 'er' + (join + 'Jahre' if join else '')
        pred = f'_{value}er-jahre_n_rel'
        for text in (f'Die {stem} waren schön.', f'Er lebte in den {stem}n.',
                     f'Das Ende der {stem} ist bekannt.'):
            DECADES[text] = pred
        BAD.extend([f'Die {stem}n waren schön.', f'Er lebte in den {stem}.',
                    f'Die {stem} war schön.'])
AGE = {
    'Der 18-Jährige kommt.': 18, 'Die 17-Jährige schläft.': 17,
    'Die 17-Jährigen schlafen.': 17, 'Er sieht die 17-Jährige.': 17,
    'Er hilft der 17-Jährigen.': 17, 'Ein 26-Jähriger kommt.': 26,
    'Er hilft einem 34-Jährigen.': 34, 'Er hilft den 17-Jährigen.': 17,
    'Er sieht einen 84-Jährigen.': 84, '18-Jährige kommen.': 18,
}
ATTR = {
    'Eine 18-köpfige Gruppe kommt.': ('18-köpfig', 'gruppe'),
    'Die 3-fache Menge ist groß.': ('3-fach', 'menge'),
    'Das 15-geschossige Haus ist hoch.': ('15-geschossig', 'haus'),
    'Das 2-stöckige Haus ist teuer.': ('2-stöckig', 'haus'),
    'Ein 12-seitiger Brief fehlt.': ('12-seitig', 'brief'),
    'Er sieht einen 3-teiligen Film.': ('3-teilig', 'film'),
    'Die 40-jährige Frau kommt.': ('40-jährig', 'frau'),
}
BAD.extend([
    'Der 17-Jährigen kommt.', 'Er sieht den 17-Jähriger.', 'Eine 17-Jähriger kommt.',
    'Er hilft dem 17-Jährige.', 'Die 17-Jährige schlafen.', 'Er hilft die 17-Jährige.',
    'Die 17-Jährige Frau schläft.', 'Die 17-Jährigen Frauen schlafen.',
    'Die 12-köpfigen Gruppe kommt.', 'Ein 3-teiligen Film fehlt.',
    'Das 2-stöckigen Haus ist teuer.', 'Das 2-phantastische Haus ist teuer.',
    'Die 1990er-jahre waren schön.', 'Die 1990er-Jahre waren schön',
])
# An arbitrary capitalized string can have the independent proper-name
# analysis. It must never give access to the numeric inflectional stems.
LITERAL = ['Die Dekadenjahre waren schön.', 'Der Altersangabeadje schläft.']
BOUNDS = {
    'Mindestens 75-Jährige kommen.': ('mindestens', 75),
    'Die mindestens 75-Jährigen kommen.': ('mindestens', 75),
    'Ein mindestens 20-Jähriger kommt.': ('mindestens', 20),
    'Höchstens 15-Jährige kommen.': ('höchstens', 15),
}
BAD.extend(['Mindestens 75-Jährige kommt.', 'Die mindestens 75-Jährigen kommt.'])
OTHER = ['Mindestens Alte kommen.', 'Ein mindestens junger Mann kommt.', 'Mindestens Männer kommen.']
SENTENCES = [*DECADES, *AGE, *ATTR, *BAD, *LITERAL, *BOUNDS, *OTHER]


def run(parse, ace, image):
    rows = parse(ace, image, SENTENCES, roots=SENTENCE_ROOTS, trees=True)
    for text, readings in zip(SENTENCES, rows):
        if text in BAD:
            if readings:
                yield f'{text} Unexpected analysis.'
        elif text in LITERAL:
            if any('decade-years-lex ' in row or 'age-person-lex ' in row for row in readings):
                yield f'{text} Unlicensed numerical stem.'
        elif text in OTHER:
            if any('_a_age_rel' in row for row in readings):
                yield f'{text} Age bound without a numerical age.'
        elif text in BOUNDS:
            bound, age = BOUNDS[text]
            if not readings or not all(linked(row, f'_{bound}_a_age_rel', 'ARG1', f'_{age}-jährig_n_rel')
                                       for row in readings):
                yield f'{text} Expected an age bound on the person.'
        elif text in ATTR:
            adj, head = ATTR[text]
            if not any(linked(row, f'_{adj}_a_rel', 'ARG1', f'_{head}_n_rel') for row in readings):
                yield f'{text} Missing numerical attribute.'
        else:
            pred = DECADES[text] if text in DECADES else f'_{AGE[text]}-jährig_n_rel'
            if not readings or any(pred not in row or 'generic_name ' in row for row in readings):
                yield f'{text} Expected {pred}.'
