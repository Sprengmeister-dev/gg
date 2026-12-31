"""Event headings, detached circumstantials and explicit elaboration."""
from coord_root import SENTENCE_ROOTS
from questions import linked

# Require both the construction and the attachment. A coincidental
# coordination or a parse with an implicit reporting verb is inadequate.
CASES = {
    'Das Spiel – wer gewinnt?': ('event-dash-frame', 'frame_topic_rel', '_gewinnen_v_n-haben_rel', '_spiel_n_rel'),
    'Neue Wahl – wer gewinnt?': ('bare-event-dash-frame', 'frame_topic_rel', '_gewinnen_v_n-haben_rel', '_wahl_n_rel'),
    'Die Wahl: „Wer gewinnt?“': ('quoted-event-frame', 'frame_topic_rel', '_gewinnen_v_n-haben_rel', '_wahl_n_rel'),
    'Neue Wahl: „Wer gewinnt?“': ('quoted-bare-event-frame', 'frame_topic_rel', '_gewinnen_v_n-haben_rel', '_wahl_n_rel'),
    'Die Wahl: „Der Mann gewinnt.“': ('quoted-event-frame', 'frame_topic_rel', '_gewinnen_v_n-haben_rel', '_wahl_n_rel'),
    'Nach der Wahl – wer gewinnt?': ('circumstantial-dash-frame', '_nach_p_rel', '_gewinnen_v_n-haben_rel', '_wahl_n_rel'),
    'Nach der Wahl: „Wer gewinnt?“': ('quoted-pp-frame', '_nach_p_rel', '_gewinnen_v_n-haben_rel', '_wahl_n_rel'),
}
for mark in (',', ' –', ' -', ' —'):
    CASES[f'Er arbeitet{mark} und zwar in Berlin.'] = (
        'explicative-pp', 'elaboration_rel', '_arbeiten_v_n-haben_rel', '_in_p_loc_rel')
    CASES[f'Er arbeitet{mark} und zwar heute.'] = (
        'explicative-adverb', 'elaboration_rel', '_arbeiten_v_n-haben_rel', '_heute_a_rel')
INTERVALS = {
    f'{adv} {prep} {anchor} kommt er.': (f'_{adv.lower()}_a_interval_rel', relation)
    for prep, anchor, relation, words in [
        ('nach', 'der Wahl', '_nach_p_rel', 'Kurz Lange Lang Direkt Unmittelbar Weit'),
        ('vor', 'dem Spiel', '_vor_p_loc_rel', 'Kurz Lange Lang Knapp'),
        ('vor', 'Mitternacht', '_vor_p_time_rel', 'Kurz Lange Lang Knapp Direkt Unmittelbar Weit'),
    ] for adv in words.split()
}
GOOD = {'Er arbeitet – auch heute.': 'dash-advp-afterthought',
        'Er hat – nur heute – gearbeitet.': 'dash-interposed-advp',
        'Er hat – heute – gearbeitet.': 'dash-interposed-adverb',
        'Er schläft – auch heute – gut.': 'dash-interposed-advp'}
for text in (
    'Die Frau kommt, und zwar in den Garten.', 'Er fährt – und zwar in die Stadt.',
    'Er wirft den Ball, und zwar in den Garten.', 'Peter arbeitet – und zwar im Garten.',
    'Er hat das Buch gelesen, und zwar im Garten.',
    'Er liest, und zwar in der Stadt.', 'Er läuft, und zwar in den Garten.',
):
    GOOD[text] = 'explicative-pp'
GOOD['Die Frau ist müde, und zwar heute.'] = 'explicative-adverb'
BAD = [
    'Er hat das Buch gelesen, – auch heute.',
    'Er hat das Buch gelesen, und zwar in den Garten.',
    'Peter arbeitet – und zwar in den Garten.',
    'Der Mann ist müde, und zwar in den Garten.',
    'Die Frau ist glücklich, und zwar in die Stadt.',
    'Der Mann ist müde in den Garten.', 'Er lernt in den Garten.',
    'Er liest das Buch in den Garten.', 'Er liest die Zeitung in die Stadt.',
    'Sie liest den Roman in den Garten.',

    'In die Stadt – wer gewinnt?', 'In die Stadt: „Wer gewinnt?“',
    'Das Spiel – wer gewinnen?', 'Der Mann – wer gewinnt?', 'Die Wahl – den Mann.',
    'Neue Wahl: „Der Mann gewinnt“', 'Die Wahl: „Wer gewinnt?', 'Die Wahl: „Wer gewinnen?“',
    'Er arbeitet und zwar in Berlin.', 'Er arbeitet, und zwar.', 'Er arbeitet – und zwar in.',
    'Er arbeitet, und zwar nicht.', 'Er arbeitet – und zwar sehr.', 'Er arbeitet, und zwar sogar.',
    'Er arbeitet, und zwar heute', 'Er arbeitet, und zwar in den Berlin.',
    'Kurz nach dem Mann arbeitet er.', 'Kurz nach die Wahl kommt er.',
    'Kurz kurz nach der Wahl kommt er.', 'Kurz vor den Mann kommt er.',
]
GOAL_HOST = {
    'Die Reise in die Stadt war schön.': '_reise_n_rel',
    'Er bringt das Buch in den Garten.': '_bringen_v_n-a-haben_rel',
    'Er wirft den Ball, und zwar in den Garten.': '_werfen_v_n-a-haben_rel',
}
PLAIN = [
    'Die Reise in die Stadt war schön.', 'Er bringt das Buch in den Garten.',
    'Er liest das Buch über die Stadt.', 'Er liest die Zeitung im Garten.',
    'Er hat den Ball in den Garten geworfen.', 'Er arbeitet in Berlin.',
    'Er arbeitet bis in die Nacht.', 'Er liest über die Stadt.',
    'Er liest bis in die Nacht.', 'Er hat das Fenster geöffnet.',
    'Sie ist in Berlin.', 'Er fährt in die Stadt.', 'Sie lernt in der Stadt.',
]
SENTENCES = [*CASES, *INTERVALS, *GOOD, *PLAIN, *BAD]


def run(parse, ace, image):
    rows = parse(ace, image, SENTENCES, roots=SENTENCE_ROOTS, trees=True)
    for text, readings in zip(SENTENCES, rows):
        if text in GOAL_HOST and (not readings or not all(
                linked(r, '_in_p_dir_rel', 'ARG1', GOAL_HOST[text]) for r in readings)):
            yield f'Wrong host for spatial goal in {text}'
        if text in BAD:
            if readings:
                yield f'Unexpected analysis in {text}'
        elif text in PLAIN:
            if not readings:
                yield f'Lost independent construction in {text}'
        elif text in CASES:
            rule, rel, host, argument = CASES[text]
            if not any(' ' + rule + ' ' in r and linked(r, rel, 'ARG1', host)
                       and linked(r, rel, 'ARG2', argument)
                       and ('?' not in text or 'SF: ques' in r)
                       and ('und zwar' not in text or linked(r, argument, 'ARG1', host))
                       for r in readings):
                yield f'Missing attachment or force in {text}'
        elif text in INTERVALS:
            differential, pp = INTERVALS[text]
            if not any(linked(r, differential, 'ARG1', pp)
                       and linked(r, pp, 'ARG1', '_kommen_v_n-sein_rel') for r in readings):
                yield f'Missing temporal differential in {text}'
        elif not any(GOOD[text] in r for r in readings):
            yield f'Missing detached modifier in {text}'
