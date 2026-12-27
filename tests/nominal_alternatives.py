"""Subject agreement and individual reference in nominal alternatives."""
import re
from coord_root import SENTENCE_ROOTS
from questions import linked
from pnc import quantified

SINGULAR = [
    'Der Vater oder die Mutter kommt.', 'Vater oder Mutter kommt.',
    'Der Mann oder die Frau schläft.', 'Heute kommt Vater oder Mutter.',
    'Vater oder Tochter schläft.', 'Er oder sie schläft.', 'Hund oder Katze schläft.',
    'Ein Mann oder eine Frau kommt.', 'Der Arzt oder die Ärztin kommt.',
    'Anna oder Peter kommt.', 'Vater oder Tochter schlafe.',
]
PLURAL = [
    'Mutter oder Kinder schlafen.', 'Kinder oder Mutter schlafen.',
    'Der Vater oder die Mutter kommen.', 'Vater oder Mutter kommen.',
    'Männer oder Frauen schlafen.', 'Die Männer oder die Frauen schlafen.',
    'Zwei Männer oder eine Frau schlafen.', 'Der Mann oder die Kinder kommen heute.',
    'Anna oder Peter kommen.', 'Wir oder sie kommen.',
]
LINKS = {
    'Vater oder Mutter kommt.': ('vater', 'mutter', '_kommen_v_n-sein_rel', 'ARG1'),
    'Vater oder Mutter kommen.': ('vater', 'mutter', '_kommen_v_n-sein_rel', 'ARG1'),
    'Er wählt Haus oder Wohnung.': ('haus', 'wohnung', '_wählen_v_n-a-haben_rel', 'ARG2'),
    'Er hilft Vater oder Mutter.': ('vater', 'mutter', '_helfen_v_n-d-haben_rel', 'ARG2'),
    'Sie hilft Mann oder Jungen.': ('mann', 'junge', '_helfen_v_n-d-haben_rel', 'ARG2'),
}
POSITIVE = [
    'Er braucht Text oder Bild.', 'Er sucht Haus oder Wohnung.',
    'Er kommt mit Hund oder Katze.', 'Er kommt mit Vater oder Mutter.',
    'Er wohnt in Haus oder Wohnung.', 'Er sieht den Mann oder die Frau.',
    'Er arbeitet, oder?', 'Er trinkt Wasser oder Wein.', 'Er kauft Brot oder Milch.',
    'Er ist Lehrer oder Arzt.', 'Vater und Mutter kommen.', 'Er kommt mit Bus oder Bahn.',
]
NEGATIVE = [
    'Mutter oder Kinder schläft.', 'Kinder oder Mutter schläft.',
    'Ein Mann oder zwei Frauen schläft.', 'Zwei Männer oder eine Frau schläft.',
    'Die Männer oder die Frauen schläft.', 'Ein Mann oder eine Frau schläfst.',
    'Vater oder Mutter kommst.', 'Vater und Mutter kommt.', 'Wir oder er kommt.',
    'Der Vater und die Mutter kommt.', 'Sie hilft Mann oder Junge.',
    'Er sieht der Mann oder Frau.', 'Er sieht den Mann oder Frau.',
    'Er sieht Hund oder die Katze.', 'Er sieht Hund, oder Katze.',
]
SENTENCES = list(dict.fromkeys([*SINGULAR, *PLURAL, *LINKS, *POSITIVE, *NEGATIVE]))


def valid_pair(line, text):
    left, right, verb, slot = LINKS[text]
    predicates = [f'_{name}_n_rel' for name in (left, right)] + ['_oder_coord_rel']
    if ' oder-bare-pair ' not in line or not linked(line, verb, slot, predicates[-1]):
        return False
    if not all(quantified(line, p) for p in predicates):
        return False
    indices = [re.search(re.escape(p) + r'"<[^>]+> LBL: h\d+ ARG0: (x\d+)', line)[1]
               for p in predicates]
    a, b, g = indices
    return len(set(indices)) == 3 and re.search(
        rf'"_oder_coord_rel"<[^>]+> LBL: h\d+ ARG0: {g}\b[^>]*?'
        rf'L-INDEX: {a}\b[^>]*?R-INDEX: {b}\b', line, re.I)


def run(parse, ace, image):
    rows = parse(ace, image, SENTENCES, roots=SENTENCE_ROOTS, trees=True)
    for text, items in zip(SENTENCES, rows):
        if bool(items) != (text not in NEGATIVE):
            yield f'{text} Wrong acceptability.'
        if text in LINKS and not any(valid_pair(r, text) for r in items):
            yield f'{text} Indices of the alternatives or their quantifiers lost.'
        if text in PLURAL or text in SINGULAR:
            num = 'pl' if text in PLURAL else 'sg'
            # In a plural imperative headed by kommt, the disjunction
            # can instead realize the dative ARG2 of a different entry.
            subjects = []
            for line in items:
                match = re.search(r'"_oder_coord_rel"<[^>]+> LBL: h\d+ ARG0: (x\d+)', line)
                if match and re.search(rf'\bARG1: {match[1]}\b', line):
                    subjects.append((match[1], line))
            if not subjects or not all(re.search(rf'\b{idx} \[ x [^]]*NUM: {num}\b', line)
                                       for idx, line in subjects):
                yield f'{text} Expected {num} agreement on the disjunction.'
        if text == 'Vater oder Tochter schlafe.' and any('MOOD: subjunctive' not in r for r in items):
            yield f'{text} Only the third-person subjunctive is licensed.'
        if text in ('Er wählt Haus oder Wohnung.', 'Er sieht den Mann oder die Frau.') and len(items) != 1:
            yield f'{text} Redundant agreement choices on an object.'
