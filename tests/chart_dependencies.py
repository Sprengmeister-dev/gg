"""Check pre-chart lexical licensing as well as sentence acceptance."""
import os
import re
import subprocess
from coord_root import SENTENCE_ROOTS

SENTENCES = [
    'Er ist müde.', 'Er ist dabei, das Buch zu lesen.',
    'Er ist in der Lage, das Buch zu lesen.', 'Sie denkt daran, das Buch zu lesen.',
    'Sie kommt an.', 'Ich weiß, dass sie ankommt.', 'Sie ist angekommen.',
    'Er sah es immer noch nicht ein.', 'Er kommt heute mit dem Zug an.',
    'Ich weiß, dass er das Buch mitbringt.', 'Peter legt das Buch auf den Tisch.',
]


def run(parse, ace, image):
    rows = parse(ace, image, SENTENCES, roots=SENTENCE_ROOTS, trees=True)
    for text, readings in zip(SENTENCES, rows):
        if not readings:
            yield f'{text} Expected a complete sentence.'
    # A final parse count cannot tell whether unfillable entries were
    # pruned in advance. ACE -vv prints lexical insertions after reduction.
    for text, want in zip(SENTENCES, (None, 'sein-progress', 'sein-ability')):
        proc = subprocess.run([ace, '-g', image, '-n', '1', '-R', '-vv'],
                              input=text+'\n', capture_output=True, check=True,
                              env=dict(os.environ, LC_ALL='en_US.UTF-8'), encoding='utf8')
        active = set(re.findall(r"added lexeme `([^']+)'", proc.stdout + proc.stderr))
        if not active or active & {'sein-progress', 'sein-ability'} != ({want} if want else set()):
            yield f'{text} Unexpected lexical activation for the two predicative frames.'
