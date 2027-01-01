"""Numbered roads take feminine singular agreement and one article."""
from coord_root import SENTENCE_ROOTS
from proper_names import named_arguments

CLASSES = {'A': 'Autobahn', 'B': 'Bundesstraße', 'BAB': 'Bundesautobahn',
           'E': 'Europastraße', 'L': 'Landesstraße', 'K': 'Kreisstraße'}
ALONE = {template.format(name): name for name in ('A 5', 'B 41', 'A 100', 'B 96a', 'L 31', 'E 60',
                                                 'K 36', 'BAB 8')
         for template in ('Die {} ist gesperrt.', 'Er kennt die {}.',
                          'Er fährt auf der {}.', 'Der Ausbau der {} ist teuer.')}
LABELS = {f'Die {noun} {prefix} 41 ist gesperrt.': f'{prefix} 41' for prefix, noun in CLASSES.items()}
BAD = [
    'Der A 5 ist gesperrt.', 'Das A 5 ist gesperrt.', 'Die A 5 sind gesperrt.',
    'Er fährt auf dem B 41.', 'Er kennt den B 41.', 'Die a 5 ist gesperrt.',
    'Die A 00 ist gesperrt.', 'Die A 004 ist gesperrt.', 'Die B 0 ist gesperrt.',
    'Die X 42 ist gesperrt.', 'Die A, 5 ist gesperrt.', 'Die A 5 ist gesperrt',
    'Die Autobahn B 41 ist gesperrt.', 'Die Bundesstraße A 5 ist gesperrt.',
    'Die Frau A 5 ist gesperrt.', 'Die A 5 6 ist gesperrt.',
    'Er kennt A 5.', 'Er fährt auf B 41.',
]
KEEP = ['Er kennt Kapitel zwei.', 'Er liest das Kapitel zwei.',
        'Die Autobahn ist gesperrt.', 'Die A5 ist gesperrt.', 'Er fährt auf der B41.',
        'Der neue Golf 5 ist da.', 'Er kennt die Autobahn.', 'Das Haus ist groß.']
SENTENCES = [*ALONE, *LABELS, *BAD, *KEEP]


def run(parse, ace, image):
    rows = parse(ace, image, SENTENCES, roots=SENTENCE_ROOTS, trees=True)
    for text, readings in zip(SENTENCES, rows):
        if text in BAD:
            if readings:
                yield f'Unexpected number or agreement: {text}'
        elif text in KEEP:
            if not readings or any(' generic_road_' in r for r in readings):
                yield f'Check existing name or number: {text}'
        else:
            name = ALONE.get(text) or LABELS[text]
            sign = ' generic_road_ref ' if text in ALONE else ' generic_road_label '
            if not any(sign in r and name in named_arguments(r)
                       and (text in ALONE or ' enge-apposition-rule ' in r) for r in readings):
                yield f'Check road name and determiner: {text}'
