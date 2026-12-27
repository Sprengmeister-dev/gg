"""Check PP selection, wh extraction and question roles before grouping."""
import re

TOPICS = {
    'Ich weiss nicht, wovon sie geredet haben.': 'von',
    'Ich weiß nicht, worüber sie geredet haben.': 'ueber',
    'Wovon haben sie geredet?': 'von',
    'Worüber reden sie?': 'ueber',
    'Sie haben davon geredet.': 'von',
    'Sie haben darüber geredet.': 'ueber',
    'Sie haben vom Buch geredet.': 'von',
    'Sie haben von dem Buch geredet.': 'von',
    'Sie haben über das Buch geredet.': 'ueber',
    'Sie haben über dieses Thema geredet.': 'ueber',
    'Sie haben von der Frau geredet.': 'von',
    'Sie haben über die Frau geredet.': 'ueber',
    'Von dem Buch haben sie geredet.': 'von',
    'Über das Buch haben sie geredet.': 'ueber',
}
QUESTIONS = {
    'Was hast du gesagt?': 'sagen-tr-var',
    'Was hast du mir gesagt?': 'sagen-ditr-var',
    'Was hat er gesagt?': 'sagen-tr-var',
    'Was haben sie gesagt?': 'sagen-tr-var',
    'Was sagst du?': 'sagen-tr-var',
    'Wer hat das gesagt?': 'sagen-tr-var',
    'Wen sieht er?': 'wen-qp',
    'Wem hilft sie?': 'wem-qp',
    'Was hast du gesehen?': 'was-qp',
    'Welches Buch hast du gelesen?': '_buch_n_rel',
    'Was meinst du?': 'was-qp',
}
CONTROLS = {
    'Sie haben über dem Buch geredet.': ('_ueber_p_loc_rel',),
    'Sie haben über dem Tisch geredet.': ('_ueber_p_loc_rel',),
    'Sie haben vom Balkon geredet.': ('_von_p_rel', '_von_p_sel_rel'),
    'Sie haben über das Telefon geredet.': ('_ueber_p_dir_rel', '_ueber_p_sel_rel'),
    'Sie haben über den Zaun geredet.': ('_ueber_p_dir_rel',),
    'Sie haben über eine Stunde geredet.': ('_ueber_p_dir_rel',),
    'Sie haben geredet.': ('reden-itr',),
    'Sie haben mit der Frau geredet.': ('reden-mit-v-5561',),
    'Sie haben davon und darüber geredet.': ('coord-comp-non-v',),
    'Sie haben von dem Buch und über den Film geredet.': ('coord-comp-non-v',),
    'Sie haben von der Frau aus geredet.': ('_von-aus_p_rel',),
    'Er hat das Fenster geöffnet.': ('haben-t ', 'haben-aux-gen'),
    'Die Wahrheit wurde gesagt.': ('sagen-tr-var',),
    'Ich weiss nicht, was du gesagt hast.': ('int-clause',),
    'Er hat die Wahrheit gesagt.': ('haben-aux-gen',),
    'Sie haben für den Mann gestimmt.': ('stimmen-fuer-v-6389',),
    'Sie haben gegen den Mann gestimmt.': ('stimmen-gegen-v-6391',),
    'Sie haben an der Sitzung teilgenommen.': ('_an_p_sel_rel',),
    'Sie haben bei der Sitzung teilgenommen.': ('_bei_p_sel_rel',),
    'Sie sind vom Weg abgekommen.': ('abkommen_von-i-v-84',),
    'Sie sind vom Plan abgewichen.': ('abweichen_von-i-v-273',),
}
# A real dative, not Berlin borrowed from a PP after a detached adjective.
STATE = 'Die Frau hat das Haus dem Mann gekauft.'
LOCATIVE = ['Die Frau hat das Haus in Berlin gekauft.', 'Peter hat in Berlin gewohnt.']
FASHION = 'Das Kleid ist in.'
MIXED = 'Vom Balkon aus haben sie über das Buch geredet.'
NEGATIVE = ('Was hast du gesagt.', 'Was hast du gesagt', 'was hast du gesagt?',
            'Was hat du gesagt?', 'Ich weiss nicht wovon sie geredet haben.')
SENTENCES = [*TOPICS, *QUESTIONS, *CONTROLS, STATE, *LOCATIVE, FASHION, MIXED, *NEGATIVE]


def linked(line, source, role, target):
    # Each predicate used in these role tests occurs only once.
    args = {name: dict(re.findall(r'(ARG[0-4]): ([a-z]\d+)', rest))
            for name, rest in re.findall(r'\[ "?([^"< ]+)"?<[^>]*> LBL: (.*?)(?=  \[ | > HCONS:)', line)}
    ref = args.get(source, {}).get(role)
    return ref is not None and ref == args.get(target, {}).get('ARG0')


def check(rows):
    results = dict(zip(SENTENCES, rows))
    for text, prep in TOPICS.items():
        pred = f'_{prep}_p_sel_rel'
        readings = results[text]
        if len(readings) != 1 or pred not in readings[0] or f'reden-{prep}-v-' not in readings[0]:
            yield f'{text} Expected one selected {prep} topic.'
        elif 'wh_q_rel' in readings[0] and not linked(readings[0], pred, 'ARG2', 'wh_q_rel'):
            yield f'{text} The preposition must link to the questioned referent.'
    for text, entry in QUESTIONS.items():
        readings = results[text]
        if not any('wh-np-h ' in r and entry in r and 'SF: ques' in r.split('RELS:')[0]
                   for r in readings):
            yield f'{text} Missing nominal wh question with {entry}.'
        if 'gesagt' in text and (len(readings) != 1 or 'haben-aux-gen' not in readings[0]):
            yield f'{text} Expected one perfect reading.'
    for text, pred in [('Was hast du gesagt?', '_sagen_v_n-a-haben_rel'),
                       ('Was hast du mir gesagt?', '_sagen_v_n-a-d-haben_rel')]:
        if not any(linked(r, pred, 'ARG1', '_pron_n_ppro_rel') and
                   linked(r, pred, 'ARG2', 'wh_q_rel') and 'PERF: +' in r.split('RELS:')[0]
                   for r in results[text]):
            yield f'{text} Check speaker, content and perfect.'
    for text, markers in CONTROLS.items():
        for marker in markers:
            if not any(marker in r for r in results[text]):
                yield f'{text} Missing {marker}.'
        if 'über dem' in text and any('_ueber_p_sel_rel' in r for r in results[text]):
            yield f'{text} Dative incorrectly selected as topic.'
    if not any('_von-aus_p_rel' in r and '_ueber_p_sel_rel' in r for r in results[MIXED]):
        yield f'{MIXED} Missing joint viewpoint and topic.'
    for text in LOCATIVE:
        if (not any('_in_p_loc_rel' in row for row in results[text])
                or any(' in-prd ' in row or '_in_a_rel' in row for row in results[text])):
            yield f'{text} Lost locative or detached preposition.'
    if not any(' in-prd ' in row and '_in_a_rel' in row for row in results[FASHION]):
        yield f'{FASHION} Lost predicative adjective.'
    # A retained dative must not detach a passive participle from its patient.
    states = [r for r in results[STATE] if 'kaufen-ditr ' in r and 'haben-t ' in r]
    if len(states) != 2:
        yield f'{STATE} Expected two ditransitive state candidates.'
    for row in states:
        patients = re.findall(r'(?:_haben_v_n-a-haben_rel|_kaufen_v_n-a-d-haben_rel|parg_d_rel)'
                              r'.*?ARG2: (\w+)', row.split(' ; ', 1)[0])
        if len(patients) != 3 or len(set(patients)) != 1 or not patients[0].startswith('x'):
            yield f'{STATE} Unlinked patient.'
    for text in NEGATIVE:
        if results[text]:
            yield f'{text} Unexpected analysis.'
