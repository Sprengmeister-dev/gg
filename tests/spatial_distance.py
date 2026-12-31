"""The length belongs to the projective PP, independently of the host event."""
from coord_root import SENTENCE_ROOTS
from questions import linked

GOOD = {}
for direction in ('nördlich', 'südlich', 'östlich', 'westlich', 'oberhalb', 'unterhalb', 'außerhalb'):
    for ground in ['des Dorfes', 'vom Dorf', 'von dem Dorf']:
        for frame, anchor in [('Zwei Kilometer {} {} schläft er.', '_schlafen_v_n-haben_rel'),
                              ('Das Haus zwei Kilometer {} {} ist schön.', '_haus_n_rel')]:
            GOOD[frame.format(direction, ground)] = (direction, anchor)
GOOD.update({f'{q} südlich des Dorfes schläft er.': ('südlich', '_schlafen_v_n-haben_rel')
             for q in ('Rund 20 Kilometer', 'Einen Kilometer', 'Zwanzig Kilometer')})
WRONG = ['Zwei Euro südlich des Dorfes schläft er.', 'Ein Kilometer südlich des Dorfes schläft er.',
         'Drei Kilometern südlich des Dorfes schläft er.', 'Zwei Kilometer dank dem Mann schläft er.',
         'Zwei Kilometer in Berlin schläft er.', 'Zwei Kilometer südlich von das Dorf schläft er.',
         'Zwei Kilometer zwei Kilometer südlich von Berlin schläft er.',
         'Zwei Kilometer nahe dem Dorf schläft er.', 'Zwei Kilometer unweit von Berlin schläft er.']
# In the independent duration reading the two days measure sleep.
# Never treat them as a length unit of the spatial PP.
CONTROL = ['Zwei Tage südlich des Dorfes schläft er.', 'Südlich vom Dorf schläft er.', 'Er ist zwei Kilometer gelaufen.',
           'Zwei Tage später kommt er.', 'Drei Stunden vor dem Spiel kommt er.']
SENTENCES = [*GOOD, *WRONG, *CONTROL]


def run(parse, ace, image):
    rows = parse(ace, image, SENTENCES, roots=SENTENCE_ROOTS, trees=True)
    for text, rs in zip(SENTENCES, rows):
        offsets = [r for r in rs if ' spatial-offset ' in r]
        if text in GOOD:
            direction, anchor = GOOD[text]
            rel = f'_{direction}_p_rel'
            if not offsets or not all(
                    r.count('measure_rel') == 1 and linked(r, 'measure_rel', 'ARG1', rel)
                    and linked(r, 'measure_rel', 'ARG2', '_kilometer_n_rel')
                    and linked(r, rel, 'ARG1', anchor) and linked(r, rel, 'ARG2', '_dorf_n_rel')
                    for r in offsets):
                yield f'{text} Missing or incorrectly linked offset.'
        elif text in WRONG and rs:
            yield f'{text} Unexpected measure or PP.'
        elif text in CONTROL and (not rs or offsets):
            yield f'{text} Lost control or spurious spatial offset.'
