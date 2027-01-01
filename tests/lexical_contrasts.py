"""Check morphology, phrase structure, government and restrictive alternatives."""
from pathlib import Path
import re
from coord_root import SENTENCE_ROOTS

ROOT = Path(__file__).resolve().parents[1]
# Audited against the perfect paradigms of the pinned dictionary.
# A different frame for the same lemma must not conceal a faulty stem.
PARTICIPLES = {
    "beherzigen-tr": ("beherzig", "beherzigt"),
    "erdulden-tr": ("erduld", "erduldet"),
    "indizieren-tr": ("indizier", "indiziert"),
    "kauen-tr": ("kau", "gekaut"),
    "konfigurieren-tr": ("konfigurier", "konfiguriert"),
    "korrelieren-tr": ("korrelier", "korreliert"),
    "lackieren-ditr": ("lackier", "lackiert"),
    "lackieren-tr": ("lackier", "lackiert"),
    "trachten-nach-v-3409": ("tracht", "getrachtet"),
    "verdauen-tr": ("verdau", "verdaut"),
    "verhueten-intr": ("verhüt", "verhütet"),
    "versagen-f-v1": ("versag", "versagt"),
    "verspeisen-tr": ("verspeis", "verspeist"),
    "verspotten-tr": ("verspott", "verspottet"),
    "adaptieren-tr": ("adaptier", "adaptiert"),
    "dezimieren-tr": ("dezimier", "dezimiert"),
    "drohen-inf-raising": ("droh", "gedroht"),
    "drohen-inf-tsnlp": ("droh", "gedroht"),
    "duesen-v1": ("düs", "gedüst"),
    "gehorchen-tr-dat-var": ("gehorch", "gehorcht"),
    "illustrieren-trans": ("illustrier", "illustriert"),
    "kaschieren-tr": ("kaschier", "kaschiert"),
    "klassifizieren-tr": ("klassifizier", "klassifiziert"),
    "piepsen": ("pieps", "gepiepst"),
    "prophezeien-tr": ("prophezei", "prophezeit"),
    "rechtfertigen-v13": ("rechtfertig", "gerechtfertigt"),
    "sehnen-nach-v": ("sehn", "gesehnt"),
    "simulieren-tr": ("simulier", "simuliert"),
    "surfen-f": ("surf", "gesurft"),
    "verhoehnen-v": ("verhöhn", "verhöhnt"),
    "verjagen-tr": ("verjag", "verjagt"),
    "verkuendigen-tr": ("verkündig", "verkündigt"),
    "verstauen-tr": ("verstau", "verstaut"),
    "verwetten-scomp-np": ("verwett", "verwettet"),
    "warnen-inf-tsnlp": ("warn", "gewarnt"),
}


def check_entries():
    source = (ROOT / 'lexicon.tdl').read_text()
    for name, (stem, participle) in PARTICIPLES.items():
        block = source.partition('\n' + name + ' := ')[2].partition('].')[0]
        prefix = '+' if participle.startswith('ge' + stem) else '-'
        if (f'STEM < "{stem}" >' not in block or
                f'MCLASS vclass-reg_{prefix}g' not in block):
            yield f'{name} Check stem and participle {participle}.'


GOOD = {
    'Er beherzigt den Tipp.': '_beherzigen_v_',
    'Einen Tipp kann jeder beherzigen.': '_beherzigen_v_',
    'Er hat den Rat beherzigt.': '_beherzigen_v_',
    'Er hat den Schmerz erduldet.': '_erdulden_v_',
    'Sie kaut das Brot.': '_kauen_v_',
    'Sie hat das Brot gekaut.': '_kauen_v_',
    'Er hat die Suppe verspeist.': '_verspeisen_v_',
    'Er hat den Mann verspottet.': '_verspotten_v_',
    'Sie hat das Auto lackiert.': '_lackieren_v_',
    'Sie hat den Computer konfiguriert.': '_konfigurieren_v_',
    'Sie hat das Essen verdaut.': '_verdauen_v_',
    'Sie hat den Mann gewarnt.': '_warnen_v_',
    'Der Mann hat gedroht.': '_drohen_v_',
    'Das Kind hat gehorcht.': '_gehorchen_v_n-haben_rel',
    'Das Kind hat dem Mann gehorcht.': '_gehorchen_v_n-d-haben_rel',
    'Er ist gesurft.': '_surfen_v_n-sein_rel',
    'Er hat das Buch illustriert.': '_illustrieren_v_',
    'Sie hat das Problem kaschiert.': '_kaschieren_v_',
    'Er hat den Hund verjagt.': '_verjagen_v_',
    'Er hat das Geld verwettet.': '_verwetten_v_',
    'Er hat das Geld verstaut.': '_verstauen_v_',
    'Er hat gesurft.': '_surfen_v_',
    'Sie hat das Verfahren simuliert.': '_simulieren_v_',
    'Die Geschichte bewegt.': '_bewegen_v_impact_rel',
    'Er sticht zu.': '_zu+stechen_v_n-haben_rel',
    'Er hat zugestochen.': '_zu+stechen_v_n-haben_rel',
    'Der Akku ist leer.': '_akku_n_rel',
    'Die Akkus sind leer.': '_akku_n_rel',
    'Der Kombi ist neu.': '_kombi_n_car_rel',
    'Die Kombi ist neu.': '_kombi_n_rel',
    'Die Mall ist groß.': '_Mall_n_rel',
    'Die Malls sind groß.': '_Mall_n_rel',
    'Der Prospekt ist neu.': '_prospekt_n_rel',
    'Das Prospekt ist neu.': '_prospekt_n_rel',
    'Sie stellt keinen Prospekt dar.': '_dar+stellen_v_n-a-haben_rel',
    'Der Bauteil ist neu.': '_bauteil_n_rel',
    'Das Bauteil ist neu.': '_bauteil_n_rel',
    'Die Wegstrecke ist lang.': '_wegstrecke_n_rel',
    'Die Wegstrecken sind lang.': '_wegstrecke_n_rel',
    'Er sieht den irren Mann.': '_irre_a_rel',
    'Mit dabei war er.': 'mit-dabei-pred',
    'Immer wieder kommt er.': '_immer+wieder_a_rel',
    'Kurz darauf kam er.': '_kurz+darauf_a_rel',
    'Gleich daneben steht ein Haus.': '_gleich+daneben_a_rel',
    'Was für Männer schlafen?': 'wh_q_rel',
    'Was für Fotos werden gezeigt?': 'wh_q_rel',
    'Was für Bücher liest er?': 'wh_q_rel',
    'Was für Kindern hilft sie?': 'wh_q_rel',
    'Was für ein Mann schläft?': 'wh_q_rel',
    'Was für einen Mann sieht sie?': 'wh_q_rel',
    'Was für einem Mann hilft sie?': 'wh_q_rel',
    'Was für eine Frau kommt?': 'wh_q_rel',
    'Was für ein Kind schläft?': 'wh_q_rel',
    'Welche Kinder kommen?': 'wh_q_rel',
}
for first, seconds in (('kurz', 'davor danach zuvor'), ('gleich', 'darauf danach davor dahinter')):
    for second in seconds.split():
        GOOD[f'{first.title()} {second} kam er.'] = f'_{first}+{second}_a_rel'
BAD = [
    'Sie beherzigenen den Rat.', 'Er beherzigent den Rat.', 'Er hat den Rat gebeherzigt.',
    'Er hat den Rat beherzigent.', 'Er hat den Mann geverspottet.',
    'Er hat den Hund geverjagt.', 'Er hat das Brot geverdaut.',
    'Sie hat den Mann gewarntet.', 'Sie hat das Auto gelackiert.',
    'Die Akku ist leer.', 'Der Akkus ist leer.', 'Die Kombi sind neu.',
    'Der Mall ist groß.', 'Das Mall ist groß.', 'Der Wegstrecke ist lang.',
    'Er hat zu gestochen.', 'Er hat zugestecht.', 'Er sieht den irre Mann.',
    'Das Kind gehorcht den Mann.', 'Er hat dem Mann verwettet.',
    'Er hat gegehorcht.', 'Er hat das Geld geverwettet.',
    'Was für ein Mann kennst du?', 'Was für ein Mann siehst du?',
    'Was für Mann schläft?', 'Was für ein Männer schlafen?',
    'Was für einen Mann schläft?', 'Was für einem Mann sieht sie?',
    'Was für ein Mann hilft sie?', 'Was für Kindern kommen?',
    'Was für Männer kommt?', 'Was Für Männer kommen?', 'Was, für Männer kommen?',
    'Kurz Darauf kommt er.', 'Immer Wieder kommt er.', 'Mit Dabei ist er.',
]
SENTENCES = [*GOOD, *BAD]


def run(parse, ace, image):
    yield from check_entries()
    rows = parse(ace, image, SENTENCES, trees=True, roots=SENTENCE_ROOTS)
    for text, readings in zip(SENTENCES, rows):
        if text in BAD:
            if readings:
                yield f'{text} Unexpected reading.'
        elif not any(GOOD[text] in r for r in readings):
            yield f'{text} Missing {GOOD[text]}.'
