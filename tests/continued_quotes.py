"""Sentence slices can cross a quotation boundary, never a word boundary."""
from coord_root import SENTENCE_ROOTS
from questions import linked
from quoted_messages import linked_message

PAIRS = ('„“', '“”', '»«', '«»', '""')
GOOD = {}
PAIRED = []
for left, right in PAIRS:
    GOOD.update({
        f'{left}Er schläft.': 'speech-opening-edge',
        f'Er schläft.{right}': 'speech-closing-edge',
        f'Er sagt: {left}Er schläft.': 'continued-speech-marker',
        f'Er schläft{right}, sagt er.': 'continued-quoted-statement',
    })
    PAIRED.extend((f'{left}Er schläft.{right}', f'Er sagt: {left}Er schläft.{right}',
                   f'{left}Er schläft{right}, sagt er.'))

GOOD.update({
    '„Er liest „Faust“.': 'speech-opening-edge',
    'Er liest „Faust“.“': 'speech-closing-edge',
    'Er sagt: „Er liest „Faust“.': 'continued-speech-marker',
    'Er liest „Faust““, sagt er.': 'continued-quoted-statement',
    'Er schläft…“': 'speech-closing-edge',
    'Er schläft...“': 'speech-closing-edge',
    '„Er schläft und sie arbeitet.': 'speech-opening-edge',
    'Er schläft und sie arbeitet.“': 'speech-closing-edge',
    'Er schläft und sie arbeitet“, sagt er.': 'continued-quoted-coordination',
    'Es folgen drei Beiträge“, sagt er.': 'continued-quoted-presentation',
    '„Geh!': 'speech-opening-edge',
    'Geh!“': 'speech-closing-edge',
    '„Schläft er?': 'speech-opening-edge',
    'Wo schläft er?“': 'speech-closing-edge',
    'Er fragt: „Wo schläft er?': 'continued-speech-marker',
    'Wo schläft er?“, wurde gefragt.': 'continued-quoted-question',
    'Geh!“, sagt die Frau.': 'continued-quoted-command',
})
BAD = [
    '„Der Mann.', 'Er sieht „Peter.', 'Er „schläft.', 'Er“ schläft.',
    '”Er schläft.', 'Er schläft.„', 'Er schläft“.', 'Er schläft“',
    '„Er schläft.”', 'Er sagt: „Er schläft.”', '„Er schläft», sagt er.',
    '„er schläft.', 'Er sagt: „er schläft.', 'Er sagt: „Er schlafen.',
    '„Er schlafen.', 'Er schlafen.“', '„Schläft er.', 'Schläft er.“',
    'Er schläft.“, sagt er.', 'Er schläft“ sagt er.', 'Er schläft“; sagt er.',
    'Er schläft“, isst Peter.', 'Er schläft“, sagen die Frau.',
    'Er schläft“, sagt er, dass sie kommt.', 'Er behauptet: „Geh!',
    '„Er sagt: „Peter schläft.', 'Peter sagt: „Er schläft.“, schreibt er.',
    '„Er liest „Faust».', 'Er liest „Faust».“', 'Er sagt: „Er liest „Faust».',
    '„Er schläft', '„„Er schläft.', 'Er schläft.““',
]
SENTENCES = [*GOOD, *PAIRED, *BAD]


def run(parse, ace, image):
    rows = parse(ace, image, SENTENCES, roots=SENTENCE_ROOTS, trees=True)
    for text, readings in zip(SENTENCES, rows):
        if text in BAD:
            if readings:
                yield f'Unexpected quotation slice {text}'
            continue
        if not readings:
            yield f'Missing quotation {text}'
        elif text in PAIRED:
            if any(f' {marker} ' in r for marker in set(GOOD.values()) for r in readings):
                yield f'Paired quotation reanalysed as a slice {text}'
        elif any(f' {GOOD[text]} ' not in r for r in readings):
            yield f'Wrong quotation boundary {text}'
        elif text.startswith('Er fragt:'):
            # As in the paired version, the intransitive lexical entry
            # can introduce an independent question after the colon.
            selected = [r for r in readings if 'announcement_rel' not in r]
            if not selected or not all(linked_message(r, 'schlafen', 'fragen', 'ques')
                                       for r in selected):
                yield f'Missing question argument {text}'
            for r in readings:
                if 'announcement_rel' in r and not (
                        'SF: ques ' in r and
                        linked(r, 'announcement_rel', 'ARG1', '_fragen-nach_v_n-haben_rel') and
                        linked(r, 'announcement_rel', 'ARG2', '_schlafen_v_n-haben_rel')):
                    yield f'Unlinked independent question {text}'
        elif 'fragt' in text:
            if not all(linked_message(r, 'schlafen', 'fragen', 'ques') for r in readings):
                yield f'Missing question link {text}'
        elif text.startswith('Geh!“,'):
            if not all(linked_message(r, 'gehen', 'sagen', 'comm') for r in readings):
                yield f'Missing command link {text}'
        elif 'schläft' in text and 'sagt' in text and ' und ' not in text:
            if not all(linked_message(r, 'schlafen', 'sagen', 'prop') for r in readings):
                yield f'Missing message link {text}'
