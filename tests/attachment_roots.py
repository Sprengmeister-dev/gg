"""Local PP attachment, Nachfeld, and relative clauses in argument positions."""

from coord_series import predicates

PASSIVE_RELATIVE = 'Der Mann, der von der Frau gesehen wurde, schläft.'
ATTACHMENT_COUNTS = {
    PASSIVE_RELATIVE: 6,
    'Der Mann sieht die Frau mit dem Fernglas.': 2,
    'Gesehen worden ist der Mann von der Frau.': 4,
}

LOCAL = (
    'Die Kinder spielen im Garten.',
    'Die Kinder schlafen im Garten.',
    'Die Männer spielen im Garten.',
    'Die Kinder spielen in der Schule.',
    'Er spielt mit dem Ball.',
)
EXTRA = (
    'Die Kinder spielen, im Garten.',
    'Die Kinder haben gespielt im Garten.',
    'Ich glaube, dass die Kinder spielen im Garten.',
)
FREE = (
    'Ich nehme, was ich brauche.',
    'Der zuerst kommt, gewinnt.',
    'Den ich liebe, kenne ich.',
)
RELATIVE = (
    'Ich kenne die Spiele, die Kinder im Garten spielen.',
    'Ich kenne die Schauspieler, die Kinder spielen.',
)
SENTENCES = LOCAL + EXTRA + FREE + RELATIVE + (PASSIVE_RELATIVE,)


def check(rows):
    errors = []
    for text, readings in zip(SENTENCES, rows):
        if text == PASSIVE_RELATIVE:
            if len(readings) != ATTACHMENT_COUNTS[text] or any(' recursive-nom-coord ' in r for r in readings):
                errors.append(f'{text} Relative clause analysed as a list of nouns.')
            continue
        if not readings:
            errors.append(f'{text} Missing analysis.')
            continue
        if text in LOCAL and (len(readings) != 1 or ' h-extra-isect ' in readings[0]
                              or ' rel-clause-proj ' in readings[0]):
            errors.append(f'{text} Expected one local reading.')
        if text in EXTRA and not any(' h-extra-isect ' in r for r in readings):
            errors.append(f'{text} Missing extraposition.')
        if text in FREE and not any(' rel-clause-proj ' in r for r in readings):
            errors.append(f'{text} Missing free relative.')
        if text in RELATIVE and not any(' spielen-tr ' in r and ' rel-clause-proj ' not in r
                                        for r in readings):
            errors.append(f'{text} Missing attributive relative with transitive spielen.')
    for row in rows[0]:
        eps = {ep['name']: ep for ep in predicates(row)}
        try:
            play = eps['_spielen_v_n-haben_rel']
            loc = eps['_in_p_loc_rel']
            if (' spielen-v1 ' not in row or ' h-isect ' not in row
                    or play['ARG1'] != eps['_kind_n_rel']['ARG0']
                    or loc['ARG1'] != play['ARG0'] or loc['ARG2'] != eps['_garten_n_rel']['ARG0']):
                errors.append('Incorrect player or location.')
        except KeyError as missing:
            errors.append(f'Missing role or predicate in garden example: {missing}')
    return errors
