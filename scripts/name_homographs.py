"""Bound name components with homonymous common-word entries.

Manual review of forms with repeated pair evidence in the separate 2022
sample. Keep components, never identities or benchmark sentences.
"""
import argparse
from pathlib import Path

from news_family_names import ROOT, given_names, training, NEWS, verify, evidence, qualified

GIVEN = """
Christin Eden Grant Han Jude Kasper Ken Kit Kris Kyrie Lew Marin Matt Nick Nikolaus Penny
Rebel Rishi Roman Rune Sue Sylvester Tiger
""".split()
FAMILY = """
Albanese Anfang Baas Backhaus Bade Barke Basler Baumgärtner Bettel Bischof Blinken Bohlen
Borg Boss Bremer Brink Bruch Buch Buchbinder Buchmann Buschor Butscher Büffel Bündchen
Cross Curry Degen Depp Diesel Doppelbauer Dorn Driver Dröge Dunst Eden Eisenkopf
Eisenreich Engels Feld Fitschen Freigang Freund Frühstück Fuchs Fuhrmann Fährmann Fürst
Ganserer Gassen Geisel Geselle Glöckner Grant Grill Griss Grosz Grupp Göpel Haberer Hack
Hacker Hader Hafer Hanger Heiser Hemmer Hintermann Hirte Hummer Jobs Kanga Karner Kater
Kellner Kerber Kind Klammer Kleber Klos Kloß Kobel Kopf Kotz Kreis Kuban Kufen Kuhle
Lagerfeld Legat Lichter Linder Link Loch Magnet Mais Males Mann Marin Marsch Masala Maske
Maurer Meister Merlan Messi Moors Moskwa Nagel Negroni Nepp Niederberger Obst Page Patch
Patz Pegel Pence Penn Penner Pfeffer Pflaume Pinto Plank Platter Polt Polter Pröll Rahmen
Raum Reese Reim Robben Rose Rosen Rune Rösti Sack Saget Scheuer Schiele Schiffmann
Schlager Schnabel Schneemann Schnitzer Schreier Schuh Schwarzwald Schüssel Silberbach
Speer Spiegel Spieler Spinner Steiger Steinhart Sterling Stoch Streich Styles Summer
Teigen Teufel Tonne Trost Truppe Vettel Vogel Völler Wahl Wahlberg Wahlmann Walker
Wanderwitz Wecker Weigand Weiser Welke West Wetter Wiede Wiese Wind Wurm Wurst Wurz
Zentner Zimmer Zucker Zweig
""".split()
# The same family spelling with at least four distinct given names.
# Reviewed independently of capitalization frequency in other contexts.
DIVERSE_FAMILY = """
Acker Adler Allen Anders Bader Ball Bass Bierbaum Bitter Blanke Bock Bosse Brack Bruder
Busse Christen Damm Denk Deutsch Diener Dreier Ecker Ehret Ehrlich Eigner Eisenmann Ende
Engel Erben Esser Freiberger Frisch Frost Funk Funke Geier Geist Germer Glas Glück Gold
Groll Gross Groß Grün Grüner Gärtner Haber Hafner Hain Harder Harter Hauer Hecht Hecker
Heil Heim Heinze Heiß Hell Helm Hengst Henke Hering Herz Heuer Hoch Holz Hurst Häuser
Häusler Jakobi Junge Just Jünger Kantor Kaplan Kasper Kasten Klar Kleine Kling Klotz Klug
Kluge Knopf Kober Kracht Kral Kranz Krieger Krug Kummer Kurz Kühl Küster Landgraf Langer
Lauer Lauter Leitgeb Lenk Licht Linke Locher Luft Lücke Mager Manns Marschall Matt Matter
Mattes Mauer Maus Meissner Meißner Milde Mohn Nebel Neuer Neuner Nies Nordmann Pfeil Platz
Polster Porter Pott Preis Putz Rausch Reichert Reif Riemer Ring Rohr Rott Rummel Rumpf
Sasse Sauer Schacht Scharf Schatz Schauer Schauerte Schiefer Schiffer Schimmel Schmelzer
Schnell Schult Schultheiß Schwarze Schwarzer Schwenk Schön Schöpf Schütt Schütte Schütze
Seemann Seiler Seliger Sieg Sommerfeld Sorg Sorge Specht Spieß Spitz Stahl Stange Starke
Staub Stauch Stecher Stehle Stock Storch Stracke Streit Streng Strunk Stutz Stöber Stütz
Träger Vesper Warner Weger Weibel Weil Weiler Weinberg Weise Weiß Wende Wilder Witzel
Wohlfahrt Wolfe Wunsch Wächter Zahn Zink Zobel Zuber
""".split()
# Bound surname senses with two independent given names. The last
# column records whether a register-only first name may select them.
TABLE = ROOT / 'scripts' / 'bound_families.tsv'
def review_table():
    rows = [line.split('\t') for line in TABLE.read_text(encoding='utf8').splitlines()]
    if rows != sorted(rows) or len(dict(rows)) != len(rows):
        raise ValueError('Expected unique sorted family forms')
    if any(policy not in ('lexical', 'register') for _, policy in rows):
        raise ValueError('Unknown family-name policy')
    return dict(rows)


REVIEW = review_table()
ADDITIONS = sorted(REVIEW.keys() - set(FAMILY) - set(DIVERSE_FAMILY))
FAMILY = sorted(FAMILY + DIVERSE_FAMILY + ADDITIONS)
TMR = ROOT / 'tmr' / 'reviewed-given.tdl'
OUTPUT = ROOT / 'name-homographs.tdl'


def validate(archive):
    from collections import Counter
    import re
    import csv
    import gzip
    from news_family_names import FAMILIES
    data = archive.with_name('familynames.csv.gz')
    verify(data, FAMILIES)
    with gzip.open(data, 'rt', encoding='utf8') as src:
        if not (set(DIVERSE_FAMILY) | REVIEW.keys()).issubset({r['Name'] for r in csv.DictReader(src)}):
            raise ValueError('Missing Wikidata family spelling')
    verify(archive, NEWS)
    base = (ROOT / 'scripts/news_family_names.tsv').read_text(encoding='utf8')
    families = set(DIVERSE_FAMILY) | REVIEW.keys() | {row.split()[0] for row in base.splitlines()}
    given = given_names()
    # Count each spelling at most once per distinct line, including
    # lines on which several people share a surname.
    from news_family_names import PAIR, CONTINUATION
    capital = re.compile(r'(?<![\w-])[A-ZÄÖÜ][^\W\d_]{3,}(?![\w-])')
    contexts, totals = Counter(), Counter()

    def lines():
        for text in dict.fromkeys(training(archive)):
            found = set(capital.findall(text)).intersection(REVIEW)
            totals.update(found)
            if found:
                contexts.update({m[2] for m in PAIR.finditer(text)
                                 if m[2] in found and m[1] in given and m[1] != m[2]
                                 and not CONTINUATION.match(text, m.end(2))})
            yield text

    lower, pairs = evidence(lines(), families, given)
    for last, policy in REVIEW.items():
        firsts = {first for first in pairs[last] if first in given
                  and first != last and lower[first.lower()] < 10}
        if len(firsts) < 2 or lower[last.lower()] >= 10 or contexts[last] < 2:
            raise ValueError(f'Check name evidence for {last}')
        if policy == 'register' and 3*contexts[last] < totals[last]:
            raise ValueError(f'Check relative surname frequency for {last}')
    reviewed = {(first, last) for last in qualified(lower, pairs)
                for first, n in pairs[last].items()
                if n >= 4 and first in given and first != last and lower[first.lower()] < 10}
    # A given name can recur with many different surnames without
    # a single prominent bearer. Never infer free name status from this.
    diverse = set()
    for first in GIVEN:
        if first not in given or lower[first.lower()] >= 10:
            continue
        counts = [v[first] for last, v in pairs.items()
                  if first in v and first != last and lower[last.lower()] < 10]
        if len(counts) >= 6 and sum(n >= 2 for n in counts) >= 2:
            diverse.add(first)
    for last in DIVERSE_FAMILY:
        contexts = {first for first in pairs[last]
                    if first in given and first != last and lower[first.lower()] < 10}
        if len(contexts) < 4:
            raise ValueError(f'Insufficient given-name diversity for {last}')
    for pos, forms in enumerate((GIVEN, set(FAMILY) - set(DIVERSE_FAMILY) - set(ADDITIONS))):
        missing = set(forms) - {p[pos] for p in reviewed}
        if pos == 0:
            missing -= diverse
        if missing:
            raise ValueError(f'Missing independent name evidence for {sorted(missing)}')


def render():
    yield ';;; Bound name components, generated by scripts/name_homographs.py.'
    yield ';;; Family names from Wikidata via https://names.toolforge.org/ (CC0).'
    yield ';;; Independent 2022 co-occurrence evidence. No free nominal use.'
    for role, words in [('given', GIVEN), ('family', FAMILY)]:
        if words != sorted(set(words)):
            raise ValueError(f'Unsorted {role} inventory')
        for word in words:
            if not word.isalpha() or not word.istitle():
                raise ValueError(word)
            kind = 'supported' if role == 'family' and REVIEW.get(word) == 'register' else 'bound'
            yield f'''homograph-{role}-{word.lower()} := {kind}-{role}-component-le &
 [ MORPH.LIST.FIRST.STEM < "{word}" >, SYNSEM.LKEYS.KEYTAG "{word}" ].'''


if __name__ == '__main__':
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('--archive', type=Path)
    parser.add_argument('--write', action='store_true')
    args = parser.parse_args()
    if args.archive:
        validate(args.archive)
    text = '\n'.join(render())+'\n'
    from registered_names import render_rule
    mapping = (';;; Reviewed given names require an adjacent surname. Generated by scripts/name_homographs.py.\n'
               'reviewed_given_tmr := ' + render_rule(GIVEN).replace('registered_given_ne', 'reviewed_given_ne'))
    if args.write:
        TMR.write_text(mapping, encoding='utf8')
        OUTPUT.write_text(text, encoding='utf8')
    if OUTPUT.read_text(encoding='utf8') != text or TMR.read_text(encoding='utf8') != mapping:
        parser.error('Regenerate with --write')
    print(len(GIVEN), 'given and', len(FAMILY), 'family forms')
