"""Number and case of vehicle abbreviations and feminine LED."""
from coord_root import SENTENCE_ROOTS

VEHICLES = ['Pkw', 'PKW', 'Lkw', 'LKW']
VALID = {template.format(x): x.lower() for x in VEHICLES for template in (
    'Der {} fährt.', 'Die {} fahren.', 'Die {}s fahren.',
    'Er sieht den {}.', 'Er fährt mit einem {}.', 'Er fährt mit zwei {}.',
    'Er fährt mit zwei {}s.', 'Der Preis des {} ist hoch.',
    'Der Preis des {}s ist hoch.', 'Er sieht zwei {}.',
    'Die {}-Fahrer schlafen.')}
VALID.update({s: 'led' for s in ('Die LED leuchtet.', 'Die LEDs leuchten.',
              'Die LED-Lampen sind teuer.', 'Die LED-Leuchten sind gut.')})
INVALID = [template.format(x) for x in VEHICLES for template in (
    'Der {} fahren.', 'Die {} fährt.', 'Das {} fährt.', 'Der {}s fährt.',
    'Ein {}s fährt.', 'Ein {} fahren.', 'Er sieht zwei {}n.',
    'Er sieht den {}s.', 'Er hilft einem {}s.', 'Der {} fährt')]
INVALID += ['Der LED leuchtet.', 'Das LED leuchtet.', 'Die LED leuchten.',
            'Die LEDs leuchtet.', 'Die LEDn leuchten.',
            'Der lkw fährt.', 'Der pkw fährt.', 'Der lKw fährt.', 'Der PkW fährt.']
SENTENCES = [*VALID, *INVALID]


def run(parse, ace, image):
    for text, readings in zip(SENTENCES, parse(ace, image, SENTENCES, roots=SENTENCE_ROOTS, trees=True)):
        if text in INVALID:
            if readings:
                yield f'Case, gender, number or spelling: {text}'
        elif not any(f'_{VALID[text]}_n_rel' in r for r in readings):
            yield f'Missing lexical initialism: {text}'
