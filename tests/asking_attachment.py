"""Distinguish grammatical roles from competing derivations of the same PP."""

from collections import Counter

from coord_series import predicates


# Each of these has a selected topic and an independent modifier.
PAIRS = (
    'Er fragte mich nach dem Weg.',
    'Er fragt mich nach dem Preis.',
    'Sie fragt ihn nach dem Weg.',
    'Er fragte nach dem Weg.',
    'Sie fragte mich nach der Sitzung.',
    'Sie fragte mich nach dem Konzert.',
    'Nach dem Essen fragte er mich.',
    'Nach dem Weg fragte er mich.',
    'Wer fragte mich nach dem Weg?',
    'Wen fragte er nach dem Weg?',
    'Wurde ich nach dem Weg gefragt?',
    'Ich wurde nach dem Weg gefragt.',
    'Ich glaube, dass er mich nach dem Weg fragte.',
    'Der Mann, der mich nach dem Weg fragte, sah mich.',
    'Er fragte mich, nach dem Weg.',
    'Er fragt mich nach dem Weg, nicht wahr?',
)
AFTER_BRACKET = (
    'Er hat mich gefragt nach dem Weg.',
    'Er hat mich gefragt, nach dem Weg.',
    'Ich wurde gefragt nach dem Weg.',
)
EMBEDDED = {
    'Ich glaube, dass er mich fragte nach dem Weg.': '_fragen_v_n-a-haben_rel',
    'Ich glaube, dass er schlief nach dem Essen.': '_schlafen_v_n-haben_rel',
}
PASSIVES = (
    'Was wurde ich gefragt?',
    'Was wurde er gefragt?',
    'Was wurde sie gefragt?',
    'Was wurdest du gefragt?',
    'Was wurden wir gefragt?',
    'Was wurde Karl gefragt?',
    'Ich wurde etwas gefragt.',
    'Er wurde das gefragt.',
    'Das wurde er gefragt.',
    'Ich wurde nichts gefragt.',
    'Was bin ich gefragt worden?',
    'Was wird er gefragt werden?',
    'Was wird man gefragt?',
    'Welchen Namen wurde er gefragt?',
    'Ich wurde den Namen gefragt.',
)
CONTROLS = {
    'Er schlief nach dem langen Weg.': '_nach_p_rel',
    'Er schläft nach dem Essen.': '_nach_p_rel',
    'Er schlief nach der Arbeit.': '_nach_p_rel',
    'Er sehnt sich nach der Frau.': '_nach_p_sel_rel',
    'Er fragt mich nach dem Essen, ob ich komme.': '_nach_p_rel',
    'Er fuhr nach Berlin.': '_nach_p_rel',
    'Er sucht nach dem Schlüssel.': '_nach_p_sel_rel',
    'Was wurde ich?': ' werd-kopula-np ',
    'Ich wurde Lehrer.': ' werd-kopula-np ',
    'Er wurde verletzt Weltmeister.': ' participle-secondary-predication-lrule ',
    'Von allen geliebt wurde er Lehrer.': ' participle-secondary-predication-lrule ',
    'Er wurde von allen geliebt Lehrer.': ' participle-secondary-predication-lrule ',
    'Er ist sehr gefragt.': ' fragen-np ',
    'Der gefragte Mann antwortete.': ' fragen-np ',
    'So gesehen hat er ein Problem.': ' participle-secondary-predication-lrule ',
    'Was wurde ich von ihm gefragt?': '_fragen_v_n-a-a-haben_rel',
    'Was wurde ich gestern gefragt?': '_fragen_v_n-a-a-haben_rel',
    'Wer wurde was gefragt?': '_fragen_v_n-a-a-haben_rel',
    'Er fragt mir nach dem Weg.': None,
    'Er fragt mich nach den Weg.': None,
}
SENTENCES = [*PAIRS, *AFTER_BRACKET, *EMBEDDED, *PASSIVES, *CONTROLS]


def attachments(row):
    eps = list(predicates(row))
    for pp in eps:
        for verb in eps:
            if '_v_' not in verb['name']:
                continue
            if pp['name'] == '_nach_p_rel' and pp['ARG1'] == verb['ARG0']:
                yield 'modifier', verb['name']
            if pp['name'] == '_nach_p_sel_rel' and verb['name'] in (
                    '_fragen_v_n-nach-haben_rel', '_fragen_v_n-a-nach-haben_rel'):
                slot = 'ARG3' if 'n-a-nach' in verb['name'] else 'ARG2'
                if pp['ARG2'] == verb[slot]:
                    yield 'topic', verb['name']


def passive(row):
    eps = list(predicates(row))
    return any(p['name'] == 'parg_d_rel' and p['ARG1'] == v['ARG0']
               and p['ARG2'] == v['ARG2'] != v['ARG3']
               for v in eps if v['name'] == '_fragen_v_n-a-a-haben_rel' for p in eps)


def controlled(row):
    eps = list(predicates(row))
    return any(c['ARG1'] == p['ARG2'] == v['ARG2'] and v['ARG0'] == p['ARG1']
               for c in eps if c['name'] == '_werden_v_id_rel'
               for p in eps if p['name'] == 'parg_d_rel'
               for v in eps if v['name'] == '_verletzen_v_n-a-haben_rel')


def check(rows):
    for text, rs in zip(SENTENCES, rows):
        if text in PAIRS or text in AFTER_BRACKET:
            if {role for r in rs for role, _ in attachments(r)} != {'topic', 'modifier'}:
                yield f'{text} missing topic or modifier'
            if text in PAIRS:
                # Compare attachments within each lexical frame. Essen is also
                # a meal and both eating frames are independently available.
                frames = ('_essen_n_rel', '_essen_v_n-haben_rel', '_essen_v_n-a-haben_rel') \
                    if 'dem Essen' in text else ('',)
                want = Counter((f, role) for f in frames for role in ('modifier', 'topic'))
                got = Counter((f, role) for r in rs for f in frames if f in r
                              for role, _ in attachments(r))
                if len(rs) != len(want) or got != want:
                    yield f'{text} expected one derivation per lexical frame and role, got {got}'
            if text in AFTER_BRACKET or ', nach' in text:
                for rule in ['h-comp-extraposed', 'h-extra-isect']:
                    if not any(f' {rule} ' in r for r in rs):
                        yield f'{text} lost {rule}'
        elif text in EMBEDDED:
            hosts = {v for r in rs for role, v in attachments(r) if role == 'modifier'}
            if not {'_glauben_v_n-h-haben_rel', EMBEDDED[text]} <= hosts:
                yield f'{text} lost high or low attachment'
        elif text in PASSIVES:
            if len(rs) != 1 or not passive(rs[0]) or ' werd-kopula-np ' in rs[0]:
                yield f'{text} expected a single double-object passive'
        else:
            required = CONTROLS[text]
            if required is None and rs:
                yield f'{text} unexpected parse'
            if required and not any(required in r for r in rs):
                yield f'{text} missing {required}'
            if text == 'Er wurde verletzt Weltmeister.' and not any(map(controlled, rs)):
                yield f'{text} missing subject control of the participle'
