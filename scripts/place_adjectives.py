"""Build indeclinable attributive place adjectives from an offline gazetteer.

LGPLLR. GeoNames data are CC BY 4.0. See the generated file's notice.
New gazetteer versions require review before replacing the snapshot.
"""
import argparse
from hashlib import sha256
from io import TextIOWrapper
from pathlib import Path
import re
from zipfile import ZipFile

ROOT = Path(__file__).resolve().parents[1]
# Restrict productive formation to transparent place-name endings.
REGULAR = ('bach', 'berg', 'burg', 'dorf', 'feld', 'furt', 'heim', 'hof',
           'brunn', 'brück', 'eck', 'kirch', 'stein', 'thal', 'tal',
           'markt', 'horst')
# Separately reviewed local forms, including stem shortening, umlaut,
# regional names, foreign places and places with a qualifier in the dump.
REVIEWED = """
Klagenfurter Frankfurter Freiburger Oldenburger Offenbacher
Oberhausener Salzburger Regensburger
Bielefelder Hildesheimer Frankenthaler Rotenburger Offenburger
Ravensburger Reutlinger Tübinger Esslinger Konstanzer Erlanger
Bremerhavener Ludwigsburger Tuttlinger Weingartener
Dortmunder Weimarer Berner Innsbrucker Grazer Luzerner Brandenburger
Görlitzer Braunschweiger Gothaer Zweibrücker Zittauer Dachauer Pößnecker
Weseler Osnabrücker Lüdenscheider Wolfratshauser Ulmer Gifhorner Villacher
Paderborner Radevormwalder Landshuter Trierer Bünder Lörracher Herisauer
Iserlohner Heringer Kremser Neunkirchner Beverunger Klever Spandauer
Briloner Hadreser Altenkirchener Neusiedler Wattwiler Dauner Fürther
Tegernseer Grünwalder Dürener Sömmerdaer Olper Traiskirchner Winterthurer
Amstettner Bregenzer Mendener Riehler Eisenacher Koblenzer Lübbecker
Greizer Haller Wormser Langenloiser Wohler Würselener Hohenauer Detmolder
Tessiner Haslacher Delmenhorster Lahrer Demminer Oberriexinger Lindener
Schleizer Engerser Welser Anklamer Schlierseer Brühler Schwenninger
Schaffhauser Mallnitzer Reeser Retzer Hollenstedter Uetzer Ennser
Kaltenkirchener Euskirchener Badner Mettlacher Acherner Emmericher
Staatzer Wehrblecker Eutiner Hagenower Gelsenkirchener Solinger
Travemünder Steyrer Braunauer Ettlinger Ahrensböker Finnentroper
Breitenworbiser Solothurner Bönener Eschweger Schwieberdinger Zwettler
Gmünder Grafenwörther Oppumer Berchinger Kiersper Möllenhagener
Wolfenbütteler Wanfrieder Weidaer Willstätter Nellinger Bebraer Geraer
Kreuther Schongauer Sinziger Montabaurer Kitzbüheler Lienzer Herdecker
Ossiacher Werler Radebeuler Weizer Brieselanger Taufkirchener Wagramer
Templiner Langnauer Adliswiler Haushamer Bockhorner Hohenleubener
Züricher Zwenkauer Kessenicher Gautinger Pirnaer Stettener Neuwieder
Schwazer Lichtenwörther Freisinger Verdener Tullner Walkenrieder
Purgstaller Loferer Rahlstedter Kehler Grafinger Wildeshauser Gocher
Krienser Dietramszeller Freilassinger Bodenmaiser Wachauer Hildener
Kirchhellener Ybbsitzer Kaarster Cochemer Mariahilfer Herner Eittinger
Zeulenrodaer Binger Norddeicher Geislinger Pellwormer Großenhainer
Erdinger Winninger Semmeringer Plauener Berchtesgadener Verler Vaihinger
Straelener Gelnhausener Saarlouiser Winnender Plöner Krimmler Tegeler
Weezer Mürzzuschlager Ayinger Attendorner Schmöllner Sindelfinger
Schremser Andelfinger Kirchheller Wörther Kemptener Herrschinger
Volkacher Spittaler Hückelhovener Thuner Mödlinger Lützner Türnitzer
Thalgauer Sonthofer Zeitzer Apoldaer Gräfenrodaer Waidhofner Lenggrieser
Aumaer Lünener Aargauer Allgäuer Barmer Bernkasteler Beueler Brooklyner
Brünner Brüsseler Budapester Chicagoer Cranger Eichsfelder Gailtaler
Harzer Hamborner Heddernheimer Holsteiner Hütteldorfer Istanbuler
Jerusalemer Kinzigheimer Liechtensteiner Mailänder Meraner Moskauer
Neustädter Nürnberger Obwaldner Osloer Ostallgäuer Ostschweizer
Poppelsdorfer Prager Rudolstädter Schutterwälder Segeberger Stockholmer
Thurgauer Tiroler Toggenburger Tölzer Venloer Vorarlberger Washingtoner
Zentralschweizer Zuffenhausener Ingolstädter Darmstädter
Alfterer Anhalter Bremgarter Flatschacher Halderner Mecklenburger
Rüggeberger Saarner
""".split()


def derive(name):
    if not name.istitle() or not name.isalpha():
        return None
    if any(name.endswith(suffix) and len(name) >= len(suffix) + 2 for suffix in REGULAR):
        return name + 'er'
    return None


def candidates(archive):
    with ZipFile(archive) as z, z.open('cities500.txt') as raw:
        for line in TextIOWrapper(raw, encoding='utf8'):
            fields = line.rstrip('\n').split('\t')
            if fields[8] in {'DE', 'AT', 'CH', 'LI'} and fields[6] == 'P':
                form = derive(fields[1])
                if form:
                    yield form


def render(archive):
    used = set()
    stems = set()
    for filename in ['lexicon.tdl', 'supplement.tdl', 'wiktionary.tdl']:
        text = (ROOT / filename).read_text(encoding='utf8')
        stems.update(w.lower() for w in re.findall(r'STEM < "([^"]+)" >', text))
        used.update(re.findall(r':= (?:place-er-le|adj-non-prd-unflex-le) &\s*\[ MORPH.LIST.FIRST.STEM < "([^"]+)"', text))
    digest = sha256(archive.read_bytes()).hexdigest()
    yield ';;; Derived attributive forms. GeoNames, CC BY 4.0.'
    yield ';;; https://www.geonames.org/  https://creativecommons.org/licenses/by/4.0/'
    yield ';;; Selected places, morphological derivation and manual additions.'
    yield ';;; https://download.geonames.org/export/dump/cities500.zip'
    yield ';;; SHA-256 ' + digest
    for form in sorted((set(candidates(archive)) | set(REVIEWED)) - used):
        if not re.fullmatch('[A-ZÄÖÜ][a-zäöüß]+er', form):
            continue
        key = form.lower()
        yield f'geo-{key}-attr := place-er-le &'
        yield f' [ MORPH.LIST.FIRST.STEM < "{form}" >, SYNSEM.LKEYS.KEYREL "_{key}_a_rel" ].'
        # Preserve the surname hypothesis lost to known-word filtering.
        # Avoid adding it to forms with an independent lexical analysis.
        if key not in stems:
            yield f'geo-{key}-bound := bound-origin-name-le &'
            yield f' [ MORPH.LIST.FIRST.STEM < "{form}" >, SYNSEM.LKEYS.KEYTAG "{form}" ].'


if __name__ == '__main__':
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('archive', type=Path)
    parser.add_argument('--check', action='store_true')
    args = parser.parse_args()
    target = ROOT / 'place-adjectives.tdl'
    output = '\n'.join(render(args.archive)) + '\n'
    if args.check:
        if output != target.read_text(encoding='utf8'):
            parser.error('Generated adjectives differ from the checked-in snapshot')
    else:
        target.write_text(output, encoding='utf8')
