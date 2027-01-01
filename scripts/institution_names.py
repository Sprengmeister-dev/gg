"""Generate weakly inflected forms of reviewed multiword proper names.

Store one name per paradigm. One adjective stem (two for STACKED)
precedes the noun and its optional longer genitive or dative form.
Each tuple refers to one named entity. No Cartesian product of modifiers
and heads, no statistical authorization of names at runtime.
"""
from pathlib import Path
import re
import sys

# A postposed identifying name keeps its spelling in the oblique cases.
# Only the listed continuations belong to the stored designation.
CAMPUSES = (
    'Technisch Universität München', 'Frei Universität Berlin',
    'Technisch Universität Berlin', 'Technisch Universität Dresden',
)
COUNTRIES = (
    'Islamisch Republik Iran', 'Islamisch Republik Pakistan',
    'Demokratisch Republik Kongo', 'Arabisch Republik Ägypten',
    'Arabisch Republik Syrien', 'Sozialistisch Republik Vietnam',
    'Vereinigt Republik Tansania',
)
WITH_SUFFIX = CAMPUSES + COUNTRIES

FEMININE = (
    'Deutsch Telekom', 'Deutsch Bank', 'Deutsch Bahn', 'Deutsch Bundesbahn',
    'Deutsch Post', 'Deutsch Börse', 'Deutsch Welle', 'Deutsch Messe',
    'Deutsch Rentenversicherung', 'Deutsch Bundesbank', 'Deutsch Presse-Agentur',
    'Europäisch Kommission', 'Europäisch Union', 'Europäisch Zentralbank',
    'Europäisch Gemeinschaft', 'Süddeutsch Zeitung', 'Technisch Universität',
    'International Funkausstellung', 'Alt Pinakothek', 'Neu Pinakothek',
    'Frei Universität', 'Bayerisch Staatsregierung', 'Österreichisch Nationalbank',
    'Schweizerisch Nationalbank',
    'Rot Hilfe', 'Russisch Föderation', 'Kommunistisch Partei',
    'International Atomenergiebehörde',
    'International Raumstation', 'Allgemein Zeitung', 'Europäisch Investitionsbank',
    'Deutsch Bundespost', 'Deutsch Lufthansa',
    'Bayerisch Landesbank', 'Bayerisch Polizei',
    'Katholisch Universität', 'Zweit Liga', 'Erst Liga', 'Dritt Liga',
    'Technisch Hochschule', 'Freiwillig Feuerwehr', 'Grün Partei',
    'Letzt Generation', 'Tschechisch Republik',
    'Rheinisch Post', 'Mitteldeutsch Zeitung', 'Evangelisch Kirche',
    'Katholisch Kirche', 'Deutsch Umwelthilfe', 'Deutsch Forschungsgemeinschaft',
    'Deutsch Nationalbibliothek',
    'Schwäbisch Alb', 'Iberisch Halbinsel', 'Neu Nationalgalerie',
    'Fränkisch Schweiz', 'Sächsisch Schweiz', 'Holsteinisch Schweiz',
    'Bucklig Welt', 'Dritt Welt', 'Hamburgisch Bürgerschaft',
    'Eidgenössisch Technisch Hochschule', 'Evangelisch Kirchengemeinde',
    'Jüdisch Studierendenunion', 'Unter Wasserbehörde', 'Ober Wasserbehörde',
    'Interkulturell Woche', 'Aktuell Stunde', 'Bayerisch Vereinsbank',
    *WITH_SUFFIX, 'Dominikanisch Republik',
)
MASCULINE = (
    'Deutsch Bundestag Bundestags Bundestages', 'Deutsch Bundesrat Bundesrats Bundesrates',
    'Europäisch Rat Rats Rates', 'Europäisch Gerichtshof Gerichtshofs Gerichtshofes',
    'Bayerisch Rundfunk Rundfunks', 'Norddeutsch Rundfunk Rundfunks',
    'Westdeutsch Rundfunk Rundfunks', 'Neu Markt Marktes Markts',
    'Deutsch Wetterdienst Wetterdienstes Wetterdiensts', 'Heilig Stuhl Stuhls Stuhles',
    'Nah Osten Ostens', 'Fern Osten Ostens', 'Deutsch Fußball-Bund Fußball-Bundes Fußball-Bunds',
    'Deutsch Bauernverband Bauernverbandes Bauernverbands', 'International Gerichtshof Gerichtshofs Gerichtshofes',
    'Erst Weltkrieg Weltkriegs Weltkrieges', 'Zweit Weltkrieg Weltkriegs Weltkrieges',
    'Groß Preis Preises', 'Heilig Abend Abends', 'Oberst Gerichtshof Gerichtshofs Gerichtshofes',
    'Atlantisch Ozean Ozeans', 'Pazifisch Ozean Ozeans',
    'Indisch Ozean Ozeans', 'National Sicherheitsrat Sicherheitsrats Sicherheitsrates',
    'Militärisch Abschirmdienst Abschirmdienstes Abschirmdiensts',
    'Deutsch Anwaltverein Anwaltvereins', 'Deutsch Zukunftspreis Zukunftspreises',
    'Österreichisch Kynologenverband Kynologenverbandes Kynologenverbands',
    'Deutsch Alpenverein Alpenvereins', 'Österreichisch Alpenverein Alpenvereins',
    'Kalt Krieg Kriegs Krieges', 'Dreißigjährig Krieg Kriegs Krieges',
)
NEUTER = (
    'Europäisch Parlament Parlaments', 'Europäisch Patentamt Patentamts Patentamtes',
    'Statistisch Bundesamt Bundesamts Bundesamtes', 'Weiß Haus Hauses',
    'Vereinigt Königreich Königreichs Königreiches',
    'Rot Kreuz Kreuzes', 'Grün Gewölbe Gewölbes', 'Auswärtig Amt Amts Amtes',
    'Schwarz Meer Meeres Meers', 'Rot Meer Meeres Meers', 'Tot Meer Meeres Meers',
    'Deutsch Patentamt Patentamts Patentamtes', 'Deutsch Museum Museums',
    'Heilig Land Landes Lands', 'Deutsch Rot Kreuz Kreuzes',
    'International Olympisch Komitee Komitees', 'National Olympisch Komitee Komitees',
    'Naturhistorisch Museum Museums', 'Deutsch Schulbarometer Schulbarometers',
    'Oberösterreichisch Volksblatt Volksblatts Volksblattes',
    'Asowsch Meer Meeres Meers', 'Kaspisch Meer Meeres Meers',
    'Arabisch Meer Meeres Meers',
)
PLURAL = (
    'Bayerisch Staatsgemäldesammlungen', 'Vereinigt Staaten', 'Vereint Nationen',
    'Olympisch Winterspiele Winterspielen', 'Olympisch Sommerspiele Sommerspielen',
    'Paralympisch Spiele Spielen', 'Vereinigt Arabisch Emirate Emiraten',
    'Olympisch Spiele Spielen', 'Frei Wähler Wählern', 'Britisch Inseln',
)
LOCATIONS = set(COUNTRIES) | {'Fränkisch Schweiz', 'Sächsisch Schweiz', 'Holsteinisch Schweiz',
             'Bucklig Welt', 'Dritt Welt', 'Dominikanisch Republik',
             'Vereinigt Staaten', 'Vereinigt Königreich', 'Nah Osten', 'Fern Osten',
             'Schwarz Meer', 'Rot Meer', 'Tot Meer', 'Britisch Inseln', 'Heilig Land',
             'Schwäbisch Alb', 'Iberisch Halbinsel', 'Tschechisch Republik'}
DOCUMENTS = {'Deutsch Schulbarometer', 'Oberösterreichisch Volksblatt'}
EVENTS = {'Interkulturell Woche', 'Aktuell Stunde', 'Erst Weltkrieg', 'Zweit Weltkrieg', 'Kalt Krieg', 'Dreißigjährig Krieg'}
LOCATIONS.update({'Russisch Föderation', 'Vereinigt Arabisch Emirate', 'Atlantisch Ozean',
                  'Pazifisch Ozean', 'Indisch Ozean', 'Asowsch Meer', 'Kaspisch Meer', 'Arabisch Meer'})
EVENTS.update({'Olympisch Winterspiele', 'Olympisch Sommerspiele', 'Paralympisch Spiele',
               'Groß Preis', 'Heilig Abend'})
COMPANIES = {'Deutsch Bank', 'Deutsch Bahn', 'Deutsch Post', 'Deutsch Telekom', 'Deutsch Börse',
             'Deutsch Lufthansa', 'Bayerisch Landesbank', 'Deutsch Bundesbahn', 'Deutsch Bundespost'}
# More than one attributive stem shares a single agreement paradigm.
STACKED = {'Deutsch Rot Kreuz', 'Vereinigt Arabisch Emirate',
           'Eidgenössisch Technisch Hochschule', 'International Olympisch Komitee',
           'National Olympisch Komitee'}
CITATION = {'f': 'e', 'm': 'er', 'n': 'es', 'pl': 'e'}


def paradigm(group, words):
    adj, noun, *other = words.split()
    if group == 'pl':
        assert len(other) <= 1
        yield 'nga-p-g' if other else 'c-p-g', adj+'en', noun
        if other:
            yield 'd-p-g', adj+'en', other[0]
    elif group == 'f':
        assert not other
        yield 'na-s-f', adj+'e', noun
        yield 'gd-s-f', adj+'en', noun
    else:
        assert other
        yield ('n-s-m' if group == 'm' else 'na-s-n'), adj+'e', noun
        yield ('da-s-m' if group == 'm' else 'd-s-n'), adj+'en', noun
        for gen in other:
            yield 'g-s-'+group, adj+'en', gen


def generate():
    entries = [';;; Generated by scripts/institution_names.py. SPDX-License-Identifier: LGPLLR',
               ';;; Independent GG fork, 2026-12-27. See docs/news-coverage.md.']
    keys = set()
    for group, names in [('f', FEMININE), ('m', MASCULINE), ('n', NEUTER), ('pl', PLURAL)]:
        for words in names:
            parts = words.split()
            suffix = [parts.pop()] if words in WITH_SUFFIX else []
            n = 2 if ' '.join(parts[:3]) in STACKED else 1
            stems, head = parts[:n], parts[n]
            name = ' '.join([stem+CITATION[group] for stem in stems] + [head] + suffix)
            key_pair = ' '.join(parts[:n+1] + suffix)
            entry = 'declined-company-le' if key_pair in COMPANIES else 'declined-proper-name-le'
            sort = ('geo_location' if key_pair in LOCATIONS else
                    'situation' if key_pair in EVENTS else
                    'info_content' if key_pair in DOCUMENTS else 'institution')
            for case, first, noun in paradigm(group, ' '.join(parts[n-1:])):
                ending = first[len(stems[-1]):]
                adj = ' '.join(stem+ending for stem in stems)
                core = ' '.join([noun] + suffix)
                key = re.sub('[^a-z0-9-]', '-', f'org-{adj}-{core}-{case}'.casefold())
                assert key not in keys, key
                keys.add(key)
                # Token mapping keeps the hyphen on the left member.
                chunks = noun.split('-')
                tokens = adj.split() + [x+'-' for x in chunks[:-1]] + chunks[-1:] + suffix
                surface = '", "'.join(tokens)
                tail = ''
                extra = len(tokens) - 2
                if extra:
                    constraint = ', [ +CLASS.+CASE capitalized+lower ]' * extra
                    tail = f'\n   TOKENS.+LIST < [ ], [ ]{constraint} >,'
                entries.append(f'''
{key} := {entry} &
 [ MORPH.LIST.FIRST.STEM < "{surface}" >,{tail}
   SYNSEM.LKEYS [ KEYAGR {case}, KEYSORT {sort}, KEYTAG "{name}" ] ].''')
    return '\n'.join(entries)+'\n'


if __name__ == '__main__':
    path = Path(__file__).resolve().parents[1]/'institution-names.tdl'
    if sys.argv[1:] == ['--write']:
        path.write_text(generate(), encoding='utf8')
    elif sys.argv[1:] or path.read_text(encoding='utf8') != generate():
        raise SystemExit('Run scripts/institution_names.py --write')
