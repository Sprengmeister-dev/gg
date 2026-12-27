"""Paired sentence-root measurements on fixed, form-selected news subsets."""
import argparse
from collections import Counter
import json
from pathlib import Path
import re

from lexical_coverage import measure
from news_coverage import split, SENTENCE_ROOTS


def selected(domain, text):
    if domain == 'city_names':
        return CITY_PATTERN.search(text) is not None
    if domain == 'name_inside':
        return not NEW_NAMES.isdisjoint(re.findall(r'\b\w+\b', text)[1:])
    if domain == 'family':
        return re.split(r'[\s.,:!?;]', text, maxsplit=1)[0] in FAMILY
    if domain == 'places':
        return not PLACES.isdisjoint(re.findall(r'\w+', text))
    return PATTERNS[domain].search(text) is not None


# Include the inherited two-token entry in the fixed evaluation set.
CITIES = {'San Francisco'} | set(re.findall(r'KEYTAG "([^"]+)"',
                         (Path(__file__).resolve().parents[1] / 'multiword-places.tdl').read_text(encoding='utf8')))
CITY_PATTERN = re.compile(r'\b(?:' + '|'.join(map(re.escape, sorted(CITIES))) + r')(?:s)?\b')
SURNAMES = dict(line.split('\t') for line in Path(__file__).with_name(
    'news_family_names.tsv').read_text(encoding='utf8').splitlines())
FAMILY = set(SURNAMES)
NEW_NAMES = {name for name, state in SURNAMES.items() if state == 'add'}
PLACES = set(re.findall(r'STEM < "([^"]+)"',
                         (Path(__file__).resolve().parents[1] / 'place-adjectives.tdl').read_text(encoding='utf8')))
# Fixed surface strata. The union counts each source ID only once.
FRAME = r'(?<!\d): [A-ZÄÖÜ]'
ROLE_PP = (r'(?i:\b(?:unter|auf) (?:[\w-]+ ){0,2}(?:Leitung|Führung|Federführung|Aufsicht|Vorsitz|'
           r'Anleitung|Regie|Hinweis|Berücksichtigung|Nutzung|Einsatz|Vermittlung|Einladung|Wunsch|'
           r'Antrag|Initiative|Betreiben|Veranlassung|Verlangen|Aufforderung|Drängen|Anraten|Bitte|Weisung)\b)')
ACTIVE_ATTRIBUTE = r'\b[a-zäöüß-]+(?:end|ernd|elnd)e[mnrs]? [A-ZÄÖÜ]'
PATTERNS = {
    'announcement': re.compile(FRAME),
    'role_pp': re.compile(ROLE_PP),
    'active_attribute': re.compile(ACTIVE_ATTRIBUTE),
    'frames_and_attributes': re.compile('|'.join((FRAME, ROLE_PP, ACTIVE_ATTRIBUTE))),
    'bare_series': re.compile(
        r'\b[A-ZÄÖÜ][\w-]+(?:, [A-ZÄÖÜ][\w-]+)+ (?:und|sowie) [A-ZÄÖÜ][\w-]+\b'
        r'|\b[A-ZÄÖÜ][\w-]+ sowie [A-ZÄÖÜ][\w-]+\b'),
    'weekday_date': re.compile(
        r'\b(?:Montag|Dienstag|Mittwoch|Donnerstag|Freitag|Samstag|Sonnabend|Sonntag)'
        r'\w*(?: \(|, (?:de[mn] )?)\d{1,2}\. (?:Januar|Februar|März|April|Mai|Juni|'
        r'Juli|August|September|Oktober|November|Dezember)\b'),
    'nominal_pair': re.compile(r'\b[A-ZÄÖÜ][a-zäöüß]+ (?:und|oder) [A-ZÄÖÜ][a-zäöüß]+\b'),
    'nominal_alternative': re.compile(r'\b[A-ZÄÖÜ][a-zäöüß]+ oder (?:[a-zäöüß]+ )?[A-ZÄÖÜ][a-zäöüß]+\b'),
    'shared_head': re.compile(r'\b[A-ZÄÖÜ][a-zäöüß]+- (?:und|oder) [A-ZÄÖÜ][a-zäöüß]+\b'),
    'season_or_magnitude': re.compile(
        r'\b(?:[12][0-9]{3}/[0-9]{2}|(?:[Hh]undert|[Zz]ehn)tausende[nr]?)\b'),
    'selected_particle': re.compile(r'\b(?:[Aa]usfindig|[Ii]n(?: F|f)rage)\b'),
    'local_pnc': re.compile(
        r'\b(?:[Aa]uf Höhe|[Ii]n Fahrtrichtung|[Aa]n Land|[Vv]on Bord|'
        r'[Aa]u(?:ß|ss)er Kontrolle|[Ii]n Szene|[Zz]u Fall|[Zz]u Protokoll)\b'),
    'extent_or_predicate': re.compile(r'\b(?:[Aa]nders\b|(?:[Gg]anz|[Hh]alb) [A-ZÄÖÜ])'),
    'result_participle': re.compile(
        r'\b(?:[Gg]eflüchtet|[Gg]eflohen|[Gg]estürzt|[Vv]erwaist|[Uu]mgestürzt|'
        r'[Aa]usgebrannt|[Aa]bgebrannt)(?:e[nrms]?)?\b'),
    'weekdays': re.compile(
        r'\b(?:(?:Montag|Dienstag|Mittwoch|Donnerstag|Freitag|Samstag|Sonntag|Sonnabend)'
        r'(?:morgen|vormittag|mittag|nachmittag|abend|nacht)(?:s|e|en|n)?|'
        r'(?:Jahres|Wochen|Monats|Saison|Spiel|Kriegs)(?:anfang|beginn|ende|wechsel))\b'),
    'case_forms': re.compile(
        r'\b(?:zweier|dreier|Herz(?:e|en|es|ens)?)\b'),
    'unbounded_nouns': re.compile(
        r'\b(?:Asyl|Bargeld|Bekleidung|Beleuchtung|Genuss|Globalisierung|Handel|Hilfestellung|'
        r'Homosexualität|Kleidung|Kurzarbeit|Laune|Lebensgefahr|Migration|Nahrung|Schadenersatz|'
        r'Sonnenlicht|Stillstand|Support|Unterkunft|Unverständnis|Wasserstoff|Zugang|Zugriff|'
        r'Zulauf|Zuwachs|Stimmung|Gefahr|Missbrauch)\b'),
    'intervening_adverb': re.compile(
        r'\b(?:bin|bist|ist|sind|seid|war|warst|waren|wart|wäre|wären|sei|seien) '
        r'(?:bisher|bislang|heute|gestern|morgen|inzwischen|mittlerweile|jetzt|hier|dort|damals|derzeit|aktuell) '
        r'(?:[Dd]e[rmns]|[Dd]ie|[Dd]as|[Ee]in(?:e[mnrs]?)?|mehr|weniger|bis|über|etwa|rund|[0-9][0-9.]*|[A-ZÄÖÜ][\w-]*)\b'),
    'path': re.compile(
        r'\b(?:[kmc]m|m|(?:Milli|Zenti|Kilo)?[Mm]eter[n]?) (?:weit|hoch|tief)\b'),
    'extent': re.compile(
        r'\b(?:Jahre?n?|Monate?n?|Wochen?|Tage?n?|Stunden?|Minuten?|Sekunden?|'
        r'(?:Milli|Zenti|Kilo)?Meter[n]?|[cmk]?m|Kilo(?:gramm)?|Gramm|Tonnen?|kg|g) '
        r'(?:alt|älter|groß|größer|lang|länger|hoch|hoh|höher|breit|tief|dick|weit|schwer)\w*\b'),
    'cardinal_limit': re.compile(
        r'\b(?:mehr als|weniger als|über|unter|bis zu) '
        r'(?:\d+(?:[.,]\d+)?|zwei|drei|vier|fünf|sechs|sieben|acht|neun|zehn|hundert|tausend)\b', re.I),
    'pp': re.compile(
        r'\b(?:in|auf|von|aus|unter|zu|an|bei|wegen) (?:[\w-]+ ){0,2}(?:[Bb]oden|Bühne|Niveau|'
        r'Weg|Weise|Sicht|Perspektive|Blickwinkel|Ursache|Grund|Anlass|Protest|Seite|Hand|'
        r'Stelle|Hinsicht|Sache|Instanz|Zustand|Stimmung|Maß|Form|Eigenregie|Kürze|Wildbahn|'
        r'Fuß|Fuss|Unterzahl|Überzahl|Bord|Bewusstsein|Bedeutung|Vorteil|Nachteil|Wert|Gewicht|'
        r'Rente|Vorschlag|Zugzwang|Beweis|Gang|Fahrt|Angriff|Verbindung|Zusammenhang|Widerspruch|'
        r'Einklang|Kombination|Abstimmung|Initiative|Mord\w*|Diebstahl\w*|Betrug\w*|Vergewaltigung|'
        r'Missbrauch\w*|Verstoß\w*|Körperverletzung|Tötung|Freiheitsberaubung|Sachbeschädigung|'
        r'Verleumdung|Beleidigung|Erpressung|Geldwäsche|Korruption|Nötigung|Steuerhinterziehung|'
        r'Bestechung)\b', re.I),
    'measure': re.compile(
        r'\b(?:Paar|Million(?:en)?|Milliarde[n]?|Billion(?:en)?|Kilo(?:gramm)?|Tonnen?|Gramm|'
        r'Liter[n]?|Flaschen?|Glas|Gläser[n]?|Tassen?)\b', re.I),
    'units': re.compile(
        r'\b(?:Uhr|Grad|Gramm|Kilo)\b', re.I),
    'age': re.compile(
        r' \(\d{1,3}\)', re.I),
    'speech': re.compile(
        r': [„»"“].+[“”«"]|^[„»"“].+[“”«"], [a-z]', re.I),
    'paren': re.compile(
        r' \([^()]+\)', re.I),
    'direction': re.compile(
        r'\b(?:Richtung|Richtungen|laut|in Höhe|mithilfe|anhand|in Form|mit Hilfe|aufgrund|'
        r'angesichts|an Stelle|im Rahmen|in Bezug|mit Blick|in Sachen|infolge|dank|mittels|'
        r'mangels|in Richtung)\b', re.I),
}


def read(path):
    results = {}
    with path.open(encoding='utf8') as data:
        for line in data:
            row = json.loads(line)
            if row['id'] in results or row.get('roots', 'sentence') != 'sentence':
                raise ValueError(f'Duplicate ID or incompatible mode in {path}')
            results[row['id']] = row['status']
    return results


def main():
    p = argparse.ArgumentParser(description=__doc__)
    p.add_argument('archive', type=Path)
    p.add_argument('image', type=Path)
    p.add_argument('output', type=Path)
    p.add_argument('--ace', default='ace')
    p.add_argument('--workers', type=int, default=2)
    p.add_argument('--memory', type=int, default=900)
    p.add_argument('--timeout', type=int, default=14)
    p.add_argument('--baseline', type=Path, help='Use all IDs from an earlier subset run')
    p.add_argument('--domain', choices=['places', 'family', 'name_inside', 'city_names', *PATTERNS])
    args = p.parse_args()
    if not args.domain and not args.baseline:
        p.error('Supply --domain for the first run or --baseline to repeat it')
    before = read(args.baseline) if args.baseline else {}
    jobs = [(i, t) for i, t in split(args.archive)[0]
            if (selected(args.domain, t) if args.domain else i in before)]
    if not jobs or args.baseline and set(before) != {i for i, t in jobs}:
        p.error('Expected a nonempty subset of development IDs shared by both runs')
    print(len(jobs), 'development rows', flush=True)
    counts = Counter()
    with args.output.open('x', encoding='utf8') as out:
        for r in measure(args, jobs, roots=SENTENCE_ROOTS):
            key, status = r['id'], r['status']
            counts[before.get(key), status] += 1
            print(json.dumps(dict(id=key, status=status, roots='sentence')), file=out, flush=True)
    for (old, new), n in sorted(counts.items()):
        print(old or '-', new, n)


if __name__ == '__main__':
    main()
