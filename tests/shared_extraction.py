"""Across-the-board extraction must not identify the conjuncts' dependents."""
from coord_root import SENTENCE_ROOTS
from questions import linked

READ, SEE = '_lesen_v_n-a-haben_rel', '_sehen_v_n-a-haben_rel'
HELP, BUY = '_helfen_v_n-d-haben_rel', '_kaufen_v_n-a-haben_rel'
ROLES = {
    'Der Mann, der das Buch liest und den Film sieht, schläft.': [
        (READ, 'ARG1', '_mann_n_rel'), (SEE, 'ARG1', '_mann_n_rel'),
        (READ, 'ARG2', '_buch_n_rel'), (SEE, 'ARG2', '_film_n_rel')],
    'Der Mann, der das Kind sieht und der Frau hilft, schläft.': [
        (SEE, 'ARG1', '_mann_n_rel'), (HELP, 'ARG1', '_mann_n_rel'),
        (SEE, 'ARG2', '_kind_n_rel'), (HELP, 'ARG2', '_frau_n_rel')],
    'Das Buch, das der Mann kauft und die Frau liest, ist teuer.': [
        (BUY, 'ARG2', '_buch_n_rel'), (READ, 'ARG2', '_buch_n_rel'),
        (BUY, 'ARG1', '_mann_n_rel'), (READ, 'ARG1', '_frau_n_rel')],
}
RELATIVE = [
    'Der Mann, der einen Hund hat und ein Buch liest, schläft.',
    'Der Mann, der ein Buch gekauft hatte und auf einen Stein trat, schläft.',
    'Die Männer, die den Film sehen und ein Buch lesen, schlafen.',
    'Ich sehe die Frau, die ein Buch liest und ihrem Sohn hilft.',
    'Ich sehe die Frau, die ein Buch liest und den Film sieht.',
    'Der Mann, der den Film sieht und ein Buch liest, schläft.',
]
CONTROLS = [
    'Der zuerst kommt, gewinnt.', 'Den ich liebe, kenne ich.', 'Wer kommt, gewinnt.',
    'Peter und wer noch Zeit hat, kommen.', 'Peter und der zuerst kommt, gewinnen.',
    'Peter und der, der zuerst kommt, gewinnen.', 'Peter, Maria und Paul schlafen.',
    'Der Mann, die Frau, das Kind schlafen.', 'Der Mann, der den Film sieht, und die Frau schlafen.',
    'Die Kinder, die in der Schule spielen, lachen.', 'Er liest das Buch, das ich ihm gebe.',
    'Der Mann lacht, geht nach Hause.', 'Der Mann lacht, die Frauen schlafen.',
    'Der Mann lacht, sehe ich.', 'Er kommt, glaube ich.', 'Er kommt, habe ich gehört.',
    'Den Mann kenne ich, sehe ihn aber selten.', 'Peter kommt, bringt ein Buch mit.',
    'Peter kommt, Maria geht.', 'Das Kind schläft, die Männer lesen.',
]
BAD = [
    'Der Mann, der das Buch liest und den Film sehen, schläft.',
    'Der Mann, der das Buch liest und die Frau hilft, schläft.',
    'Der Mann, der das Buch liest und den Film sieht schläft.',
    'Der Mann der das Buch liest und den Film sieht, schläft.',
    'Der Mann, der das Buch liest und den Film sieht, schlafen.',
    'Die Männer, die das Buch lesen, schläft.', 'Die Frau, die das Buch liest, schlafen.',
    'Der Mann, der schläft, lachen.',
]
SENTENCES = [*ROLES, *RELATIVE, *CONTROLS, *BAD]


def run(parse, ace, image):
    rows = parse(ace, image, SENTENCES, roots=SENTENCE_ROOTS, trees=True)
    for text, readings in zip(SENTENCES, rows):
        if text in BAD:
            if readings:
                yield f'Unexpected agreement, case or punctuation: {text}'
        elif not readings:
            yield f'Lost analysis: {text}'
        elif text in ROLES or text in RELATIVE:
            if not any(' rel-clause ' in r and ' coord ' in r and
                       all(linked(r, *link) for link in ROLES.get(text, ())) for r in readings):
                yield f'Missing shared extraction or incorrect roles: {text}'
            if any(' recursive-nom-coord ' in r and ' rel-clause-proj ' in r for r in readings):
                yield f'Spurious implicit list: {text}'
