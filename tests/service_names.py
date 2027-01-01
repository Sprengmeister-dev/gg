"""Disambiguate a brand and a product. Retain exact internal case and +."""
from coord_root import SENTENCE_ROOTS
from proper_names import named_arguments

BRANDS = {sentence: name for name in ('Boeing', 'Netflix', 'Tesla', 'Suzuki', 'Prada', 'Signa')
          for sentence in (f'{name} wächst.', f'Er arbeitet bei {name}.')}
SERVICES = {f'Er kennt {name}.': name for name in (
    'Netflix', 'Instagram', 'WhatsApp', 'Disney+', 'Apple TV+', 'RTL+', 'Telegram', 'Disney Plus')}
PRODUCT = 'Die Boeing fliegt.'
BAD = [
    'Boeing wachsen.', 'Er kennt disney+.', 'Er kennt Apple tv+.', 'Er kennt rtl+.',
    'Er kennt whatsapp.', 'Er kennt WHATSAPP.', 'Er kennt Whatsapp.',
    'Er kennt Scheinprodukt+.', 'Er kennt XYZQ+.', 'Er kennt Disney++.',
    'Er kennt Disney+', 'Er hilft den Netflix.', 'Er kennt den Telegram.',
]
SENTENCES = [*BRANDS, *SERVICES, PRODUCT, *BAD]


def run(parse, ace, image):
    rows = parse(ace, image, SENTENCES, roots=SENTENCE_ROOTS, trees=True)
    for text, readings in zip(SENTENCES, rows):
        if text in BAD:
            if readings:
                yield f'Check name, number or punctuation: {text}'
        elif text == PRODUCT:
            if not any('_boeing_n_rel' in r for r in readings):
                yield f'Missing vehicle reading: {text}'
        else:
            name = BRANDS.get(text) or SERVICES[text]
            if not any(' fixed-' in r and name in named_arguments(r) for r in readings):
                yield f'Missing company or service: {text}'
