"""Local selection and remote antecedent retrieval must agree on the clause."""
from coord_root import SENTENCE_ROOTS
from coord_series import predicates

QUESTIONS = {
    'Die Frage bleibt 2023 offen, ob er kommt.': 'frage',
    'Die Frage bleibt zwei Tage offen, ob er kommt.': 'frage',
    'Die Frage, die bleibt offen, ob er kommt.': 'frage',
    'Die Frage bleibt, ob er kommt.': 'frage',
    'Die Frage bleibt, wer kommt.': 'frage',
    'Die Frage bleibt, wann er kommt.': 'frage',
    'Die Frage bleibt, warum er kommt.': 'frage',
    'Er hat die Frage gestellt, ob er kommt.': 'frage',
    'Er hat die Frage gestellt, wer kommt.': 'frage',
    'Die Unsicherheit bleibt, ob er kommt.': 'unsicherheit',
    'Die Ungewissheit bleibt, ob er kommt.': 'ungewissheit',
    'Die Entscheidung ist gefallen, ob er kommt.': 'entscheidung',
}
INFINITIVES = {
    'Die Möglichkeit besteht, das Buch zu lesen.': 'möglichkeit',
    'Er hat die Möglichkeit gehabt, das Buch zu lesen.': 'möglichkeit',
    'Die Chance besteht, das Buch zu lesen.': 'chance',
    'Er hat die Gelegenheit gehabt, das Buch zu lesen.': 'gelegenheit',
    'Die Hoffnung bleibt, das Buch zu lesen.': 'hoffnung',
    'Der Wunsch bleibt, das Buch zu lesen.': 'wunsch',
    'Er hat die Bereitschaft gezeigt, das Buch zu lesen.': 'bereitschaft',
}
LOCAL = {
    'Die Frage, wer kommt, bleibt.': 'frage',
    'Die Unsicherheit, ob er kommt, bleibt.': 'unsicherheit',
    'Die Entscheidung, ob er kommt, ist wichtig.': 'entscheidung',
    'Die Bereitschaft, das Buch zu lesen, ist wichtig.': 'bereitschaft',
    'Die Furcht, das Buch zu lesen, bleibt.': 'furcht',
    'Die Gelegenheit, das Buch zu lesen, ist wichtig.': 'gelegenheit',
}
DESCRIPTIONS = {
    'Die Frage ist, ob er kommt.': 'frage',
    'Die Frage ist, wer kommt.': 'frage',
    'Die Frage ist, wann er kommt.': 'frage',
    'Die Frage ist, warum er kommt.': 'frage',
    'Ob er kommt, ist die Frage.': 'frage',
    'Wer kommt, ist die Frage.': 'frage',
    'Ich glaube, dass die Frage ist, wer kommt.': 'frage',
    'Das Problem ist, dass er kommt.': 'problem',
    'Dass er kommt, ist das Problem.': 'problem',
    'Seine Hoffnung ist, dass er kommt.': 'hoffnung',
    'Die Idee ist, dass er kommt.': 'idee',
    'Die Sorge ist, dass er kommt.': 'sorge',
    'Der Wunsch ist, dass er kommt.': 'wunsch',
}
NO_HOST = [
    'Er kommt vor der Wahl 2023, ob er kommt.',
    'Sein Buch, das ist teuer, ob er kommt.',
    'Sein Buch, das ist teuer, das Buch zu lesen.',
    'Der Mann, der schläft, ob er kommt.',
    *[f'Er schläft {time}, {tail}.' for time in
      ('2023', 'Montag', 'zwei Tage', 'zwei Stunden', 'um acht Uhr')
      for tail in ('ob er kommt', 'das Buch zu lesen')],
]
ORDINARY = [
    'Er schläft 2023.', 'Er schläft Montag.', 'Er schläft zwei Tage.',
    'Er schläft um acht Uhr.', 'Er kommt vor der Wahl 2023.',
    'Er kommt vor der Wahl 2023, wie er sagt.',
    'Sein Buch, das ist teuer.', 'Der Mann, der schläft.',
]
BAD = [*NO_HOST,
    'Der Tisch ist, dass er kommt.', 'Der Tisch ist, ob er kommt.',
    'Er ist, ob er kommt.', 'Der Plan ist, ob er kommt.',
    'Die Frage ist, dass er kommt.', 'Die Frage sind, ob er kommt.',
    'Die Frage ist ob er kommt.', 'Das Problem ist dass er kommt.',
    'Die Frage bleibt ob er kommt.', 'Die Frage bleibt, ob kommt er.',
    'Die Frage bleibt, ob er kommen.', 'Der Tisch bleibt, ob er kommt.',
    'Er hat den Mann gesehen, ob er kommt.', 'Er hat das Buch gelesen, ob er kommt.',
    'Er hat die Frage gestellt, das Buch zu lesen.',
    'Er hat die Möglichkeit gehabt das Buch zu lesen.',
    'Er hat die Möglichkeit gehabt, das Buch lesen.',
    'Er hat die Möglichkeit gehabt, den Buch zu lesen.',
    'Er hat das Buch gekauft, die Frau zu sehen.',
    'Er hat den Mann gesehen, das Buch zu lesen.',
    'Der Tisch bleibt, das Buch zu lesen.', 'Die Frage bleibt, das Buch zu lesen.',
    'Er hat die Möglichkeit gehabt, ob er kommt.', 'Die Frau bleibt, wer kommt.',
    'Die Kinder bleiben, ob er kommt.', 'Er hat sie gesehen, ob er kommt.',
    'Peter bleibt, ob er kommt.',
]
TARGET = {**QUESTIONS, **INFINITIVES, **LOCAL, **DESCRIPTIONS}
SENTENCES = [*TARGET, *BAD, *ORDINARY]


def linked(row, text):
    eps = {ep['name']: ep for ep in predicates(row)}
    noun = eps.get('_' + TARGET[text] + '_n_rel', {})
    if 'lesen' in text:
        clause = eps.get('_lesen_v_n-a-haben_rel', {})
        if not clause.get('ARG2') or clause['ARG2'] != eps.get('_buch_n_rel', {}).get('ARG0'):
            return False
    else:
        clause = eps.get('_kommen_v_n-sein_rel', {})
        if (text not in DESCRIPTIONS or TARGET[text] == 'frage') and 'SF: ques' not in row:
            return False
    if not clause or not noun:
        return False
    if text in DESCRIPTIONS:
        copula = eps.get('_sein_v_content-sein_rel', {})
        return copula.get('ARG1') == noun['ARG0'] and copula.get('ARG2') == clause['LBL']
    if text in LOCAL:
        return noun.get('ARG1') == clause['LBL']
    link = eps.get('nominal_content_rel', {})
    rule = ' h-question-extraposed ' if text in QUESTIONS else ' h-infinitive-extraposed '
    return (rule in row and ' bind-anc-' in row and link.get('ARG1') == noun['ARG0']
            and link.get('LBL') == noun['LBL'] and link.get('ARG2') == clause['LBL'])


def run(parse, ace, image):
    for text, rows in zip(SENTENCES, parse(ace, image, SENTENCES, roots=SENTENCE_ROOTS, trees=True)):
        if text in ORDINARY:
            if not rows or any('nominal_content_rel' in r for r in rows):
                yield f'{text} Expected ordinary modification or dislocation.'
            continue
        if text in BAD:
            if rows:
                yield f'{text} Unlicensed continuation.'
            continue
        if text in DESCRIPTIONS and sum(linked(r, text) for r in rows) > 1:
            yield f'{text} Duplicate specificational attachment.'
        if not any(linked(r, text) for r in rows):
            yield f'{text} Missing nominal argument or wrong clause.'
        if any('nominal_content_rel' in r and (text in LOCAL or not linked(r, text)) for r in rows):
            yield f'{text} Incorrect or redundant extraposition.'
