"""A selected von complement provides a reference point, not an independent source."""
from coord_root import SENTENCE_ROOTS
from questions import linked

GOOD, BAD = {}, []
GROUND = ('nördlich', 'südlich', 'westlich', 'östlich', 'unweit', 'oberhalb',
          'unterhalb', 'außerhalb', 'innerhalb', 'abseits', 'jenseits')
for prep in GROUND:
    for args in ('des Dorfes', 'von dem Dorf', 'vom Dorf'):
        GOOD[f'{prep.capitalize()} {args} schläft er.'] = (prep, '_schlafen_v_n-haben_rel', '_dorf_n_rel')
        GOOD[f'Das Haus {prep} {args} ist schön.'] = (prep, '_haus_n_rel', '_dorf_n_rel')
    for args in ('von das Dorf', 'von des Dorfes', 'mit dem Dorf', 'aus dem Dorf', 'von'):
        BAD.append(f'{prep.capitalize()} {args} schläft er.')
for prep in ('dank', 'unweit', 'nahe'):
    for args in ('des Mannes', 'dem Mann'):
        GOOD[f'{prep.capitalize()} {args} schläft er.'] = (prep, '_schlafen_v_n-haben_rel', '_mann_n_rel')
    BAD += [f'{prep.capitalize()} den Mann schläft er.', f'{prep.capitalize()} mich schläft er.']
for prep in ('mithilfe', 'anhand', 'aufgrund', 'anstelle', 'zugunsten'):
    GOOD[f'{prep.capitalize()} von Freunden kommt er.'] = (prep, '_kommen_v_n-sein_rel', '_freund_n_rel')
    BAD.append(f'{prep.capitalize()} mit Freunden kommt er.')
CONTROL = ['Ich danke dir.', 'Der Dank ist groß.', 'Sie ist ihm nahe.',
           'Er steht ihr nahe.', 'Er kommt aus dem Dorf.', 'Er schläft im Haus.']
MORE = ['Dank seiner Hilfe schläft er.', 'Dank dir schläft er.', 'Dank meiner Freunde kommt er.',
        'Dank guter Freunde schläft er.', 'Dank Peter schläft er.', 'Nahe Berlin schläft er.',
        'Er arbeitet mithilfe der Frau.', 'Innerhalb von zwei Tagen kommt er.',
        'Unweit von Berlin wohnt er.', 'Nördlich von Berlin wohnt er.']
SENTENCES = [*GOOD, *BAD, *CONTROL, *MORE]


def run(parse, ace, image):
    rows = parse(ace, image, SENTENCES, trees=True, roots=SENTENCE_ROOTS)
    for text, readings in zip(SENTENCES, rows):
        if text in GOOD:
            prep, anchor, ground = GOOD[text]
            pred = f'_{prep}_p_rel'
            if not any(linked(r, pred, 'ARG1', anchor) and linked(r, pred, 'ARG2', ground)
                       and '_von_p_rel' not in r for r in readings):
                yield f'{text} Missing {pred} from {anchor} to {ground}.'
        elif text in BAD:
            if readings:
                yield f'{text} Unexpected complement.'
        elif not readings:
            yield f'{text} Missing analysis.'
        elif text in CONTROL and any('von-ground' in r or 'dank-appr-mod' in r for r in readings):
            yield f'{text} Ordinary reading reinterpreted as a selected complement.'
