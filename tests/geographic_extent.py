"""Indeclinable geographic quantification and predicative anders."""
from coord_root import SENTENCE_ROOTS
from proper_names import named_arguments
from questions import linked

NAMES = {
    'Ganz Deutschland schläft.': 'Deutschland', 'Ganz Europa schläft.': 'Europa',
    'Ganz New York schläft.': 'New York', 'Halb Berlin schläft.': 'Berlin',
    'Halb Europa ist krank.': 'Europa', 'Er kennt halb Berlin.': 'Berlin',
    'Er kennt ganz Deutschland.': 'Deutschland', 'Er kommt aus ganz Deutschland.': 'Deutschland',
    'Er lebt in ganz Deutschland.': 'Deutschland', 'Er kommt aus halb Europa.': 'Europa',
    'In ganz Deutschland ist es kalt.': 'Deutschland', 'Das gilt für ganz Deutschland.': 'Deutschland',
    'Die Menschen in ganz Deutschland schlafen.': 'Deutschland',
    'Sie kommen aus ganz New York.': 'New York', 'Sie kommen aus ganz Österreich.': 'Österreich',
    'Die Preise sind in ganz Deutschland gestiegen.': 'Deutschland',
}
PRED = [
    'Er sieht anders aus.', 'Er sieht ganz anders aus.', 'Er sieht heute anders aus.',
    'Anders sieht es bei ihm aus.', 'Bei ihm sieht das anders aus.', 'Die Lage sieht anders aus.',
    'Die Kinder sehen anders aus.', 'Er hat anders ausgesehen.', 'Er sah anders aus.',
    'Er weiß, dass es anders aussieht.', 'Er schaut anders aus.', 'Er klingt anders.',
    'Das klingt anders.', 'Das ist anders.', 'Er ist anders geworden.', 'Sie ist anders.',
]
KEEP = ['Ich sehe Dr. Müller.', 'Sie spricht mit Dr. Anna Müller.',
        'Sie wohnt in St. Petersburg.', 'Sie wohnt in St. Gallen.',
        'Die Trierer Zeitung erscheint.', 'Die Lampe ist aus.', 'So sieht es aus.', 'Wie sieht er aus?', 'Er sieht gut aus.',
        'Er arbeitet anders.', 'Er sieht den Mann anders.', 'Er kennt die ganze Stadt.',
        'Sie kommen aus der ganzen Schweiz.', 'Sie kommen aus dem ganzen Land.',
        'Das ganze Berlin schläft.', 'Die Frau sieht den Mann.', 'Sie wohnt in den Bergen.']
OTHER = ['Er sieht ganz Peter.', 'Er kennt halb das Land.', 'Er sieht ganz den Mann.',
         'Er kennt ganz Kinder.']
BAD = [
    'Er sieht aus.', 'Er sieht den Mann aus.', 'Er ist anderser.', 'Er ist am anderssten.',
    'Sie kommen aus ganz Stadt.', 'Sie kommen aus ganze Deutschland.',
    'Sie kommen aus ganzen Deutschland.', 'Er kommt aus ganz Schweiz.',
    'Er kommt aus ganz der Schweiz.', 'Er kennt ganz Mann.', 'Er kennt halb Stadt.',
    'Er lebt in Ganz Deutschland.', 'Er kommt aus Ganz Europa.', 'Er lebt in ganz deutschland.',
    'Ganz Deutschland schlafen.', 'Ganz Berlin sind müde.', 'Der ganz Deutschland schläft.',
    'Das ganz Berlin schläft.', 'Sie kommen aus ganz ganz Deutschland.',
    'Sie kommen aus halb ganz Deutschland.', 'Sie wohnt in die Berge.',
]
SENTENCES = [*NAMES, *PRED, *KEEP, *OTHER, *BAD]


def run(parse, ace, image):
    rows = parse(ace, image, SENTENCES, roots=SENTENCE_ROOTS, trees=True)
    for text, items in zip(SENTENCES, rows):
        if text in OTHER:
            if any('-geographic ' in r for r in items):
                yield f'{text} Non-geographic word licensed the geographic construction.'
            continue
        if bool(items) != (text not in BAD):
            yield f'{text} Unexpected acceptability.'
        if text in NAMES:
            degree = 'halb' if 'halb' in text.lower() else 'ganz'
            if not any(NAMES[text] in named_arguments(r) and f' {degree}-geographic ' in r
                       and linked(r, f'_{degree}_a_rel', 'ARG1', 'named_rel') for r in items):
                yield f'{text} Missing nominal attribution.'
        if text in PRED and not any(' anders-prd ' in r for r in items):
            yield f'{text} Missing predicative complement.'
        if text == 'Er sieht anders aus.' and not any(
                '_aus+sehen_v_haben_rel' in r and linked(r, '_anders_a_rel', 'ARG1', '_pron_n_ppro_rel')
                for r in items):
            yield f'{text} Missing semantic subject of anders.'
