"""Contraction changes the internal realization of D, not the external PP target."""
from coord_root import SENTENCE_ROOTS
from questions import linked

CASES = [
    ('Der {} Garten schlafende Mann wartet.', 'im', 'in dem', 'in_p_loc', 'schlafen_v_n-haben'),
    ('Der {} Bahnhof wartende Mann kommt.', 'am', 'an dem', 'an_p_loc', 'warten-auf_v_n-haben'),
    ('Die {} Bahnhof fahrende Frau kommt.', 'zum', 'zu dem', 'zu_p', 'fahren_v_n-sein'),
    ('Die {} Haus gehende Frau wartet.', 'ins', 'in das', 'in_p_dir', 'gehen_v_n-sein'),
    ('Die {} Spiel verletzte Frau kommt.', 'beim', 'bei dem', 'bei_p', 'verletzen_v_n-a-haben'),
    ('Die {} Montag beschlossenen Maßnahmen gelten.', 'am', 'an dem', 'an_p_loc', 'beschließen_v_n-a-haben'),
    ('Die {} vergangenen Jahr gestiegenen Kosten sind hoch.', 'im', 'in dem', 'in_p_loc', 'steigen_v_n-sein'),
]
TARGETS = {pattern.format(form): (f'_{p}_rel', f'_{verb}_rel')
           for pattern, short, full, p, verb in CASES for form in (short, full)}
GOOD = [
    'Er sieht den im Garten schlafenden Mann.', 'Die im Garten schlafende Frau wartet.',
    'Ein im Garten schlafender Mann wartet.', 'Im Garten schlafende Männer warten.',
    'Der im Garten den Baum fällende Mann kommt.', 'Der im Garten dem Mann helfende Junge kommt.',
    'Die im Garten und Haus schlafende Frau wartet.', 'Der im Garten arbeitende alte Mann kommt.',
    'Die im Januar gestiegenen Kosten sind hoch.', 'Die im Mai gestiegenen Kosten sind hoch.',
    'Die am Montag beschlossenen Maßnahmen gelten ab Montag.',
    'Die vom Minister angekündigte Entscheidung ist richtig.',
]
BAD = [
    'Der im Küche schlafende Mann wartet.', 'Der im den Garten schlafende Mann wartet.',
    'Der im dem Garten schlafende Mann wartet.', 'Der in den Garten schlafende Mann wartet.',
    'Der ins Garten gehende Mann wartet.', 'Der ins Haus gehenden Mann wartet.',
    'Die zur Bahnhof fahrende Frau kommt.', 'Die zum Stadt fahrende Frau kommt.',
    'Die am Montag beschlossene Maßnahmen gelten.', 'Die am Montag beschlossenen Maßnahmen gilt.',
    'Der im kaltem Garten schlafende Mann wartet.', 'Der im Garten schlafenden Mann wartet.',
    'Der im Garten den Mann schlafende Mann wartet.', 'Der im Garten fällende Mann kommt.',
    'Der im Garten den Mann helfende Junge kommt.',
]
SENTENCES = [*TARGETS, *GOOD, *BAD]


def run(parse, ace, image):
    rows = parse(ace, image, SENTENCES, roots=SENTENCE_ROOTS, trees=True)
    for text, readings in zip(SENTENCES, rows):
        if text in BAD:
            if readings:
                yield f'Unexpected attributive PP analysis for {text}'
        elif not readings:
            yield f'Missing attributive PP analysis for {text}'
        elif text in TARGETS:
            prep, verb = TARGETS[text]
            if not any(linked(r, prep, 'ARG1', verb) for r in readings):
                yield f'Missing participle attachment for {text}'
