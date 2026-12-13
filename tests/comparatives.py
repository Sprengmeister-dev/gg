"""Local degree standards, case, punctuation and semantic identity."""
from itertools import product

from questions import linked

TARGET = 'Er lief schneller als der Mann.'
UNIQUE = (
    TARGET, 'Er läuft schneller als der Mann.', 'Sie lief schneller als der Mann.',
    'Er lief schneller als ich.', 'Er lief schneller als du.', 'Er lief schneller als wir.',
    'Er lief schneller als der alte Mann.', 'Er lief schneller als seine Schwester.',
    'Er lief schneller als der Mann und die Frau.', 'Schneller als der Mann lief er.',
    'Er ist schneller als der Mann.', 'Er ist größer als ich.', 'Sie ist älter als er.',
    'Er läuft besser als ich.', 'Er schlief länger als ich.', 'Sie lief langsamer als er.',
    'Er kam früher als der Mann.', 'Man lief schneller als der Mann.',
    'Der Handel wächst weiterhin schneller als die Produktion.',
)
# These environments independently permit several derivations.
OTHER = ('Ich glaube, dass er schneller als der Mann lief.',
         'Er ist schneller als der Mann gelaufen.', 'Er lief schneller als Peter.',
         'Er ist viel schneller als ich.')
CONTROLS = {
    'Er lief schneller.': 'comp_rel', 'Er lief schnell.': '_schnell_a_rel',
    'Er arbeitet als Lehrer.': 'als-contr-mod', 'Er liebt sie sehr.': '_sehr_a_rel',
    'Er ist sehr schnell.': '_sehr_a_rel', 'Er ist sehr müde.': '_sehr_a_rel',
    'Er lief schneller, als der Mann lief.': 'als_subord',
    'Er lief schneller, als man dachte.': 'als_subord',
}
NEGATIVE = (
    'Er lief schneller als.', 'Er lief schneller als als der Mann.',
    'Er lief schneller als der Mann als der Hund.', 'Er lief schneller, als der Mann.',
    'Er lief schneller als der Mann lief.', 'Er lief schneller als der mann.',
    'Er lief schneller wie der Mann.', 'Er lief schneller als man.',
    'Er ist sehr schneller als ich.', 'Er ist sehr schneller.',
    'Er lief schneller als des Mannes.', 'Er lief am schnellsten als der Mann.',
)
PLAIN = 'heute gerne schnell langsam oft alt gut gern sehr groß klein leider gerade nie wieder früh ganz spät lange bald hoch schön kurz wirklich immer'.split()
DEGREES = 'schneller langsamer öfter älter besser größer kleiner früher länger später höher schöner kürzer'.split()
MATRIX = tuple(f'Er {verb} {modifier} als {np}.'
               for forms, standards in [(PLAIN, ('der Mann', 'ich', 'du', 'die Frau')),
                                        (DEGREES, ('den Mann', 'dem Mann', 'ihn', 'ihm', 'mich', 'mir'))]
               for verb, modifier, np in product(('lief', 'ist'), forms, standards))
# A quantity comparison can be grammatical. Its participle must never
# supply the degree, even if another construction is added later.
QUANTITY = 'Er hat mehr Computer verkauft als der Mann.'
SENTENCES = UNIQUE + OTHER + tuple(CONTROLS) + NEGATIVE + MATRIX + (QUANTITY,)


def check(rows):
    results = dict(zip(SENTENCES, rows))
    for text in UNIQUE + OTHER:
        readings = results[text]
        selected = [r for r in readings if ' comparative-standard ' in r]
        if not selected or (text in UNIQUE and len(readings) != 1):
            yield f'{text} Found {len(selected)} local comparisons in {len(readings)} readings.'
        for row in selected:
            if (row.count('"comp_rel"') != 1 or row.count('_als_p_sel_rel<') != 1
                    or ' ax-comp_infl_rule ' not in row or ' als_sprep-kokom ' not in row
                    or not linked(row, '_als_p_sel_rel', 'ARG1', 'comp_rel')):
                yield f'{text} Missing or duplicated degree predicate or selected marker.'
    for row in results[TARGET]:
        for source, role, target in [
            ('_schnell_a_rel', 'ARG1', '_laufen_v_n-sein_rel'),
            ('comp_rel', 'ARG1', '_schnell_a_rel'),
            ('comp_rel', 'ARG2', '_mann_n_rel'),
            ('_als_p_sel_rel', 'ARG2', '_mann_n_rel'),
            ('_laufen_v_n-sein_rel', 'ARG1', '_pron_n_ppro_rel'),
        ]:
            if not linked(row, source, role, target):
                yield f'{TARGET} Lost link {source}.{role} to {target}.'
    for text, marker in CONTROLS.items():
        if not any(marker in r for r in results[text]) or any(
                ' comparative-standard ' in r for r in results[text]):
            yield f'{text} Check existing reading and local comparison leakage.'
    for text in NEGATIVE + MATRIX:
        if results[text]:
            yield f'{text} Unexpected analysis.'
    if any(' comparative-standard ' in r for r in results[QUANTITY]):
        yield f'{QUANTITY} Spurious participial comparison.'
