"""Check distinct evidence for the two parts of a person's name."""
from coord_root import SENTENCE_ROOTS
from news_combinations import person

PAIRS = {
    ('Christin', 'Klingbiel'): 'registered-first-name',
    ('Matt', 'Gaetz'): 'registered-first-name',
    ('Sanna', 'Marin'): 'registered-bound-family',
    ('Jodie', 'Gehle'): 'registered-bound-family',
    ('Nico', 'Weinmann'): 'given-bound-family',
    ('Katja', 'Mast'): 'given-bound-family',
    ('Claudius', 'Moor'): 'given-bound-family',
    ('Kurt', 'Weinberg'): 'given-bound-family',
    ('Ina', 'Weinmann'): 'given-bound-family',
}
GOOD = {}
BAD = []
for (first, last), rule in PAIRS.items():
    name = f'{first} {last}'
    for template, verb in (('{} schläft.', 'schlafen'), ('Er sieht {}.', 'sehen'),
                           ('Er hilft {}.', 'helfen')):
        GOOD[template.format(name)] = (first, last, rule, verb)
    BAD.extend([name + ' schlafen.', f'Er sieht {first} {last.lower()}.',
                f'Er sieht {first.lower()} {last}.'])
BAD.extend(['Ken Tisch schläft.', 'Matt Berlin schläft.',
            'Sanna Mast schläft.', 'Jodie Buch schläft.', 'Jodie Tisch schläft.',
            'Christin, Klingbiel schläft.', 'Matt Gaetz und Sanna Marin schläft.'])
BAD.remove('Er sieht matt Gaetz.')
OTHER = {'Er sieht matt Gaetz.': '_matt_a_rel', 'Roman 2026 schläft.': ' numbered-noun-rule-1 '}
CONTROL = ['Der Roman ist gut.', 'Der Mast ist hoch.', 'Der Mann steht im Moor.',
           'Der Weinberg ist schön.']
GROUP = 'Matt Gaetz und Sanna Marin schlafen.'
SENTENCES = [*GOOD, *BAD, *OTHER, *CONTROL, GROUP]


def run(parse, ace, image):
    rows = parse(ace, image, SENTENCES, trees=True, roots=SENTENCE_ROOTS)
    for text, rs in zip(SENTENCES, rows):
        if text in GOOD:
            first, last, rule, verb = GOOD[text]
            if sum(f' {rule} ' in r and person(r, first, last, verb) for r in rs) != 1:
                yield f'{text} Expected one {rule} with both name components and a shared referent.'
        elif text in BAD:
            if rs:
                yield f'{text} Unlicensed name or agreement.'
        elif text in OTHER:
            if not rs or any(OTHER[text] not in r or ' registered-first-name ' in r for r in rs):
                yield f'{text} Unexpected loss or reanalysis of a non-name reading.'
        elif text in CONTROL:
            if not rs or any(' homograph-' in r or ' registered-bound-family ' in r for r in rs):
                yield f'{text} Lost ordinary use or added a person.'
        elif not any(' registered-first-name ' in r and ' registered-bound-family ' in r for r in rs):
            yield f'{text} Missing coordination of two people.'
