"""Outside the prefield. Check the argument of each detached expression."""
import re

from coord_root import SENTENCE_ROOTS

COORD = ['Und', 'Aber', 'Oder', 'Doch', 'Denn']
SCOPE = ['Übrigens', 'Dennoch', 'Freilich', 'Also']
LINK = ['Trotzdem', 'Immerhin']
EVAL = ['Wichtig', 'Interessant', 'Auffallend', 'Sehr wichtig', 'Wichtig ist',
        'Klar ist', 'Entscheidend ist']
NOUN = ['Mein Eindruck ist', 'Seine Hoffnung ist', 'Fakt ist']
PREFIX = {f'{word}: Peter schläft.': word for word in COORD + SCOPE + LINK + EVAL + NOUN}
KEEP = ['Aber: Er glaubt, dass Peter schläft.', 'Denn: Peter schläft und die Frau lacht.',
        'Entscheidend ist: Peter schläft und Maria liest.', 'Wichtig ist, dass Peter schläft.',
        'Es ist wichtig, dass Peter schläft.', 'Dass er kommt, ist wichtig.',
        'Die Frage ist, ob Peter schläft.', 'Die Frage ist: Schläft Peter?',
        'Mein Eindruck ist, dass Peter schläft.', 'Peter ist wichtig.',
        'Es ist wichtig: Peter schläft.', 'Er sieht das wichtige Kind.']
BAD = ['Aber: Peter und Paul.', 'Denn: Peter schlafen.', 'Aber: Dass Peter schläft.',
       'Denn: Peter schläft', 'Aber: heute schläft Peter.', 'Wichtig ist: er schläft.',
       'Wichtig: Peter schlafen.', 'Wichtig: Peter schläft', 'Wichtig: dass Peter schläft.',
       'Wichtig ist Peter schläft.', 'Wichtig ist, Peter schläft.', 'Müde ist: Peter schläft.',
       'Ein Tisch ist: Peter schläft.', 'Der Mann ist: Peter schläft.',
       'Die Frage ist: Peter schläft.', 'Mein Eindruck ist, Peter schläft.',
       'Wichtig: Schläft Peter?', 'Alt: Peter schläft.', 'Müde ist, dass Peter schläft.']
OTHER = ['Müde: Peter schläft.', 'Klein: Peter schläft.', 'Peter schläft aber: Maria lacht.']
SENTENCES = list(PREFIX) + KEEP + BAD + OTHER


def takes_clause(row, word):
    mrs = row.split(' ; ')[0]
    pred = re.search(r'_schlafen_v_n-haben_rel"?<[^>]+> LBL: (h\d+) ARG1: x\d+ ARG0: (e\d+)', mrs)
    if not pred:
        return False
    label, event = pred.groups()
    if word in COORD:
        return (' detached-connector ' in row and '_denn_a_rel' not in mrs
                and re.search(rf'r-index: {event}\b.*?r-hndl: {label}\b', mrs, re.I))
    if word in NOUN:
        return re.search(rf'_sein_v_content-sein_rel.*?ARG2: {label}\b', mrs)
    stem = word.lower().replace('sehr ', '').removesuffix(' ist')
    adj = re.search(rf'_{stem}_a_rel"?<[^>]+> LBL: (h\d+) ARG1: ([he]\d+)', mrs)
    if not adj:
        return False
    if word in SCOPE:
        return ' scopal-preface ' in row and f'{adj[2]} qeq {label}' in mrs
    if word in LINK:
        return ' linking-preface ' in row and adj.groups() == (label, event)
    return adj[2] == label and (' detached-evaluation ' in row) == (not word.endswith(' ist'))


def run(parse, ace, image):
    rows = parse(ace, image, SENTENCES, roots=SENTENCE_ROOTS, trees=True)
    for text, readings in zip(SENTENCES, rows):
        if text in OTHER:
            if any(re.search(r' (detached-connector|detached-evaluation|scopal-preface|linking-preface) ', r)
                   for r in readings):
                yield f'Unexpected external attachment for {text}'
        elif text in BAD:
            if readings:
                yield f'Unexpected sentence for {text}'
        elif text in PREFIX:
            if len(readings) != 1 or not takes_clause(readings[0], PREFIX[text]):
                yield f'Expected a single linked preface, got {len(readings)} readings for {text}'
        elif not readings:
            yield f'Lost a finite clause in {text}'
