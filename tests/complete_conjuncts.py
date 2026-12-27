"""Independent auxiliary choice inside complete verb-second conjuncts."""
from coord_root import SENTENCE_ROOTS
from coord_series import predicates

LEFT = ['Peter schläft', 'Peter hat geschlafen', 'Peter kann müde sein',
        'Die Statistik kann es nicht sein']
RIGHT = ['Maria schläft', 'Maria hat geschlafen', 'Maria ist gekommen',
         'Maria wird schlafen', 'Maria ist Lehrerin', 'Maria ist Lehrerin geworden',
         'die Männer sind Lehrer geworden', 'sonst wären die Männer Lehrer geworden',
         'sonst wäre sie müde geworden', 'sonst hätte er geschlafen']
BASE = 'Peter kann müde sein und '
FRONTED = BASE + 'Maria hat die Frau geholfen.'
GOOD = [f'{left} und {right}.' for left in LEFT for right in RIGHT]
GOOD += [f'Peter schläft – {right}.' for right in RIGHT] + [FRONTED]
BAD = [BASE + right + '.' for right in [
    'Maria hat schlafen', 'Maria geschlafen', 'Maria haben geschlafen',
    'die Männer hat geschlafen', 'Maria den Mann hilft', 'Maria geholfen hat',
    'Maria ist gekommen sind', 'Maria es gelesen hat', 'Maria hat dem Mann gesehen',
    'er hat die Frau geholfen',
]]
SENTENCES = GOOD + BAD


def run(parse, ace, image):
    rows = parse(ace, image, SENTENCES, roots=SENTENCE_ROOTS, trees=True)
    for text, readings in zip(SENTENCES, rows):
        if bool(readings) != (text in GOOD):
            yield f'{text} Unexpected acceptability.'
        elif text in GOOD and ' und ' in text:
            if not any(' coord-comp-fin-v2 ' in row for row in readings):
                yield f'{text} Missing coordination of complete clauses.'
        for row in readings:
            eps = {ep['name']: ep for ep in predicates(row)}
            if text == FRONTED:
                # Maria is dative. The woman is the helper, even though
                # the personal name comes first.
                help_ep = eps['_helfen_v_n-d-haben_rel']
                if (help_ep['ARG1'] != eps['_frau_n_rel']['ARG0']
                        or help_ep['ARG2'] != eps['named_rel']['ARG0']):
                    yield f'{text} Wrong direction of helping.'
            if text == BASE + 'Maria hat geschlafen.':
                link = eps['_und_coord_rel']
                if (link['L-INDEX'] != eps['_können_v_modal-haben_rel']['ARG0']
                        or link['R-INDEX'] != eps['_schlafen_v_n-haben_rel']['ARG0']):
                    yield f'{text} Modal and perfect not independently linked.'
