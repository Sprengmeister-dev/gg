"""Geographical names and nominal homonyms including the inflected right boundary."""
from pathlib import Path
import re

from coord_root import SENTENCE_ROOTS
from proper_names import named_arguments
from questions import linked


PLACES = ['Ribnitz-Damgarten', 'Efringen-Kirchen', 'Bernkastel-Kues', 'Höhr-Grenzhausen',
          'Schutzbach', 'Eisenstadt', 'Schattendorf', 'Schneeberg', 'Bergheim', 'Spielfeld', 'Goldau',
          'New York', 'New York City', 'New Jersey', 'New Orleans', 'Los Angeles',
          'San Francisco', 'Las Vegas', 'Abu Dhabi', 'Bad Nauheim', 'Bad Tölz',
          'Bad Vilbel', 'Bad Oeynhausen', 'Bad Homburg', 'Bad Reichenhall',
          'Bad Kissingen', 'Bad Essen', 'Frankfurt am Main', 'Sankt Gallen',
          'Neustadt an der Weinstraße', 'Weil am Rhein', 'São Paulo', 'San Luis Potosí']
PLACES.extend(('Dessau-Roßlau', 'Hamburg-Rahlstedt', 'Berlin-Mitte',
               'Graz-Jakomini', 'Lübeck-Travemünde'))
GOOD = {f'Er lebt in {name}.': (name, '_in_p_loc_rel', 'ARG2') for name in PLACES}
GOOD.update({
    'New Yorks Straßen sind lang.': ('New York', 'poss_rel', 'ARG2'),
    'Die Straßen New Yorks sind lang.': ('New York', 'poss_rel', 'ARG2'),
    'Er kennt New York.': ('New York', '_kennen_v_n-a-haben_rel', 'ARG2'),
})
BAD = ['Er lebt in schneeberg.', 'Er lebt in schattendorf.', 'Eisenstadt fehlen.',
       'Schattendorf fehlen.', 'Er lebt in New york.', 'Er lebt in new York.', 'Er lebt in new york.',
       'Er lebt in los Angeles.', 'Er lebt in Los angeles.', 'Er lebt in Bad Berlin.',
       'Er lebt in Bad Haus.', 'Er lebt in Bad.', 'Er lebt in Bad, Nauheim.',
       'Er lebt in Bad nauheim.', 'Er lebt in bad Nauheim.', 'Er lebt in New München.',
       'New York sind schön.', 'Er lebt in Bad überkingen.', 'Er lebt in Los ángeles.']
KEEP = ['Er kennt Frau Schutzbach.', 'Er lebt in mir.', 'Er lebt in ihr.',
        'Er ist in Peter verliebt.', 'Er sieht den Schneeberg.', 'Er kennt das Spielfeld.', 'Er kennt drei Schattendörfer.',
        'Er lebt im Bad.', 'Er kennt das Bad.', 'Er wohnt in der Schweiz.',
        'Er lebt in Wien.', 'Er fliegt nach New York.', 'New York ist schön.']
OTHER = ['Er lebt in Hamburg- Rahlstedt.', 'Er lebt in Hamburg-rahlstedt.',
         'Er lebt in Berlin-Rahlstedt.', 'Er lebt in Dessau-Mitte.',
         'Er lebt in Ribnitz- Damgarten.', 'Er lebt in Ribnitz-damgarten.', 'Er lebt in ribnitz-Damgarten.',
         'Er lebt in Ribnitz Damgarten.', 'Er lebt in Ribnitz, Damgarten.',
         'Er lebt in New, York.', 'Er lebt in San Berlin.', 'Er lebt in Las München.']
SENTENCES = [*GOOD, *BAD, *KEEP, *OTHER]


def run(parse, ace, image):
    rows = parse(ace, image, SENTENCES, roots=SENTENCE_ROOTS, trees=True)
    for text, items in zip(SENTENCES, rows):
        if text in OTHER:
            if any(' city-name-' in r for r in items):
                yield f'{text} Invented a lexical city.'
            continue
        if bool(items) != (text not in BAD):
            yield f'{text} Unexpected acceptability.'
        if text == 'Er sieht den Schneeberg.' and not any(
                'compound_rel' in r and '_schnee_n_rel' in r and '_berg_n_rel' in r
                and 'Schneeberg' not in named_arguments(r) for r in items):
            yield f'{text} Missing ordinary compound.'
        if text in GOOD:
            name, pred, role = GOOD[text]
            matches = [r for r in items if name in named_arguments(r)
                       and linked(r, pred, role, 'named_rel')]
            if len(matches) != 1:
                yield f'{text} Expected one {role} with the city name, got {len(matches)}.'
            if any('_in_p_dir_rel' in r and name in named_arguments(r) for r in items):
                yield f'{text} Incorrect directional reading of residence.'


def inventory(parse, ace, image):
    """Also exercise accented noninitial components with Unicode-aware ACE."""
    source = Path(__file__).resolve().parents[1] / 'multiword-places.tdl'
    names = re.findall(r'KEYTAG "([^"]+)"', source.read_text(encoding='utf8'))
    if not names or len(set(names)) != len(names):
        yield 'Empty or duplicate city inventory.'
    for i in range(0, len(names), 100):
        batch = names[i:i+100]
        rows = parse(ace, image, [f'Er lebt in {n}.' for n in batch], roots=SENTENCE_ROOTS)
        for name, items in zip(batch, rows):
            matches = [r for r in items if name in named_arguments(r)
                       and linked(r, '_in_p_loc_rel', 'ARG2', 'named_rel')]
            if len(matches) != 1:
                yield f'{name} Expected one locative with that exact name, got {len(matches)}.'
