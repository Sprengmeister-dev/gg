"""Each passive has its own patient and event. Only the auxiliary is elided."""
import re

from coord_root import SENTENCE_ROOTS
from questions import linked

CASES = [f'Das Buch {aux} gestern gelesen{sep}der Film heute verkauft.'
         for aux in ('wird', 'wurde')
         for sep in (' und ', ', ', ' oder ', ' – und ')]
MORE = ['Die Bücher wurden gelesen und der Film verkauft.',
        'Das Buch wurde gelesen und die Zeitung verkauft.',
        'Dieses Problem wurde jetzt gelöst – und die Packstation gleichzeitig modernisiert.',
        'Der Mann wurde eingeladen und die Frau abgeholt.',
        'Peter wird eingeladen und Maria abgeholt.', 'Er wurde gelobt und sie befördert.']
AGENTS = 'Der Mann wurde von Peter eingeladen und die Frau von Maria abgeholt.'
BAD = ['Das Buch wurden gelesen und der Film verkauft.',
       'Das Buch wurde gelesen und den Film verkauft.',
       'Das Buch wurde gelesen und dem Film verkauft.',
       'Das Buch wurde gelesen und der Film verkaufen.',
       'Das Buch wurde gelesen und der Film verkauft',
       'Das Buch wurde gelesen und der Film geschlafen.',
       'Das Buch wurde gelesen, der Film verkaufen.',
       'Das Buch hat gelesen und der Film verkauft.',
       'Das Buch wurde gelesen und der Film verkauft worden.']
OTHER = ['Das Buch wurde gelesen der Film verkauft.',
         'Das Buch wurde gelesen und der Film sieht.',
         'Peter ist müde und Maria verletzt.', 'Das Buch ist gelesen und der Film verkauft.']
KEEP = ['Das Buch wurde gelesen und verkauft.', 'Peter hat gearbeitet und geschlafen.',
        'Das Buch wurde gelesen und der Film wurde verkauft.',
        'Peter hat das Buch gelesen und Maria die Zeitung verkauft.']
SENTENCES = CASES + MORE + [AGENTS] + BAD + OTHER + KEEP


def valid(row, tense):
    mrs = row.split(' ; ')[0]
    if mrs.count('parg_d_rel') != 2:
        return False
    agents = set()
    for side, verb, patient, day in [('L', 'lesen', 'buch', 'gestern'),
                                      ('R', 'verkaufen', 'film', 'heute')]:
        rel = f'_{verb}_v_n-a-haben_rel'
        if not linked(mrs, rel, 'ARG2', f'_{patient}_n_rel'):
            return False
        if not linked(mrs, f'_{day}_a_rel', 'ARG1', rel):
            return False
        match = re.search(rf'{rel}"?<[^>]*> LBL: (h\d+) ARG1: (i\d+) ARG0: (e\d+)', mrs)
        if not match:
            return False
        label, agent, event = match.groups()
        agents.add(agent)
        if not re.search(rf'\b{event} \[ e TENSE: {tense} [^\]]*--PSV: apsv', mrs):
            return False
        if not re.search(rf'{side}-INDEX: {event}\b.*?{side}-HNDL: {label}\b', mrs, re.I):
            return False
    return len(agents) == 2


def run(parse, ace, image):
    for text, readings in zip(SENTENCES, parse(ace, image, SENTENCES, roots=SENTENCE_ROOTS, trees=True)):
        passive = [r for r in readings if ' coord-passives ' in r]
        if text in CASES:
            tense = 'past' if ' wurde ' in text else 'pres'
            if len(passive) != 1 or not valid(passive[0], tense):
                yield f'Check passive events, patients and independent modifiers in {text}'
        elif text in MORE or text == AGENTS:
            if not passive:
                yield f'Missing shared passive auxiliary in {text}'
        elif passive or (text in BAD and readings):
            yield f'Unexpected passive or invalid sentence in {text}'
        elif text in KEEP and not readings:
            yield f'Lost independent coordination in {text}'
