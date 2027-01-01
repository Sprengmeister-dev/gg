"""A lexical support frame needs both the nominal head and the selected PP."""
from coord_root import SENTENCE_ROOTS
from questions import linked


POSITIVE = {}
for noun, obj, pp in [('Rücksicht', 'die Kinder', 'kind'), ('Einfluss', 'den Preis', 'preis')]:
    for frame in ('Er nimmt {} auf {}.', 'Er nimmt auf {1} {0}.',
                  'Auf {1} nimmt er {0}.', '{0} nimmt er auf {1}.',
                  'Er hat {0} auf {1} genommen.', 'Sie wollen {0} auf {1} nehmen.',
                  'Auf {1} wird {0} genommen.'):
        POSITIVE[frame.format(noun, obj)] = noun.lower(), pp
for sentence in ('Der Mann nimmt keine Rücksicht auf Verluste.',
                 'Er nimmt keine Rücksicht auf Verluste.',
                 'Er nimmt Rücksicht auf Verluste.',
                 'Er nimmt große Rücksicht auf Verluste.',
                 'Er hat keine Rücksicht auf Verluste genommen.'):
    POSITIVE[sentence] = 'rücksicht', 'verlust'
for det in ['keinen', 'großen', 'starken']:
    POSITIVE[f'Er nimmt {det} Einfluss auf den Preis.'] = 'einfluss', 'preis'
KEEP = ['Er nimmt den Kindern die Bücher.', 'Er nimmt ein Buch auf den Tisch.',
        'Er nimmt Rücksicht.', 'Er nimmt keine Rücksicht.', 'Er nimmt Bezug auf den Brief.',
        'Er legt Wert auf die Qualität.', 'Er nimmt Abstand von dem Plan.']
UNLICENSED = ['Er nimmt keine Rücksicht auf dem Mann.', 'Er nimmt Einfluss auf dem Preis.',
              'Er nimmt die Kinder auf den Arm.', 'Er nimmt die Frau auf den Arm.',
              'Er nimmt den Preis auf den Tisch.', 'Er nimmt das Buch auf dem Tisch.',
              'Er nimmt Rücksicht von der Frau.', 'Er hat den Preis auf den Tisch genommen.',
              'Er nimmt Rücksicht auf Verlusten.', 'Er nimmt keine Rücksicht auf Verluste']
SENTENCES = list(POSITIVE) + KEEP + UNLICENSED


def run(parse, ace, image):
    rows = parse(ace, image, SENTENCES, roots=SENTENCE_ROOTS, trees=True)
    for text, readings in zip(SENTENCES, rows):
        if text in KEEP and not readings:
            yield f'Missing previous reading: {text}'
        found = False
        for reading in readings:
            for head in ('einfluss', 'rücksicht'):
                pred = f'_nehmen_v_{head}-auf_rel'
                if pred not in reading:
                    continue
                if text not in POSITIVE or POSITIVE[text][0] != head:
                    yield f'Unexpected support predicate {pred}: {text}'
                    continue
                found = True
                target = '_' + POSITIVE[text][1] + '_n_rel'
                if not (linked(reading, pred, 'ARG2', '_'+head+'_n_rel') and
                        linked(reading, pred, 'ARG3', target) and
                        linked(reading, '_auf_p_sel_rel', 'ARG2', target)):
                    yield f'Unlinked support argument: {text}'
                if 'kein' in text and not linked(reading, '_kein_q_rel', 'ARG0', '_'+head+'_n_rel'):
                    yield f'Unbound negative determiner: {text}'
        if text in POSITIVE and not found:
            yield f'Missing selected frame: {text}'
