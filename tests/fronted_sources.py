"""Verb-final attribution as a source for the following proposition."""
import re

from coord_root import SENTENCE_ROOTS
from questions import linked

REPORTS = {
    'Wie er sagt, schläft der Mann.': '_sagen_v_n-h-haben_rel',
    'Wie die Polizei mitteilt, schläft der Mann.': '_mit+teilen_v_n-h-haben_rel',
    'Wie es heißt, schläft der Mann.': '_heißen_v_n-h-haben_rel',
}
ACCEPT = ['Wie der Mann sagt, schläft er.', 'Wie die Frau sagt, schlafen die Kinder.',
          'Wie die Polizei mitteilte, schlief der Mann.', 'Wie er sagt, ist der Mann müde.',
          'Wie er gestern berichtet hat, schläft der Mann.', 'Wie wir wissen, schläft der Mann.',
          'Wie er behauptet, schläft der Mann.', 'Wie die Polizei berichtet, schläft der Mann.']
INDEPENDENT = ['Wie der Mann schläft, weiß ich.', 'Wie schläft der Mann?',
               'Der Mann schläft, wie er sagt.', 'Der Mann schläft, wie die Polizei mitteilt.']
BAD = ['Wie er sagt schläft der Mann.', 'Wie sagt er, schläft der Mann.',
       'Wie er sagt, der Mann schläft.', 'Wie er sagt, schlafen der Mann.',
       'Wie er sagt, schläft der Mann', 'Wie er sagt, schlafe.',
       'Wie er schläft, kommt der Mann.', 'Wie er den Mann sieht, kommt die Frau.',
       'So er sagt, kommt der Mann.', 'So sagt er, schläft der Mann.',
       'Wie er sagt: schläft der Mann.', 'Wie er sagt; schläft der Mann.',
       'Wie er fragt, schläft der Mann.', 'Wie er behaupten, schläft der Mann.',
       'Wie die Männer sagt, schläft der Mann.', 'Wie wir sagt, schläft der Mann.']
SENTENCES = [*REPORTS, *ACCEPT, *INDEPENDENT, *BAD]


def reported(r, pred):
    source = re.search(fr'"{re.escape(pred)}"<[^>]*> LBL: h\d+ (.*?)(?=  \[ | > HCONS:)', r)
    main = re.search(r'"_schlafen_v_n-haben_rel"<[^>]*> LBL: (h\d+) ', r)
    return (source and main and f'ARG2: {main[1]} ' in source[1] and
            linked(r, 'v1-parenthesis_rel', 'ARG1', pred) and
            linked(r, 'v1-parenthesis_rel', 'ARG2', '_schlafen_v_n-haben_rel'))


def run(parse, ace, image):
    for text, readings in zip(SENTENCES, parse(ace, image, SENTENCES, roots=SENTENCE_ROOTS, trees=True)):
        if bool(readings) != (text not in BAD):
            yield f'{text} Unexpected reading count {len(readings)}.'
        if text in REPORTS and (len(readings) != 1 or not reported(readings[0], REPORTS[text])):
            yield f'{text} Check attribution and scope.'
        for r in readings:
            if (' fronted-attribution ' in r) != (text in REPORTS or text in ACCEPT):
                yield f'{text} Incorrect fronting.'
            if ' fronted-attribution ' in r and (' imp-subj-h ' in r or ' tensed-non-fin-lrule ' in r):
                yield f'{text} Nonfinite or imperative source.'
