"""Recover common nouns hidden by independently listed proper names.

The review fixes one ordinary count sense, gender and semantic sort. A
spelling match alone never converts a name. Inflection is compiled with
the other dictionary paradigms by reviewed_paradigms.py.
"""
from collections import Counter
import re

GROUPS = {
    ('m', 'human'): 'Protagonist Macher Bäcker Bläser Steinmetz Kurier Schneider Müller Scheich',
    ('f', 'human'): 'Nonne Lady',
    ('m', 'animal'): 'Fuchs Pinguin Falke Hirsch Stier Marder Puma Wels',
    ('f', 'animal'): 'Meise',
    ('m', 'nongeo_location'): 'Bach Forst Boulevard Tümpel',
    ('n', 'nongeo_location'): 'Hostel',
    ('m', 'geo_location'): 'Kanton',
    ('f', 'geo_location'): 'Volksrepublik',
    ('f', 'institution'): 'Raiffeisenbank',
    ('n', 'institution'): 'Landeskriminalamt',
    ('m', 'vehicle'): 'Bagger Van',
    ('m', 'thing'): 'Hammer Strauch Becher Keil Dynamo',
    ('f', 'thing'): 'Krone Faust Leuchte Linde Muschel Birke Leine Armbrust',
    ('n', 'thing'): 'Siegel Aquarium Monument',
    ('m', 'situation'): 'Sprint Crash Tornado',
    ('n', 'situation'): 'Derby',
    ('m', 'abstract'): 'Eid',
    ('f', 'abstract'): 'Marge Baumart Population Doku',
    ('n', 'abstract'): 'Novum',
    ('m', 'anything'): 'Keim Trumpf',
}
SENSES = {word: dict(gender=gender, sort=sort, predicate=f'_{word.lower()}_n_rel')
          for (gender, sort), words in GROUPS.items() for word in words.split()}


def lexemes(paradigms, sources):
    yield ';;; Generated from scripts/appellatives.py by reviewed_paradigms.py.\n'
    for word, row in sorted(SENSES.items()):
        types = sources.get(word)
        if not types or not all(t.startswith('proper-noun') for t in types):
            raise ValueError(f'Check the existing entries for {word}')
        if paradigms[word][0] != 'both':
            raise ValueError(f'Expected both numbers for {word}')
        yield f'''
common-{word.lower()}-n := count-noun-le &
 [ MORPH.LIST.FIRST.STEM < "{word.lower()}" >,
   SYNSEM.LKEYS [ --SUBJOPT -, KEYAGR c-n-{row["gender"]},
                 KEYREL "{row["predicate"]}", KEYSORT {row["sort"]}, MCLASS nclass-dict ],
   TOKENS.+LIST *native-trait-list* ].
'''


def evidence(texts, paradigms):
    """Count lines with a distinct plural form or indefinite determiner."""
    plurals = {}
    for w in SENSES:
        for form, rule, _ in paradigms[w][1]:
            if rule.endswith('-p') and form != w.lower():
                plurals.setdefault(form.capitalize(), set()).add(w)
    nouns = re.compile(r'(?<![\w-])[A-ZÄÖÜ][a-zäöüß]+(?![\w-])')
    articles = re.compile(r'(?i:\b(k?ein(?:e[nmrs]?)?)) ([A-ZÄÖÜ][a-zäöüß]+)\b')
    forms = dict(m={'ein','einen','einem','eines'}, f={'eine','einer'}, n={'ein','einem','eines'})
    counts = Counter()
    for text in texts:
        found = {w for x in nouns.findall(text) for w in plurals.get(x, ())}
        for article, word in articles.findall(text):
            if word in SENSES and article.lower().lstrip('k') in forms[SENSES[word]['gender']]:
                found.add(word)
        counts.update(found)
    return counts
