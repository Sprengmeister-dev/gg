"""Check productive additive bare lists, selection, case and punctuation."""
import re

from coord_root import SENTENCE_ROOTS
from pnc import quantified
from questions import linked

ROLES = {
    'Er sieht Hund, Katze und Maus.': ('hund', 'katze', 'maus', '_sehen_v_n-a-haben_rel', 'ARG2'),
    'Mutter, Vater und Kind schlafen.': ('mutter', 'vater', 'kind', '_schlafen_v_n-haben_rel', 'ARG1'),
    'Er hilft Vater, Mutter und Kind.': ('vater', 'mutter', 'kind', '_helfen_v_n-d-haben_rel', 'ARG2'),
}
POSITIVE = [
    'Er sieht Hund, Katze, Maus und Pferd.',
    'Er sieht Hund, Katze, Maus, Pferd und Kuh.',
    'Er spielt mit Hund, Katze und Maus.',
    'Er hilft Mutter, Vater und Kindern.',
    'Mit Vater, Mutter und Kind kommt er.',
    'Garten, Haus und Garage sind teuer.',
    'Vater, Mutter und Kinder schlafen.',
    'Er sieht Hut, Buch und Katze.',
    'Vater, Mutter und Kind schlafen.',
    'Wir verkaufen Haus, Garten und Garage.',
]
NEGATIVE = [
    'Mutter, Vater und Kind schläft.', 'Er sieht Junge, Mutter sowie Kind.',
    'Er sieht Junge, Hund sowie Katze.', 'Er sieht Junge, Vater sowie Mutter.',
    'Er sieht Hund.', 'Er sieht Hund Katze und Maus.',
    'Er sieht Hund, Katze, und Maus.', 'Er sieht Hund, Katze und.',
    'Er sieht der Hund, Katze und Maus.', 'Er sieht Hund, die Katze und Maus.',
    'Er hilft Junge, Vater und Mutter.', 'Er hilft Vater, Junge und Mutter.',
    'Er hilft Vater, Mutter und Junge.', 'Er hilft Mutter, Vater und Kinder.',
    'Er spielt mit Hund, Katze und Junge.', 'Er sieht Hund, Katze und die Maus.',
]
CONTROLS = {
    'Er sieht Hund und Katze.': 1, 'Peter sah Frauen, Männer und Kinder.': 2,
    'Er sah den Hund, die Katze und das Pferd.': 2, 'Peter, Maria und Hans schlafen.': 2,
    'Er spielt, singt und tanzt.': 1, 'Er sieht den Mann sowie die Frau.': 1,
}


def case_matrix():
    # Strong nouns obscure oblique case. Move a weak noun through all
    # three slots and let the verb independently select ACC or DAT.
    # Nominative Jungen would also be a legitimate plural.
    for left in ('Vater', 'Kind', 'Hund', 'Mann', 'Katze', 'Haus', 'Buch', 'Pferd'):
        for right in ('Mutter', 'Frau', 'Tochter', 'Maus'):
            for frame in ('Er hilft {}.', 'Er sieht {}.'):
                for slot in range(3):
                    for valid, form in ((True, 'Soldaten'), (False, 'Soldat')):
                        words = [left, right]
                        words.insert(slot, form)
                        yield frame.format('{}, {} und {}'.format(*words)), valid


CASES = dict(case_matrix())
SENTENCES = list(ROLES) + POSITIVE + NEGATIVE + list(CONTROLS) + list(CASES)


def connected(mrs, a, b, c, verb, role):
    group = 'implicit_coord_rel'
    pair = '_und_coord_rel'
    a, b, c = [f'_{w}_n_rel' for w in (a, b, c)]
    names = [a, b, c, group, pair]
    if not linked(mrs, verb, role, group) or not all(quantified(mrs, name) for name in names):
        return False
    refs = {n: re.search(re.escape(n) + r'"<[^>]+> LBL: h\d+ ARG0: (x\d+)', mrs)[1]
            for n in names}
    if len(set(refs.values())) != len(names):
        return False
    for name, left, right in [(group, a, pair), (pair, b, c)]:
        if not re.search(re.escape(name) + r'"<[^>]*>[^>]*?L-INDEX: ' + refs[left] +
                         r'\b[^>]*?R-INDEX: ' + refs[right] + r'\b', mrs, re.I):
            return False
    return True


def run(parse, ace, image):
    rows = parse(ace, image, SENTENCES, roots=SENTENCE_ROOTS, trees=True)
    for text, readings in zip(SENTENCES, rows):
        if text in CASES:
            hit = any(' bare-series ' in r for r in readings)
            if hit != CASES[text] or bool(readings) != CASES[text]:
                yield f'{text} Wrong oblique inflection in enumeration.'
        elif text in NEGATIVE:
            if readings:
                yield f'{text} Unexpected reading.'
        elif text in CONTROLS:
            if len(readings) != CONTROLS[text] or any(' bare-series ' in r for r in readings):
                yield f'{text} Ordinary coordination changed.'
        else:
            if len(readings) != 1 or readings[0].count(' bare-series ') != text.count(','):
                yield f'{text} Expected one right-branching list, got {len(readings)} readings.'
            elif text in ROLES and not connected(readings[0].split(' ; ')[0], *ROLES[text]):
                yield f'{text} Check argument and member indices or quantifier scope.'
