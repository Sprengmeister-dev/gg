"""Check grammatical roles in ACE derivations of nominal and verbal readings."""
from itertools import product
import re

from questions import linked

TARGET = 'Peter lief schneller.'
GRID = [f'Peter {verb} {adv}.' for verb, adv in product(
    'lief läuft las liest schrieb schreibt sah sieht fuhr fährt isst trinkt hilft zahlt kauft gewinnt'.split(),
    'schneller langsamer später schöner leichter ruhiger lauter'.split())]
SIMPLE = [
    'Maria lief schneller.', 'Schneller lief Peter.', 'Er lief schneller.',
    'Der Mann lief schneller.', 'Das Kind lief schneller.', 'Die Frau lief schneller.',
    'Sie lief schneller.', 'Sie liefen schneller.', 'Lief Peter schneller?',
    'Peter lief schneller als der Mann.', 'Peter lief schneller als die Männer.',
]
EXTENDED = ['Peter ist schneller gelaufen.', 'Ich glaube, dass Peter schneller lief.',
            'Peter lief heute schneller.', 'Peter und Maria liefen schneller.']
NEGATIVE = [
    'Den Mann lief schneller.', 'Ihn lief schneller.', 'Den Marathon lief schneller.',
    'Peter lief den Mann.', 'Peter lief den Hund.', 'Peter lief Maria.',
    'Peter lief mich.', 'Peter lief dich.', 'Peter lief uns.', 'Peter lief euch.',
    'Peter lief den Hund schön.', 'Peter lief Maria schneller.',
    'Peter läuft sich.', 'Die Bauern laufen sturm.',
]
COURSES = ['Peter lief ' + x + '.' for x in (
    'einen Marathon', 'eine Runde', 'die Strecke', 'den Weg', 'zehn Kilometer',
    'einen Rekord', 'Bestzeit', 'ihn')] + ['Den Marathon lief Peter.']
RESULTS = {
    'Peter lief den Hund müde.': ('_müde_a_rel', '_hund_n_rel'),
    'Peter läuft sich warm.': ('_warm_a_rel', '_pron_n_refl_rel'),
    'Peter hat sich warm gelaufen.': ('_warm_a_rel', '_pron_n_refl_rel'),
    'Peter lief sich gesund.': ('_gesund_a_rel', '_pron_n_refl_rel'),
}
ELLIPSES = [
    'Er trinkt roten und sie trinkt weissen.', 'Er trinkt roten und sie trinkt weißen.',
    'Er trinkt roten Wein und sie trinkt weißen.', 'Er trinkt roten Wein und weißen.',
    'Mir schmeckt roter.', 'Grüner Tee hilft und schwarzer hilft auch.',
    'Grüner Tee hat Koffein und schwarzer hat Koffein.',
    'Peter sah den schnellen.', 'Der schnellere liest ein Buch.',
    'Er kauft Neues.', 'Er kauft etwas Frisches.', 'Ein Kranker lief schneller.',
]
CONTROLS = [
    'Peter ist müde und hungrig.', 'Peter ist hungrig und müde.',
    'Peter ist krank oder traurig.', 'Das Wasser ist warm und klar.',
    'Ein Schneller lief.', 'Ein schneller lief.', 'Peter sah Alte.',
    'Kranke lesen Bücher.', 'Peter hilft Kranken.', 'Laut der Zeitung schläft er.', 'Andere laufen schneller.', 'Der Sturm kommt.', 'Sturm schläft.',
]
IDIOM = ['Die Bauern laufen Sturm.', 'Die Bauern liefen Sturm.',
         'Die Bauern laufen Sturm, wenn sie solche Sätze hören.']
SENTENCES = GRID + SIMPLE + EXTENDED + NEGATIVE + COURSES + list(RESULTS) + ELLIPSES + CONTROLS + IDIOM


def check(rows):
    results = dict(zip(SENTENCES, rows))
    for text, readings in results.items():
        if bool(readings) == (text in NEGATIVE):
            yield f'{text} Unexpected reading count {len(readings)}.'
    for text in [TARGET] + SIMPLE:
        if len(results[text]) != 1:
            yield f'{text} Expected one reading.'
    for text in GRID + SIMPLE + EXTENDED:
        readings = results[text]
        if (not any('"comp_rel"' in r for r in readings)
                or any('empty-noun-modifier-rule' in r for r in readings)):
            yield f'{text} Lost the comparative or introduced an empty head.'
    for row in results[TARGET]:
        if not (linked(row, '_laufen_v_n-sein_rel', 'ARG1', 'named_rel')
                and linked(row, '_schnell_a_rel', 'ARG1', '_laufen_v_n-sein_rel')
                and linked(row, 'comp_rel', 'ARG1', '_schnell_a_rel')):
            yield f'{TARGET} Expected Peter as runner and the degree on the manner.'
    for text in COURSES:
        if not any(' laufen-v-4891 ' in r for r in results[text]):
            yield f'{text} Lost the course reading.'
    for text, (state, patient) in RESULTS.items():
        for row in results[text]:
            mrs = row.partition(' ; ')[0]
            if '--MOTION-RESULT' in mrs:
                yield f'{text} Private selection feature in exported MRS.'
            handle = re.search(r'"_laufen_v_result-haben_rel"<[^>]+>[^]]*?ARG2: (h\d+)', mrs)
            label = re.search(r'"' + state + r'"<[^>]+> LBL: (h\d+)', mrs)
            if not (handle and label and handle[1] != label[1]
                    and f'{handle[1]} qeq {label[1]}' in mrs
                    and linked(row, state, 'ARG1', patient)):
                yield f'{text} Check the result, scope and affected participant.'
    for text in ELLIPSES:
        if not any('abstr_nom_rel' in r for r in results[text]):
            yield f'{text} Lost the nominal reading.'
    for text in IDIOM:
        if any(' sturm-laufen ' not in r or ' sturm-ne ' in r for r in results[text]):
            yield f'{text} Wrong lexical analysis of Sturm.'
