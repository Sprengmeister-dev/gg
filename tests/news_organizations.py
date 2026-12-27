"""Inflected institutional classifiers and lexical organization names."""
from coord_root import SENTENCE_ROOTS
from proper_names import named_arguments

MASCULINE = ['FC', 'SC', 'SV', 'FSV', 'TSV', 'VfL', 'VfB']
FEMININE = ['TSG', 'SG', 'DJK']
HEADS, MISMATCH = {}, {}
for short in MASCULINE + FEMININE:
    pred = f'_{short.lower()}_n_rel'
    masculine = short in MASCULINE
    for article in ('Der', 'Die', 'Das'):
        target = HEADS if article == ('Der' if masculine else 'Die') else MISMATCH
        target[f'{article} {short} Berlin gewinnt.'] = pred
    for article in ('den', 'die', 'das'):
        target = HEADS if article == ('den' if masculine else 'die') else MISMATCH
        target[f'Er kennt {article} {short} Berlin.'] = pred
    for article in ('dem', 'der'):
        target = HEADS if article == ('dem' if masculine else 'der') else MISMATCH
        target[f'Er hilft {article} {short} Berlin.'] = pred
    if masculine:
        HEADS[f'Die Mannschaft des {short} Berlin gewinnt.'] = pred
ORGANIZATIONS = [
    'Borussia Dortmund', 'Borussia Mönchengladbach', 'Eintracht Frankfurt',
    'Eintracht Braunschweig', 'Arminia Bielefeld', 'Fortuna Düsseldorf',
    'Fortuna Köln', 'Viktoria Pilsen', 'Schalke 04',
]
CLUBS = {template.format(name): name for name in ORGANIZATIONS
         for template in ('{} gewinnt.', 'Er spielt gegen {}.', 'Er hilft {}.')}
BAD = [f'{name} gewinnen.' for name in ORGANIZATIONS]
BAD.extend(['Das FC Bayern gewinnt.', 'Der FC Bayern gewinnen.',
            'Der SC Freiburg gewinnen.', 'Die FC Bayern gewinnt.',
            'Der VfL Bochum gewinnen.', 'Er hilft den VfB Stuttgart.',
            'Er kennt dem SC Freiburg.', 'Er kennt den SG Berlin.',
            'Er sieht einen Bayer.', 'Das FC Berlin gewinnt.', 'Er spielt gegen borussia Dortmund.',
            'Er spielt gegen Borussia dortmund.', 'Eintracht frankfurt gewinnt.'])
ORDINARY = ['Der FC Bayern gewinnt.', 'Der FC Bayern München gewinnt.',
            'Der 1. FC Köln gewinnt.', 'Der VfB Stuttgart spielt.',
            'Die TSG Hoffenheim gewinnt.', 'Der FC Schalke 04 gewinnt.',
            'Der SC Freiburg spielt gegen den FC Bayern.',
            'Er wohnt in Bayern.', 'Die Bayern gewinnen.', 'Das schöne Bayern ist groß.',
            'Bayerns Hauptstadt ist München.', 'Er ist Bayer.', 'Er sieht den Bayern.',
            'Er sieht einen Bayern.', 'Der ICE kommt.', 'Die ICEs kommen.',
            'Das OLG Berlin entscheidet.', 'Das SG Berlin entscheidet.', 'Die KG wächst.']
SENTENCES = [*HEADS, *MISMATCH, *CLUBS, *BAD, *ORDINARY]


def run(parse, ace, image):
    rows = parse(ace, image, SENTENCES, roots=SENTENCE_ROOTS, trees=True)
    for text, rs in zip(SENTENCES, rows):
        if text in GAMES:
            pred, expected = GAMES[text]
            if any(f'"{pred}"' in r for r in rs) != expected:
                yield f'{text} Expected {pred} to be present: {expected}.'
        elif text in HEADS:
            pred = HEADS[text]
            if not any(f'"{pred}"' in r and ' enge-apposition-rule ' in r for r in rs):
                yield f'{text} Missing institution and name.'
        elif text in MISMATCH:
            if any(f'"{MISMATCH[text]}"' in r for r in rs):
                yield f'{text} Incompatible agreement.'
        elif text in CLUBS:
            if not any(CLUBS[text] in named_arguments(r) for r in rs):
                yield f'{text} Missing complete name.'
        elif text in BAD and rs:
            yield f'{text} Unexpected acceptance.'
        elif text in ORDINARY and not rs:
            yield f'{text} Missing established use.'


def game_cases():
    for word in ('Fußball', 'Handball', 'Volleyball', 'Baseball', 'Basketball',
                 'Schach', 'Skat', 'Hockey', 'Eishockey', 'Badminton',
                 'Tennis', 'Tischtennis', 'Golf'):
        split = word.endswith('ball') or word in ('Schach', 'Skat', 'Golf')
        pred = f'_{word.lower()}_n' + ('_game' if split else '') + '_rel'
        for frame in ('Er spielt {}.', 'Er spielt gegen Peter {}.', '{} ist beliebt.',
                      'Sie spielen heute {}.', 'Er interessiert sich für {}.'):
            yield frame.format(word), (pred, True)
        for frame in ('Er spielt dem {}.', '{} sind beliebt.', 'Er spielt {}en.'):
            yield frame.format(word), (pred, False)
        if word.endswith('ball'):
            plural = word[:-3]+'älle'
            count = '_fußball_n_count_rel' if word == 'Fußball' else f'_{word.lower()}_n_rel'
            yield f'Er sieht zwei {plural}.', (count, True)
            yield f'Er sieht einen {word}.', (count, True)
            yield f'Er sieht zwei {word}.', (pred, False)


GAMES = dict(game_cases())
SENTENCES.extend(GAMES)
