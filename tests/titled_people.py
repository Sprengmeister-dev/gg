"""Check the name, title, inflection and semantic head independently."""
from pathlib import Path
import re
import sys

sys.path.insert(0, str(Path(__file__).resolve().parents[1]))
from scripts import occupation_titles as titles

PAIRS = {}
for title in titles.TITLES:
    given = 'Anna' if title.endswith('in') else 'Peter'
    PAIRS[f'{title} {given} Müller schläft.'] = (title, given, 'Müller')
PAIRS.update({
    'Flughafen-Geschäftsführer Lars Redeligx schläft.': ('Geschäftsführer', 'Lars', 'Redeligx'),
    'US-Präsident Joe Biden schläft.': ('Präsident', 'Joe', 'Biden'),
    'Telekom-Chef Hans Müller schläft.': ('Chef', 'Hans', 'Müller'),
    'Bundespräsident Frank-Walter Steinmeier schläft.': ('Bundespräsident', 'Frank-Walter', 'Steinmeier'),
    'Präsident Barack Obama schläft.': ('Präsident', 'Barack', 'Obama'),
})
REQUIRED = {
    'Jodie Kelley schläft.': ('registered-first-name', 'CARG: "Jodie"', 'CARG: "Kelley"'),
    'Jodie Foster schläft.': ('personal-name-after-guess', ' news-family-', 'CARG: "Jodie"', 'CARG: "Foster"'),
    'Gigi Birofio schläft.': ('registered-first-name', 'CARG: "Gigi"', 'CARG: "Birofio"'),
    'Hipolito Mora schläft.': ('registered-first-name', 'CARG: "Hipolito"', 'CARG: "Mora"'),
    'Er kennt Jayden Zwickelmann.': ('registered-first-name', 'CARG: "Jayden"', 'CARG: "Zwickelmann"'),
    'Eine Hauptrolle übernimmt Jodie Foster.': ('personal-name-after-guess', ' news-family-', 'CARG: "Jodie"', 'CARG: "Foster"'),
    'Torsten Burrichter schläft.': ('registered-first-name', 'CARG: "Torsten"', 'CARG: "Burrichter"'),
    'Hierfür verdient Torsten Burrichter meinen besonderen Respekt.': ('registered-first-name',),
    'Er kennt Torsten Burrichter.': ('registered-first-name',),
    'Frau Mitterrand schläft.': ('titel-name-rule', 'GEND: f ]'),
    'Herr Mitterrand schläft.': ('titel-name-rule', 'GEND: m ]'),
    'Frau Doktor Luger schläft.': ('anrede-titel-name-rule', 'GEND: f ]'),
    'Herr Doktor Luger schläft.': ('anrede-titel-name-rule', 'GEND: m ]'),
    'Präsident Obama schläft.': ('titel-name-rule', '-human'),
    'Frau Alfeld schläft.': ('titel-name-rule', 'GEND: f ]'),
    'Frau Müller schläft.': ('titel-name-rule', 'GEND: f ]'),
    'Frau Anne-Marie Schmidt schläft.': ('titel-name-rule', 'CARG: "Anne-Marie"', 'paired_given_name'),
    'Frau Anna-Maria schläft.': ('titel-name-rule', 'CARG: "Anna-Maria"'),
    'Hans-Peter Müller schläft.': ('hans-peter-ne', 'CARG: "Hans-Peter"'),
    'Karl-Heinz Müller schläft.': ('karl-heinz-ne', 'CARG: "Karl-Heinz"'),
    'Herr Müller schläft.': ('titel-name-rule', 'GEND: m ]'),
    'Ich helfe Präsident Müller.': ('titel-name-rule',),
    'Ich kenne Präsident Müller.': ('titel-name-rule',),
    'Professor Müllers Buch ist interessant.': ('titel-name-rule', 'np-to-det', 'poss_rel'),
    'Frau Professor Müller schläft.': ('anrede-titel-name-rule',),
    'Das Buch des Professors Müller ist interessant.': ('_buch_n_rel',),
    'Die Aach fließt.': ('CARG: "Aach"',),
    'Er kommt aus Alfeld.': ('CARG: "Alfeld"',),
    'Frau Sally und die Kinder schlafen.': ('titel-name-rule', 'coord-comp-non-v'),
    'Peter geht mit Frau Müller und den Kindern.': ('titel-name-rule', 'coord-comp-non-v'),
    'Barack Obama schläft.': ('personal-name-after-guess', 'CARG: "Barack"', 'CARG: "Obama"'),
    'Barack Obamas Buch ist interessant.': ('personal-name-after-guess', 'px-poss_infl_rule', 'poss_rel'),
    'Er kennt Barack Obama.': ('personal-name-after-guess', 'CARG: "Obama"'),
}
ORDINARY = [
    'Der Trainer Hans Müller schläft.', 'Die Trainerin Anna Müller schläft.',
    'Der Trainer schläft.', 'Der Flughafen-Geschäftsführer schläft.',
    'Der Telekom-Chef schläft.', 'Der US-Präsident schläft.',
]
BAD = [
    'Jodie Frau schläft.', 'Jodie Buch schläft.', 'Jack Tisch schläft.',
    'Predictive Maintenance schläft.', 'Social Media schläft.', 'Augmented Reality schläft.',
    'Trainer schläft.', 'Trainerin schläft.', 'US-Präsident schläft.',
    'Die Trainerin Anna Müller schlafen.', 'Der Trainerin schläft.',
    'Präsidenten Müller schläft.', 'Trainern Müller schläft.',
    'Ich helfe den Trainer Müller.', 'Ich sehe dem Trainer Müller.',
    'Ich sehe trainer Hans Müller.', 'Ich sehe Trainer hans Müller.',
    'Ich sehe Trainer Hans müller.', 'Trainer Haus schläft.',
    'Trainer Berlin schläft.', 'Präsident Deutschland schläft.',
    'Professors Müller Buch ist interessant.', 'Professor Müller Buch ist teuer.',
    'Barack Zymrax schläft.', 'Barack Berlin schläft.', 'Barack Buch ist interessant.',
    'Präsident Barack Buch ist interessant.',
]
SENTENCES = [*PAIRS, *REQUIRED, *ORDINARY, *BAD]


def shares_name(row, title, given, family):
    ep = re.search(fr'"_{title.lower()}_n_rel"<[^>]+> LBL: (h\d+) ARG0: (x\d+)', row)
    if not ep:
        return False
    label, person = ep.groups()
    first = re.search(fr'CARG: "{given}" ARG0: (x\d+)', row)
    return (first and f'LBL: {label} CARG: "{family}" ARG0: {person} ' in row
            and re.search(fr'"compound_rel"<[^>]+> LBL: {label} ARG1: {person} .*?ARG2: {first[1]} ', row)
            and re.search(fr'"_schlafen_[^"]+"<[^>]+> LBL: h\d+ ARG1: {person} ', row))


def check(rows):
    if (Path(__file__).resolve().parents[1]/'occupation-titles.tdl').read_text() != titles.render():
        yield 'Regenerate occupation-titles.tdl'
    for text, readings in zip(SENTENCES, rows):
        if text in BAD:
            if readings:
                yield f'{text} Unlicensed title or name.'
            continue
        if not readings:
            yield f'{text} Missing analysis.'
            continue
        if text.startswith('Barack Obamas ') and any('n-mod-gen-' in r for r in readings):
            yield f'{text} Given name heads a possessive.'
        if '-' in text and text in REQUIRED and len(readings) != 1:
            yield f'{text} Duplicated hyphenated name.'
        if text in ORDINARY:
            if any('title-name-rule' in r or 'titel-name-rule' in r for r in readings):
                yield f'{text} Article combined with the bare title construction.'
        elif text in REQUIRED:
            if not any(all(k in r for k in REQUIRED[text]) for r in readings):
                yield f'{text} Missing {REQUIRED[text]}.'
        else:
            rule = 'compound-title-name-rule' if '-' in text.split()[0] else 'titel-name-rule'
            if not any(rule in r and 'occupation-' in r and shares_name(r, *PAIRS[text]) for r in readings):
                yield f'{text} Missing shared referent and label.'
            if any('np-to-det' in r or 'poss_rel' in r for r in readings):
                yield f'{text} Unmarked name treated as possessive.'
