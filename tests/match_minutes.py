"""A parenthesized clock value modifies one event in a match report."""
import re

from coord_root import SENTENCE_ROOTS
from questions import linked


POSITIVE = {
    'Peter traf (51.).': ('51.', '_treffen_v_n-haben_rel'),
    'Er erzielte ein Tor (45.+1).': ('45.+1', '_erzielen_v_n-a-haben_rel'),
    'Der Torwart hielt den Ball (83.).': ('83.', '_halten_v_n-a-haben_rel'),
    'Er traf (90.+2).': ('90.+2', '_treffen_v_n-haben_rel'),
    'Peter scheiterte (12.).': ('12.', '_scheitern_v_n-sein_rel'),
    'Das Tor fiel (65.).': ('65.', '_fallen_v_n-sein_rel'),
    'Er traf (1.)!': ('1.', '_treffen_v_n-haben_rel'),
    'Peter erzielte ein Tor (120.+1).': ('120.+1', '_erzielen_v_n-a-haben_rel'),
    'Er glich aus (5.).': ('5.', '_aus+gleichen_v_n-haben_rel'),
    'Der Ball wurde geblockt (52.).': ('52.', '_blocken_v_n-a-haben_rel'),
    'Er hat gewonnen (51.).': ('51.', '_gewinnen_v_n-haben_rel'),
}
PAIR = 'Er traf (3.), und er traf (7.).'
BAD = ['Peter schläft (42.).', 'Die Frau ist müde (12.).', 'Peter hat geschlafen (41.).',
       'Er traf (0.).', 'Er traf (0001.).', 'Er traf (121.).', 'Er traf (1900.).',
       'Er traf (11.+3).', 'Er traf (90.+0).', 'Er traf (90.+).',
       'Peter traf (51.', 'Peter traf 51.).', 'Peter traf (51.)',
       'Peter traf (51.) (52.).', 'Peter trafen (52.).', 'Er traf den Frau (33.).',
       'Er traf (50.), (55.).', 'Er glich (51.).', 'Peter (51.) traf.']
CONTROL = ['Er ist in Berlin geboren.', 'Er ist verletzt Weltmeister geworden.',
           'Peter ist in Berlin angekommen.', 'Peter ist nach Wien gefahren.',
           'Er hat den Mann gestern gesehen.', 'Er hat den Mann verletzt gesehen.',
           'Peter (34) traf.', 'Peter schlief.', 'Peter traf.', 'Der Mann kam am 5. Mai.']
SENTENCES = [*POSITIVE, PAIR, *BAD, *CONTROL]


def run(parse, ace, image):
    rows = parse(ace, image, SENTENCES, roots=SENTENCE_ROOTS, trees=True)
    for text, readings in zip(SENTENCES, rows):
        if text in BAD:
            if readings:
                yield f'Unexpected match clock reading: {text}'
            continue
        if not readings:
            yield f'Missing analysis: {text}'
            continue
        for row in readings:
            times = re.findall(r'"_spielminute_a_rel"<[^>]+> LBL: h\d+ CARG: "([^"]+)" ARG1: (e\d+)', row)
            if text == PAIR:
                if sorted(v for v, _ in times) != ['3.', '7.'] or len(set(e for _, e in times)) != 2:
                    yield f'Clock values need distinct events: {text}'
            elif text in POSITIVE:
                if text in ('Er glich aus (5.).', 'Er hat gewonnen (51.).', 'Der Ball wurde geblockt (52.).') and ' postfield-clock ' not in row:
                    yield f'Missing clock attachment after right bracket: {text}'
                value, verb = POSITIVE[text]
                if ([v for v, _ in times] != [value]
                        or not linked(row, '_spielminute_a_rel', 'ARG1', verb)):
                    yield f'Clock value or event lost: {text}'
            elif times or ' postfield-clock ' in row:
                yield f'Introduced spurious minute: {text}'
