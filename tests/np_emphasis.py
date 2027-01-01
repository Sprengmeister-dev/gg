"""Adnominal emphasis and exclusivity preserve the associate and its case."""
from coord_root import SENTENCE_ROOTS
from coord_series import predicates

PARTICLES = dict(selbst='_selbst_a_intens_rel', selber='_selber_a_intens_rel',
                 allein='_allein_a_excl_rel')
HOSTS = {
    'Der Mann {} schläft.': '_mann_n_rel',
    'Die Kinder {} spielen.': '_kind_n_rel',
    'Peter {} schläft.': 'named_rel',
    'Er {} schläft.': '_pron_n_ppro_rel',
    'Den Mann {} sieht Peter.': '_mann_n_rel',
    'Dem Mann {} hilft Peter.': '_mann_n_rel',
    'Peter arbeitet mit dem Mann {}.': '_mann_n_rel',
    'Ich weiß, dass der Mann {} schläft.': '_mann_n_rel',
}
GOOD = {frame.format(word): (host, pred) for word, pred in PARTICLES.items()
        for frame, host in HOSTS.items()}
NEGATIVE = [
    'Der Mann selbst schlafen.', 'Die Kinder selber schläft.', 'Er allein schlafen.',
    'Ich kenne dem Mann selbst.', 'Ich helfe den Mann selber.',
    'Peter arbeitet mit den Mann selbst.', 'Peter, selbst schläft.',
    'Der Mann selbst, schläft.', 'Der Mann Selbst schläft.', 'Er Selber schläft.',
    'Der Mann selbst selbst schläft.', 'Der Mann selber selbst schläft.',
    'Der Mann selbst selber schläft.', 'Der Mann auch schläft.',
    'Selber der Mann schläft.', 'Der Mann selbst', 'Er selber.', 'Es selbst regnet.',
]
CONTROLS = [
    'Selbst der Mann schläft.', 'Allein der Mann schläft.',
    'Er kommt zur selben Zeit.', 'Er sieht denselben Mann.', 'Er fühlt sich selbst.',
    'Der Mann selbst und die Frau selber schlafen.',
]
SENTENCES = [*GOOD, *NEGATIVE, *CONTROLS]


def attached(row, host, pred):
    eps = {p['name']: p for p in predicates(row)}
    return (' np-emphasis ' in row and host in eps and pred in eps
            and eps[pred]['ARG1'] == eps[host]['ARG0']
            and eps[pred]['LBL'] == eps[host]['LBL'])


def run(parse, ace, image):
    rows = parse(ace, image, SENTENCES, roots=SENTENCE_ROOTS, trees=True)
    for text, readings in zip(SENTENCES, rows):
        if bool(readings) != (text not in NEGATIVE):
            yield f'{text} Unexpected reading count {len(readings)}.'
        elif text in GOOD and not any(attached(r, *GOOD[text]) for r in readings):
            yield f'{text} Missing adnominal link.'
        elif text.startswith(('Selbst ', 'Allein ')) and any(' np-emphasis ' in r for r in readings):
            yield f'{text} Preposed focus received postnominal meaning.'
