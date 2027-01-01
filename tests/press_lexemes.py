"""Inflection, fixed spelling, and name readings in the news lexicon."""
from coord_root import SENTENCE_ROOTS
from proper_names import named_arguments

POSITIVE = {
    'Er sieht die Schleuder.': '_schleuder_n_rel',
    'Er hilft den Frauen mit den Schleudern.': '_schleuder_n_rel',
    'Die Tumoren sind groß.': '_tumor_n_rel',
    'Die Tumore sind groß.': '_tumor_n_rel',
    'Er spricht von den Tumoren.': '_tumor_n_rel',
    'Er sieht den Tumor.': '_tumor_n_rel',
    'Er kennt die Blu-ray.': '_blu-ray_n_rel',
    'Er kennt die Drum-Machine.': '_drum-machine_n_rel',
    'Er kennt die SPIEGEL-Recherche.': '_spiegel-recherche_n_rel',
    'Er sieht die Kurzzeit-Parker.': '_kurzzeit-parker_n_rel',
    'Er kennt den DFB-Campus.': '_dfb-campus_n_rel',
    'Er ist CEO der Firma.': '_ceo_n_rel',
    'Er kennt die CEO Anna Müller.': '_ceo_n_rel',
    'Er sieht zwei Löffel.': '_löffel_n_rel',
    'Er hat einen Teelöffel.': '_teelöffel_n_rel',
    'Sozialist Sánchez kommt.': ' press-title-sozialist ',
    'Josh Wander kommt.': ' family-wander-component ',
    'Cordula Braune kommt.': ' family-braune-component ',
    'Sie ist gut modbar.': '_modbar_a_rel',
    'Die verklinkerten Häuser sind teuer.': '_verklinkert_a_rel',
    'Das ist eine pro-palästinensische Gruppe.': '_pro-palästinensisch_a_rel',
    'Das System ist anti-europäisch.': '_anti-europäisch_a_rel',
}
NAMES = {
    'Die Partei Vox gewinnt.': 'Vox',
    'Die Organisation GT Atlantic Orca gewinnt.': 'GT Atlantic Orca',
    'Das Kartenspiel Uno ist gut.': 'Uno',
    'Der Verein Bad Fischau-Brunn gewinnt.': 'Bad Fischau-Brunn',
    'Er lebt in Versmold-Loxten.': 'Versmold-Loxten',
    'Er lebt in Paris-Bercy.': 'Paris-Bercy',
    'Das Freizeitbad Nass ist schön.': 'Freizeitbad Nass',
    'Das Strandbad Auensee ist schön.': 'Strandbad Auensee',
    'Er kennt die Band Wildes Holz.': 'Wildes Holz',
    'Er arbeitet bei L\'Osteria.': "L'Osteria",
    'BILD berichtet.': 'BILD',
    'Die BILD berichtet.': 'BILD',
    'NEOS gewinnen.': 'NEOS',
    'Die NEOS gewinnen.': 'NEOS',
    'Er kennt die Jüdische Studierendenunion Deutschland.': 'Jüdische Studierendenunion Deutschland',
    'Er kennt die Direktion Staatsschutz und Nachrichtendienst.': 'Direktion Staatsschutz und Nachrichtendienst',
    'Er kennt Hoàng Anh Gia Lai.': 'Hoàng Anh Gia Lai',
}
BAD = [
    'Er spricht von den Tumore.', 'Er hilft den Tumore.', 'Die Tumore fehlt.',
    'Der Schleuder ist neu.', 'Die Schleuder sind neu.', 'Das ist eine pro-Palästinensische Gruppe.',
    'Die verklinkerte Häuser sind teuer.', 'Die Partei Vox gewinnen.',
    'BILD berichten.', 'NEOS gewinnt.', 'Josh Wander kommen.',
]
# Competing common-noun analyses are independent of a name reading.
EXCLUDE = {
    'Er kennt Versmold Loxten.': ' designation-versmold-loxten ',
    'Er kennt die SPIEGEL Recherche.': ' press-spiegel-recherche ',
    'Er arbeitet bei Bild.': ' designation-bild ',
    'Sie lebt in Paris Bercy.': ' designation-paris-bercy ',
    'Er kennt das Spiel.': ' designation-uno ',
}
SENTENCES = [*POSITIVE, *NAMES, *BAD, *EXCLUDE]


def run(parse, ace, image):
    rows = parse(ace, image, SENTENCES, trees=True, roots=SENTENCE_ROOTS)
    for text, readings in zip(SENTENCES, rows):
        if text in POSITIVE and not any(POSITIVE[text] in r for r in readings):
            yield f'Lexical reading missing in {text}'
        if text in NAMES and not any(NAMES[text] in named_arguments(r) for r in readings):
            yield f'Name reference missing in {text}'
        if text in BAD and readings:
            yield f'Unexpected analysis in {text}'
        if text in EXCLUDE and any(EXCLUDE[text] in r for r in readings):
            yield f'Invalid lexical reading in {text}'
