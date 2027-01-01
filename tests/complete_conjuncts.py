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
MOWER = ('Nach wenigen Kilometern bleibt der alte Rasenmäher liegen, '
         'beide werden nach Hause gebracht.')
SERIES = [MOWER] + [
    f'{left}{sep} {right}.'
    for left in ('Der Mann bleibt liegen', 'Peter steht auf', 'Die Frauen steigen aus')
    for sep in (',', ';')
    for right in ('sie werden gesehen', 'beide werden nach Hause gebracht',
                  'Maria hat geschlafen', 'heute kann er kommen')
]
SERIES += ['Die Männer werden gesehen, Peter steht auf.',
           'Peter hat geschlafen, der Mann bleibt liegen.',
           'Peter steht auf, Maria liest, die Männer werden gesehen.']
GOOD.extend(SERIES)
BAD += ['Der Mann bleibt liegen, beide wird nach Hause gebracht.',
        'Der Mann bleiben liegen, beide werden nach Hause gebracht.',
        'Peter steht auf, beide werden nach Hause bringen.',
        'Peter steht auf, beide werden nach Hause gebracht sind.',
        'Peter steht auf, beide nach Hause gebracht werden.',
        'Peter steht auf beide werden nach Hause gebracht.',
        'Peter steht auf, Maria hat geschlafen hat.',
        'Peter steht auf, Maria haben geschlafen.',
        'Peter steht auf, wird die Männer gesehen.',
        'Peter steht auf, beide werden dem Mann gesehen.']


def mower_links(row):
    relations = list(predicates(row))
    eps = {ep['name']: ep for ep in relations}
    # 'nach Hause' has both a lexical and a compositional analysis.
    # In the latter, two occurrences of _nach_p_rel must stay distinct.
    def nach(event, noun):
        return any(ep['name'] == '_nach_p_rel' and ep.get('ARG1') == event and
                   ep.get('ARG2') == eps.get(noun, {}).get('ARG0') and noun in eps
                   for ep in relations)

    link = eps.get('implicit_coord_rel', {})
    left = eps.get('_liegen+bleiben_v_n-sein_rel', {})
    right = eps.get('_bringen_v_n-a-haben_rel', {})
    pair = eps.get('_beid_a_rel', {})
    return (left and right and pair and
            link.get('L-INDEX') == left['ARG0'] and link.get('L-HNDL') == left['LBL'] and
            link.get('R-INDEX') == right['ARG0'] and link.get('R-HNDL') == right['LBL'] and
            left['ARG0'] != right['ARG0'] and
            left['ARG1'] == eps.get('_rasenmäher_n_rel', {}).get('ARG0') and
            right['ARG2'] == pair['ARG1'] and right['ARG2'] != left['ARG1'] and
            eps.get('parg_d_rel', {}).get('ARG1') == right['ARG0'] and
            nach(left['ARG0'], '_kilometer_n_rel') and
            (eps.get('_nach-hause_a_rel', {}).get('ARG1') == right['ARG0'] or
             nach(right['ARG0'], '_haus_n_rel')))


SENTENCES = GOOD + BAD


def run(parse, ace, image):
    rows = parse(ace, image, SENTENCES, roots=SENTENCE_ROOTS, trees=True)
    for text, readings in zip(SENTENCES, rows):
        if bool(readings) != (text in GOOD):
            yield f'{text} Unexpected acceptability.'
        elif text in SERIES:
            if not any(' recursive-ev-coord ' in row and 'implicit_coord_rel' in row
                       for row in readings):
                yield f'{text} Missing asyndetic sentence coordination.'
            if text == MOWER and not all(mower_links(row) for row in readings):
                yield f'{text} Missing separate events, participants or adjuncts.'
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
