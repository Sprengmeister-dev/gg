"""Contrastive connectors after a filler, with the ordinary V2 and MRS constraints."""
import re

from coord_root import SENTENCE_ROOTS
from questions import linked

CONNECTORS = 'aber jedoch hingegen allerdings freilich indes'.split()
CASES = {f'Peter {word} kommt.': word for word in CONNECTORS}
CASES.update({
    'Der kleine Mann aber schläft.': 'aber',
    'Die Frau hingegen kommt.': 'hingegen',
    'Ich aber komme.': 'aber',
    'Heute jedoch schläft Peter.': 'jedoch',
    'Im Garten hingegen schläft Peter.': 'hingegen',
    'In Berlin allerdings schläft Peter.': 'allerdings',
    'Den Mann aber liebt sie.': 'aber',
    'Ihm aber hilft Peter.': 'aber',
    'Peter aber kommt nicht.': 'aber',
    'Das aber ist richtig.': 'aber',
    'Peter aber ist müde.': 'aber',
    'Peter allerdings wird kommen.': 'allerdings',
    'Er aber glich aus.': 'aber',
    'Er jedoch ist verletzt.': 'jedoch',
    'Peter jedoch hat das Buch gelesen.': 'jedoch',
    'Peter aber schläft und Maria arbeitet.': 'aber',
    'Er glaubt, Peter hingegen schläft.': 'hingegen',
})
OTHER = [
    'Peter kommt.', 'Peter kommt aber nicht.', 'Peter schläft, aber Maria arbeitet.',
    'Ich weiß, dass Peter aber kommt.', 'Er glaubt, dass Peter hingegen schlafen kann.',
    'Peter schläft jedoch.', 'Er sieht Peter aber.', 'Peter kommt allerdings.',
]
BAD = [
    'Heute kommt er, aber weint.', 'Morgen kommt er, aber schläft.',
    'Peter gestern kommt.', 'Peter vielleicht kommt.', 'Peter gern kommt.',
    'Peter nicht kommt.', 'Peter schnell kommt.', 'Peter deshalb kommt.',
    'Peter aber jedoch kommt.', 'Peter aber kommen.', 'Ihn aber hilft Peter.',
    'Peter, aber kommt.', 'Peter aber, kommt.', 'Peter aber kommt',
    'Heute aber Peter kommt.', 'Peter aber heute kommt.', 'Peter obwohl kommt.',
    'Peter und kommt.', 'Er aber schläft die Frau.', 'Der aber Mann schläft.',
    'Ich sehe den Mann aber schläft.', 'Peter sagt, dass Maria jedoch sieht den Mann.',
]
SENTENCES = [*CASES, *OTHER, *BAD]


def scopes(row, pred, inner):
    # The connector's handle argument must reach the clause or the negation.
    op = re.search(fr'"{pred}"<[^>]+> LBL: h\d+ ARG1: (h\d+)', row)
    target = re.search(fr'"{inner}"<[^>]+> LBL: (h\d+)', row)
    return op and target and re.search(fr'\b{op[1]} qeq {target[1]}\b', row)


def run(parse, ace, image):
    rows = parse(ace, image, SENTENCES, roots=SENTENCE_ROOTS, trees=True)
    for text, readings in zip(SENTENCES, rows):
        if text in BAD:
            if readings:
                yield f'Unexpected V2 or case: {text}'
            continue
        if text in OTHER:
            if not readings or any(' postinitial-connector ' in r for r in readings):
                yield f'Check ordinary position: {text}'
            continue
        pred = f'_{CASES[text]}_a_rel'
        marked = [r for r in readings if ' postinitial-connector ' in r and pred in r]
        if not marked:
            yield f'Missing connector reading: {text}'
        elif text.startswith('Peter ') and text.endswith(' kommt.'):
            if len(marked) != 1 or not scopes(marked[0], pred, '_kommen_v_n-sein_rel'):
                yield f'Expected one connector above the event: {text}'
        elif text == 'Peter jedoch hat das Buch gelesen.' and not any(
                ' aux-s ' in r and '_lesen_v_' in r for r in marked):
            yield f'Missing verbal perfect: {text}'
        elif text == 'Peter aber kommt nicht.' and not any(
                scopes(r, pred, '_neg_a_rel') and scopes(r, '_neg_a_rel', '_kommen_v_n-sein_rel')
                for r in marked):
            yield f'Expected negation within connector scope: {text}'
        elif text == 'Ihm aber hilft Peter.' and not any(
                linked(r, '_helfen_v_n-d-haben_rel', 'ARG1', 'named_rel') for r in marked):
            yield f'Lost the subject of helfen: {text}'
