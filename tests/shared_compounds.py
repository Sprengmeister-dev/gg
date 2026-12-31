"""Verify coordination below a single inflected head including referents."""
from pathlib import Path
import re
import sys

sys.path.insert(0, str(Path(__file__).resolve().parents[1]))
from scripts import combining_forms
from coord_root import SENTENCE_ROOTS

POSITIVE = {
    'Die Elektro- und Hybridautos kommen.': ('elektrizität', 'hybrid-w0980774c1e', 'auto'),
    'Die Elektro- und Hybridfahrzeuge kommen.': ('elektrizität', 'hybrid-w0980774c1e', 'fahrzeug'),
    'Die Start- und Landezeiten sind wichtig.': ('start', 'Landung', 'zeit'),
    'Die Regen- und Graupelschauer kommen.': ('regen', 'graupel', 'schauer-w7191a93e83'),
    'Die Hör- oder Sprachbehinderung ist wichtig.': ('gehör', 'sprache', 'behinderung'),
    'Die Spiel- und Dokumentarfilme beginnen.': ('spiel', 'dokumentation', 'film'),
    'Die Start- und Landebahnen sind lang.': ('start', 'Landung', 'bahn'),
    'Die Rad- und Rollerfahrer kommen.': ('rad', 'roller-w3649890bab', 'fahrer'),
    'Die Melde- oder Bewilligungspflicht endet.': ('meldung', 'bewilligung', 'pflicht'),
    'Die Wohn- und Arbeitshäuser sind groß.': ('wohnen', 'arbeit', 'haus'),
    'Die Dünge- und Pflanzenschutzmittel fehlen.': ('düngung', 'pflanzenschutz', 'mittel'),
    'Der Fern- und Regionalverkehr ist wichtig.': ('ferne', 'region', 'verkehr'),
    'Der Nah- und Fernverkehr ist wichtig.': ('nähe', 'ferne', 'verkehr'),
    'Der Regional- und Fernverkehr ist wichtig.': ('region', 'ferne', 'verkehr'),
    'Der Strom- sowie Wasserverbrauch steigt.': ('strom', 'wasser', 'verbrauch'),
    'Die Forschungs- sowie Schulgruppen kommen.': ('forschung', 'schule', 'gruppe'),
    'Der Garten- und Landschaftsbau wächst.': ('garten', 'landschaft', 'bau'),
    'Die Wand- und Bodenplatten sind groß.': ('wand', 'boden', 'platte'),
    'Die Zell- und Gentherapie hilft.': ('zelle', 'gen-n', 'therapie'),
    'Die Advents- und Weihnachtszeit beginnt.': ('advent', 'weihnachten', 'zeit'),
    'Die Tages- und Nachtzeit ist wichtig.': ('tag', 'Nacht', 'zeit'),
    'Der Forschungs- und Erkenntnisstand ist gut.': ('forschung', 'erkenntnis', 'stand'),
    'Er sieht einen speziellen Lebens- und Arbeitsraum.': ('leben', 'arbeit', 'raum'),
    'Der Lager- und Arbeitsraum ist groß.': ('lager', 'arbeit', 'raum'),
    'Die Bedienungs- und Wartungskosten steigen.': ('bedienung', 'Wartung', 'kosten'),
    'Das Finanz- und Wirtschaftsministerium arbeitet.': ('finanzen', 'wirtschaft', 'ministerium'),
    'Die Finanz- und Wirtschaftsminister kommen.': ('finanzen', 'wirtschaft', 'minister'),
    'Der Finanz- und Wirtschaftsminister kommt.': ('finanzen', 'wirtschaft', 'minister'),
    'Der Bevölkerungs- und Katastrophenschutz ist wichtig.': ('bevölkerung', 'katastrophe', 'schutz'),
    'Die Banken- und Finanzkrise beginnt.': ('bank_finance', 'finanzen', 'krise'),
    'Die Wirtschafts- und Finanzkrise beginnt.': ('wirtschaft', 'finanzen', 'krise'),
    'Die Finanz- und Wirtschaftskrise beginnt.': ('finanzen', 'wirtschaft', 'krise'),
    'Die Banken- und Finanzkrise ist vorbei.': ('bank_finance', 'finanzen', 'krise'),
    'Der Kohle- und Gasverbrauch steigt.': ('kohle', 'gas', 'verbrauch'),
    'Der Öl- und Kohleverbrauch steigt.': ('öl', 'kohle', 'verbrauch'),
    'Das Kohle- und Gaskraftwerk ist groß.': ('kohle', 'gas', 'kraftwerk'),
    'Die Kohle- und Gaskraftwerke sind groß.': ('kohle', 'gas', 'kraftwerk'),
    'Die Benzin- und Dieselpreise steigen.': ('benzin', 'Diesel', 'preis'),
    'Die Gas- und Benzinpreise steigen.': ('gas', 'benzin', 'preis'),
    'Die Städte- und Gemeindetage beginnen.': ('stadt', 'gemeinde', 'tag'),
    'Die Masken- und Testpflicht endet.': ('maske', 'test', 'pflicht'),
    'Die Test- und Maskenpflicht endet.': ('test', 'maske', 'pflicht'),
    'Der Geruchs- und Geschmacksverlust ist groß.': ('geruch', 'geschmack', 'verlust'),
    'Der Arten- und Naturschutz ist wichtig.': ('art', 'natur', 'schutz'),
    'Der Natur- und Landschaftsschutz ist wichtig.': ('natur', 'landschaft', 'schutz'),
    'Die Pflanzen- und Tierarten sind selten.': ('pflanze', 'tier', 'art'),
    'Die Fleisch- und Gemüsepreise steigen.': ('fleisch', 'gemuese', 'preis'),
    'Das Bau- und Umweltamt arbeitet.': ('bau', 'umwelt', 'amt'),
    'Das Umwelt- und Bauamt arbeitet.': ('umwelt', 'bau', 'amt'),
    'Er kennt die Benzin- und Dieselpreise.': ('benzin', 'Diesel', 'preis'),
    'Der Schul- oder Kindergartentag beginnt.': ('schule', 'kindergarten', 'tag'),
    'Der Bus- und Straßenbahnbahnhof ist groß.': ('bus', 'straßenbahn', 'bahnhof'),
    'Das Energie- und Klimaschutzministerium arbeitet.': ('energie', 'klimaschutz', 'ministerium'),
    'Der Strom- und Wasserverbrauch ist hoch.': ('strom', 'wasser', 'verbrauch'),
    'Der Strom- oder Wasserverbrauch ist hoch.': ('strom', 'wasser', 'verbrauch'),
    'Der Öl- und Gasverbrauch steigt.': ('öl', 'gas', 'verbrauch'),
    'Der Apfel- oder Kirschkuchen schmeckt gut.': ('apfel', 'kirsche', 'kuchen'),
    'Der Erdbeer- und Kirschkuchen ist gut.': ('erdbeere', 'kirsche', 'kuchen'),
    'Das Kinder- und Jugendzimmer ist groß.': ('kind', 'jugend', 'zimmer'),
    'Er liest die Forschungs- und Schulbücher.': ('forschung', 'schule', 'buch'),
    'Ich helfe den Forschungs- und Schulgruppen.': ('forschung', 'schule', 'gruppe'),
    'Er isst den Apfel- und Kirschkuchen.': ('apfel', 'kirsche', 'kuchen'),
}
INVALID = [
    'Die Elektro- und Hybridautos kommt.', 'Der Nah- und Fernverkehr kommen.',
    'Die Wohn- und arbeitshäuser sind groß.', 'Die Rad- und rollerfahrer kommen.',
    'Die Spiel- und Dokumentarfilme ist gut.', 'Der Fern- und Regionalverkehr sind wichtig.',
    'Die Melde- und Rollerfahrer kommen.', 'Die Hör- und Landebahnen sind lang.',
    'Die Melde- und Hörpflicht endet.', 'Die Wohn- und Hybridautos kommen.',
    'Er sieht einem Lebens- und Arbeitsraum.',
    'Der Lager- und Arbeitsraum sind groß.',
    'Der Strom- sowie Wasserverbrauch steigen.', 'Der Strom- sowie wasserverbrauch steigt.',
    'Der Strom- aber Wasserverbrauch steigt.', 'Der Strom- sowie Verbrauch steigt.',
    'Die Zelle- und Gentherapie hilft.', 'Die Zell- und Gentherapie helfen.',
    'Die Bedienung- und Wartungskosten steigen.', 'Die Advent- und Weihnachtszeit beginnt.',
    'Er kennt die Maske- und Testpflicht.', 'Die Masken- und testpflicht endet.',
    'Das Kohle- und Gasverbrauch ist hoch.', 'Der Geruch- und Geschmacksverlust ist groß.',
    'Das Strom- und Wasserverbrauch steigt.', 'Der Strom- oder Wasserverbrauch steigen.',
    'Der strom- und Wasserverbrauch steigt.', 'Der Strom- und wasserverbrauch steigt.',
    'Der Strom- und Wassertropfxx steigt.', 'Der Forschung- und Wasserverbrauch steigt.',
    'Der Strom- und Forschungbericht erscheint.', 'Der Strom- und Verbrauch steigt.',
    'Er sieht den Strom-.', 'Er liest die Forschung- und Schulbücher.',
    'Der Strom- und und Wasserverbrauch steigt.', 'Er liest die Forschungs- und schulbücher.',
    'Der Strom- und Wasserverbrauch ist hoch', 'Ich helfe den Forschungs- und Schulbücher.',
]
CONTROL = ['Der Stromverbrauch ist hoch.', 'Der Kuchen schmeckt gut.', 'Er liest die Bücher.']
SENTENCES = [*POSITIVE, *INVALID, *CONTROL]
RELATIVE = 'Die Spiel- und Dokumentarfilme beginnt.'


def run(parse, ace, image):
    rows = parse(ace, image, [*SENTENCES, RELATIVE], trees=True)
    yield from check(rows[:-1])
    # Relative die can be a singular subject with an accusative
    # plural object. That reading is a fragment, never a sentence.
    if not rows[-1] or not all('rel-clause-proj ' in r and 'die-relp ' in r for r in rows[-1]):
        yield 'Expected only a relative-clause fragment.'
    fragment, full = parse(ace, image, [RELATIVE, 'Die Spiel- und Dokumentarfilme beginnen.'],
                           trees=True, roots=SENTENCE_ROOTS)
    if fragment or not full:
        yield 'Plural subject combined with singular verb.'


def linked(row, text):
    left, right, head = POSITIVE[text]
    conj = re.search(r'- (und|oder|sowie) ', text)[1]
    indexes = dict(re.findall(r'"_([^" ]+)_n(?:-n)?_rel"<[^>]*> LBL: h\d+ ARG0: (x\d+)', row))
    if not {left, right, head} <= indexes.keys():
        return False
    coord = re.search(fr'"_{conj}_coord_rel"<[^>]*> LBL: h\d+ ARG0: (x\d+) '
                      fr'L-INDEX: {indexes[left]} .*?r-index: {indexes[right]} ', row, re.I)
    return (coord and row.count('shared-compound ') == 1
            and row.count('"compound_rel"') == 1
            and re.search(fr'"compound_rel"<[^>]*> LBL: h\d+ ARG1: {indexes[head]} '
                          fr'[^>]*?ARG2: {coord[1]} ', row))


def check(rows):
    for name, expected in combining_forms.files():
        if (combining_forms.ROOT / name).read_text() != expected:
            yield f'Stale combining form table {name}'
    for text, readings in zip(SENTENCES, rows):
        if text in INVALID:
            if readings:
                yield f'{text} Unexpected suspended compound.'
        elif text in CONTROL:
            if not readings or any('shared-compound ' in row for row in readings):
                yield f'{text} Invalid ordinary noun analysis.'
        elif not readings or not all(linked(row, text) for row in readings):
            yield f'{text} Expected two coordinated modifiers linked to the shared head.'
