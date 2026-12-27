"""Nominal homographs missed by a category-blind initial word probe.

The manifest records the reviewed distribution. A shape match never
licenses a lexeme. Require the source's number paradigm and gender.
"""
GROUPS = {
    ('f','both','count'): '''
        Abfuhr Ablöse Ansage Auslese Ausrede Ausreise Beichte Bete Beuge Blase
        Bleiche Braue Brause Bremse Diagonale Durchfahrt Durchsage Eiche Einreise
        Fräse Groteske Hacke Handhabe Hocke Karre Kehre Kippe Klatsche Klaue
        Klinge Klinke Lache Lade Laute Legende Lehne Leihe Locke Naht Peitsche
        Pfeife Plage Posaune Quetsche Reibe Riefe Rinne Rotte Sage Sause
        Schalte Schenke Schere Scheuer Schiene Schleife Schleppe Schließe
        Schlinge Schmelze Schneide Schwemme Schwinge Schütte Senke Sperre
        Spreize Stiege Strebe Streife Taufe Trage Tränke Voraussage Vorhersage
        Vormacht Warft Warte Weide Zwinge
    ''',
    ('m','both','count'): '''
        Auflauf Ausguck Ausklang Auslauf Ausruf Ausschlag Bissen Bot Buchsbaum
        Busen Bürge Einband Einlauf Einschlag Fixer Geselle Inlineskate Koloss
        Loser Lotse Nachschlag Pfiff Problemlöser Rausschmiss Ritt Rochen
        Schmiss Spitzer Stresstest Trank Umriss Umstieg Unterstand Vorfahre
        Wischer Zubau Zuruf Übergriff
    ''',
    ('n','both','count'): '''
        Ass Gedeck Geleit Geläut Gemach Gemisch Gestell Gesuch Geweih Gewitter
        Mobile Puzzle Verlies Zuspiel Ödem
    ''',
    ('f','sg','mass'): 'Bräune Kühle Milde Rage Sahne Schwere Spucke Starre Untreue',
    ('m','sg','mass'): 'Ansporn Benimm Bewuchs Flachs',
    ('n','sg','mass'): '''
        Gebell Gebrumm Gebrüll Gefasel Geflüster Gegacker Geheul Gejammer
        Geklapper Gemecker Gemurmel Geplauder Gewimmel Gewühl Zutun
    ''',
}


def inventory():
    result = {}
    for group, members in GROUPS.items():
        for word in members.split():
            if word in result or not word.istitle():
                raise ValueError(word)
            result[word] = group
    return result


NOUNS = inventory()


def validate(audit, folder):
    from collections import defaultdict
    import csv
    from news_noun_audit import observe
    forms = defaultdict(set)
    with audit.open(encoding='utf8') as src:
        for row in csv.DictReader(src, delimiter='\t'):
            if row['form'] == row['lemma']:
                forms[row['lemma']].add(row['diagnosis'])
    de, en, hdt = observe(folder, set(NOUNS))
    for word, (gender, _, _) in NOUNS.items():
        if (not forms[word] or forms[word] - {'other','absent','name'} or
                de[word] != {gender} or en[word] != {gender} or hdt[word] - {gender}):
            raise ValueError(f'Check source, category and gender of {word}')
    print(len(NOUNS), 'reviewed noun paradigms')


if __name__ == '__main__':
    import argparse
    from pathlib import Path
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('profile', type=Path)
    parser.add_argument('sources', type=Path)
    args = parser.parse_args()
    validate(args.profile, args.sources)
