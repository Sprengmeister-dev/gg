"""Recover tense but never share the two subjects of a copular coordination."""
import re

from coord_root import SENTENCE_ROOTS

PAIRS = [f'Peter {verb} klug{separator}Maria schön.'
         for verb in ('ist', 'war') for separator in (', ', ' und ', ' oder ')]
MORE = ['Die Kinder sind klug, der Mann schön.', 'Der Mann ist klug, die Kinder schön.',
        'Die Stimmung ist deutlich besser, die Hoffnung deutlich größer.',
        'Die Preise sind hoch, die Kosten niedrig.', 'Peter ist sehr klug, Maria sehr schön.',
        'Peter ist müde, Maria wach.', 'Er war krank, sie gesund.']
BAD = ['Peter schläft, Maria müde.', 'Peter hat geschlafen, Maria müde.',
       'Peter sind klug, Maria schön.', 'Die Kinder ist klug, der Mann schön.',
       'Peter ist klug und den Mann schön.', 'Peter ist müde, dem Mann wach.',
       'Peter ist klug, Maria schöne.', 'Peter ist klug, Maria schön']
OTHER = ['Peter ist klug Maria schön.', 'Peter ist klug: Maria schön.',
         'Peter ist klug; Maria schön.', 'Peter sieht den Mann, Maria müde.']
KEEP = ['Peter ist schön und klug.', 'Peter ist klug, Maria schläft.',
        'Peter ist müde und die Kinder spielen.']
IDENTITIES = [f'Peter {verb} ein Arzt{separator}Maria eine Lehrerin.'
              for verb in ('ist', 'war') for separator in (', ', ' und ', ' oder ')]
MIXED = ['Peter ist müde, Maria eine Lehrerin.', 'Peter ist ein Arzt, Maria müde.',
         'Der Streit war heftig, der Anlass ein Schornstein.',
         'Er ist Arzt, sie Lehrerin.', 'Ein Mann ist Arzt, zwei Frauen Lehrerinnen.',
         'Die Männer sind Ärzte, Maria Lehrerin.', 'Die Frau war Lehrerin und der Mann Arzt.',
         'Der Mann war müde und die Frau eine Lehrerin.']
BAD += ['Peter ist ein Arzt Maria eine Lehrerin.', 'Peter ist ein Arzt: Maria eine Lehrerin.',
        'Peter ist ein Arzt, Maria einen Lehrer.', 'Peter ist ein Arzt, den Mann ein Lehrer.',
        'Peter ist ein Arzt, dem Mann ein Lehrer.', 'Peter sind ein Arzt, Maria eine Lehrerin.',
        'Die Männer ist Ärzte, Maria Lehrerin.', 'Peter wird müde, Maria eine Lehrerin.',
        'Peter schläft, Maria eine Lehrerin.', 'Peter ist müde, Maria eine Lehrerin',
        'Peter ist Lehrer, Maria ihn.', 'Peter ist müde, Maria Haus.',
        'Peter ist müde, Maria die Mann.']
OTHER += ['Peter ist Lehrer, Maria es.', 'Peter ist Lehrer, Maria sehr.']
KEEP += ['Peter sieht einen Mann und Maria eine Lehrerin.',
         'Peter ist ein Arzt und ein Lehrer.', 'Peter ist ein Arzt, Maria ist eine Lehrerin.']
SENTENCES = PAIRS + MORE + IDENTITIES + MIXED + BAD + OTHER + KEEP


def identities(row, tense):
    mrs = row.split(' ; ')[0]
    if mrs.count('_sein_v_id-sein_rel') != 2:
        return False
    for side, person, role in [('L', 'Peter', 'arzt'), ('R', 'Maria', 'lehrerin')]:
        name = re.search(rf'CARG: "{person}" ARG0: (x\d+)', mrs)
        noun = re.search(rf'_{role}_n_rel"?<[^>]+> LBL: h\d+ ARG0: (x\d+)', mrs)
        if not name or not noun:
            return False
        pred = re.search(rf'_sein_v_id-sein_rel"?<[^>]+> LBL: (h\d+) ARG1: {name[1]} '
                         rf'ARG0: (e\d+)(?: \[ e [^\]]+\])? ARG2: {noun[1]}\b', mrs)
        if not pred or not re.search(rf'\b{pred[2]} \[ e TENSE: {tense}\b', mrs):
            return False
        if not re.search(rf'{side}-INDEX: {pred[2]}\b.*?{side}-HNDL: {pred[1]}\b', mrs, re.I):
            return False
    return True


def linked_pair(row, tense):
    mrs = row.split(' ; ')[0]
    if '_sein_v_' in mrs:
        return False
    for side, person, adj in [('L', 'Peter', 'klug'), ('R', 'Maria', 'schön')]:
        name = re.search(rf'CARG: "{person}" ARG0: (x\d+)', mrs)
        prop = re.search(rf'_{adj}_a_rel"?<[^>]+> LBL: (h\d+) ARG1: (x\d+) ARG0: (e\d+)', mrs)
        if not name or not prop or prop[2] != name[1]:
            return False
        if not re.search(rf'\b{prop[3]} \[ e TENSE: {tense}\b', mrs):
            return False
        if not re.search(rf'{side}-INDEX: {prop[3]}\b.*?{side}-HNDL: {prop[1]}\b', mrs, re.I):
            return False
    return True


def run(parse, ace, image):
    rows = parse(ace, image, SENTENCES, roots=SENTENCE_ROOTS, trees=True)
    for text, readings in zip(SENTENCES, rows):
        pairs = [r for r in readings if ' coord-properties ' in r]
        nominal = [r for r in readings if ' coord-identities ' in r]
        if text in IDENTITIES:
            tense = 'past' if ' war ' in text else 'pres'
            if len(nominal) != 1 or pairs or not identities(nominal[0], tense):
                yield f'Check nominal predicates and shared {tense} in {text}'
        elif text in MIXED:
            if not (pairs or nominal):
                yield f'Missing independent predicatives in {text}'
        elif nominal:
            yield f'Unexpected nominal gapping in {text}'
        elif text in PAIRS:
            tense = 'past' if ' war ' in text else 'pres'
            if len(pairs) != 1 or not linked_pair(pairs[0], tense):
                yield f'Expected two local subjects and shared {tense} in {text}'
        elif text in MORE:
            if not pairs:
                yield f'Missing copular gapping in {text}'
        elif pairs or (text in BAD and readings):
            yield f'Spurious gapping or unexpected sentence for {text}'
        elif text in KEEP and not readings:
            yield f'Lost full coordination in {text}'
