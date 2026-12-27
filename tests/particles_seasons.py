"""Selected free particles and adjacent-year abbreviations before grouping."""
from coord_root import SENTENCE_ROOTS
from questions import linked

PARTICLES = {
    'Er macht den Mann ausfindig.': '_ausfindig+machen_v_n-a-haben_rel',
    'Die Polizei machte den Mann ausfindig.': '_ausfindig+machen_v_n-a-haben_rel',
    'Er kann den Mann ausfindig machen.': '_ausfindig+machen_v_n-a-haben_rel',
    'Er hat den Mann ausfindig gemacht.': '_ausfindig+machen_v_n-a-haben_rel',
    'Der Mann wird ausfindig gemacht.': '_ausfindig+machen_v_n-a-haben_rel',
}
for spelling in ('infrage', 'in Frage'):
    for pattern, pred in (
        ('Er stellt das {}.', 'stellen_v_n-a-haben'),
        ('Er hat das {} gestellt.', 'stellen_v_n-a-haben'),
        ('Das wurde {} gestellt.', 'stellen_v_n-a-haben'),
        ('Das kommt nicht {}.', 'kommen_v_n-sein'),
        ('Das ist {} gekommen.', 'kommen_v_n-sein'),
        ('Die {} kommende Frau schläft.', 'kommen_v_n-sein'),
        ('Das steht {}.', 'stehen_v_n-haben'),
        ('Das hat {} gestanden.', 'stehen_v_n-haben'),
    ):
        PARTICLES[pattern.format(spelling)] = f'_infrage+{pred}_rel'

YEARS = {f'Die Saison {year}/{(year+1)%100:02} beginnt.': f'{year}/{(year+1)%100:02}'
         for year in (1899, 1900, 1989, 1999, 2000, 2009, 2012, 2023, 2099, 2100)}
YEARS.update({
    'In der Saison 2023/24 spielt er.': '2023/24',
    'Das Schuljahr 2022/23 beginnt.': '2022/23',
    'Der Winter 2023/24 ist kalt.': '2023/24',
    'Die neue Spielzeit 2023/24 beginnt.': '2023/24',
    'Das Geschäftsjahr 2023/24 endet.': '2023/24',
})
KEEP = ['Die Saison 2023/2024 beginnt.', 'Die Saison 2023 beginnt.',
        'Er stellt die Frage.', 'Das ist die Ausgabe 12/23.']
OTHER = ['Die Saison 2023/01 beginnt.', 'Die Saison 2023/25 beginnt.',
         'Die Saison 2023/22 beginnt.', 'Die Saison 1999/99 beginnt.',
         'Die Saison 2023/23 beginnt.', 'Die Saison 23/24 beginnt.',
         'Sie macht ihn Ausfindig.', 'Er stellt das Infrage.']
BAD = ['Er ist ausfindig.', 'Ein ausfindiger Mann schläft.', 'Er schläft ausfindig.',
       'Er sucht ihn ausfindig.', 'Er macht ausfindig.', 'Er macht dem Mann ausfindig.',
       'Er kann den Mann ausfindigmachen.', 'Er stellt das in frage.', 'Er stellt infrage.',
       'Er stellt dem Mann infrage.', 'Er setzt das infrage.', 'Er fragt das infrage.',
       'Das kommt infrage an.', 'Das wird infragegestellt.',
       'Die Saison 2023/24 beginnen.', 'Die saison 2023/24 beginnt.']
SENTENCES = [*PARTICLES, *YEARS, *KEEP, *OTHER, *BAD]


def run(parse, ace, image):
    rows = parse(ace, image, SENTENCES, roots=SENTENCE_ROOTS, trees=True)
    for text, items in zip(SENTENCES, rows):
        if text in OTHER:
            if any('"_ausfindig+' in r or '"_infrage+' in r or
                   any(f'CARG: "{word}"' in r and '"yofc_rel"' in r
                       for word in text.split() if '/' in word) for r in items):
                yield f'{text} Illicit particle or year abbreviation.'
            continue
        if bool(items) != (text not in BAD):
            yield f'{text} Unexpected acceptability.'
        if text in PARTICLES and not any(PARTICLES[text] in r for r in items):
            yield f'{text} Missing lexical predicate.'
        if text in YEARS and not any(
                '"yofc_rel"' in r and f'CARG: "{YEARS[text]}"' in r and ' generic_year ' in r
                and ' generic_number ' not in r for r in items):
            yield f'{text} Missing intact annual period.'
        if text == 'Er macht den Mann ausfindig.' and not any(
                linked(r, PARTICLES[text], 'ARG2', '_mann_n_rel') for r in items):
            yield f'{text} Missing object of the compound predicate.'
