"""Check the actual predicate and agreement of the repaired noun entries."""
import csv
from pathlib import Path
import re

from coord_root import SENTENCE_ROOTS

ROOT = Path(__file__).resolve().parents[1]
LEXICON = (ROOT / 'lexicon.tdl').read_text(encoding='utf8')
PLURALS = dict(re.findall(r'STEM < "([\w-]+)" >,\s+SYNSEM.LKEYS \[ [^\]]*?KEYAGR c-p-g,'
                          r'\s+KEYREL "([^"]+)"[^\]]*MCLASS nclass-invariant-pl ', LEXICON))
if len(PLURALS) != 54:
    raise ValueError('Check the inventory of invariant plural forms')
with (ROOT/'scripts/reviewed_paradigms.tsv').open(encoding='utf8') as source:
    GENDERS = {r['word']: (r['gender'], r['predicate']) for r in csv.DictReader(source, delimiter='\t')}
ARTICLES = {'m': ('Der', 'den'), 'f': ('Die', 'die'), 'n': ('Das', 'das')}
WEAK = {'Drogenkonsument': 'Drogenkonsumenten', 'Erzrivale': 'Erzrivalen',
        'Hotelpage': 'Hotelpagen', 'Topathlet': 'Topathleten', 'Wunschkandidat': 'Wunschkandidaten'}
AVAILABLE = {}
REJECT = {}
for word, (gender, predicate) in GENDERS.items():
    for g, (nom, acc) in ARTICLES.items():
        target = AVAILABLE if g == gender else REJECT
        target[f'{nom} {word} ist wichtig.'] = predicate
        # Accusative 'die' can be plural even for a masculine or neuter
        # lemma (die Vorgänger, die Gewölbe). Force singular in this probe.
        article = 'eine' if acc == 'die' and g != gender else acc
        target[f'Er kennt {article} {WEAK.get(word, word)}.'] = predicate
    if word in WEAK:
        REJECT[f'Er kennt den {word}.'] = predicate
        AVAILABLE[f'Er hilft dem {WEAK[word]}.'] = predicate
for word, predicate in PLURALS.items():
    AVAILABLE[f'Die {word} sind wichtig.'] = predicate
    AVAILABLE[f'Er hilft den {word}.'] = predicate
    REJECT[f'Die {word} ist wichtig.'] = predicate
    REJECT[f'Die {word}en sind wichtig.'] = predicate
AVAILABLE.update({
    'Er kennt die Vorgänger.': '_vorgänger_n_rel',
    'Er kennt die Gewölbe.': '_gewölbe_n_rel',
    'Er kennt die Gelege.': '_gelege_n_rel',
    'Er kennt die Paddel.': '_paddel_n_rel',
    'Er kennt die Stundenkilometer.': '_stundenkilometer_n_rel',
    'Er kennt die Neuseeländer.': '_neuseeländer_n_rel',
    'Er kennt die Verhalten.': '_verhalten_n_rel',
    'Er sieht den Globus.': '_globus_n_rel',
    'Die Globen sind groß.': '_globus_n_rel',
    'Die Globusse sind groß.': '_globus_n_rel',
    'Die Nationalräte kommen.': '_nationalrat_n_rel',
    'Er hilft den Nationalräten.': '_nationalrat_n_rel',
    'Die Schwünge sind schön.': '_schwung_n_rel',
    'Die Verben sind wichtig.': '_verb_n_rel',
    'Die Stars sind wichtig.': '_star_n_rel',
    'Die Babys schlafen.': '_baby_n_rel',
    'Die Vorgänger kommen.': '_vorgänger_n_rel',
    'Die Jungs kommen.': '_jungs_n_rel',
    'Das Aus ist sicher.': '_aus_n_rel',
})
REJECT.update({
    'Er sieht den nationalrat.': '_nationalrat_n_rel',
    'Er kennt die allianz.': '_allianz_n_rel',
    'Er kennt das baby.': '_baby_n_rel',
    'Er hilft den Nationalräte.': '_nationalrat_n_rel',
    'Die Star sind wichtig.': '_star_n_rel',
    'Er sieht dem Globus.': '_globus_n_rel',
    'Die Jungs kommt.': '_jungs_n_rel',
    'Das Nationalrat ist groß.': '_nationalrat_n_rel',
})
SENTENCES = list(AVAILABLE)+list(REJECT)


def run(parse, ace, image):
    rows = parse(ace, image, SENTENCES, roots=SENTENCE_ROOTS, trees=True)
    for text, rs in zip(SENTENCES, rows):
        pred = AVAILABLE.get(text, REJECT.get(text))
        n = sum(f'"{pred}"' in r for r in rs)
        if text in AVAILABLE and not n:
            yield f'{text} No analysis with {pred}.'
        elif text in REJECT and n:
            yield f'{text} Wrong case, gender or number with {pred}.'
