"""Distinguish governed PAVs from high or incidental modifiers."""
from coord_root import SENTENCE_ROOTS

DA = 'rp-pron-full_infl_rule'
HIER = 'rp-hier-pron-full_infl_rule'
TARGETS = {
    'Was steckt dahinter?': (DA, '_jen_q_rel', '_stecken_v_n-hinter-haben_rel'),
    'Er leidet darunter.': (DA, '_jen_q_rel', '_leiden_v_n-unter-haben_rel'),
    'Er leidet hierunter.': (HIER, '_dies_q_rel', '_leiden_v_n-unter-haben_rel'),
    'Er denkt hieran.': (HIER, '_dies_q_rel', 'an-appr'),
    'Er wartet hierauf.': (HIER, '_dies_q_rel', 'auf-appr'),
    'Er freut sich hierüber.': (HIER, '_dies_q_rel', 'ueber-appr'),
    'Worunter leidet er?': ('comp-slash-intro', 'wh_q_rel', '_leiden_v_n-unter-haben_rel'),
    'Wohinter steckt er?': ('comp-slash-intro', 'wh_q_rel', '_stecken_v_n-hinter-haben_rel'),
    'Er ist dafür.': ('dafür-stance', '_für_p_rel'),
    'Sie ist dagegen.': ('dagegen-stance', '_gegen_p_rel'),
    'Ist er dafür?': ('dafür-stance', '_für_p_rel'),
    'Dagegen ist er.': ('dagegen-stance', '_gegen_p_rel'),
    'Er ist gegen den Plan.': ('gegen-appr-prd', '_gegen_p_rel'),
    'Er ist für den Plan.': ('fuer-appr-prd', '_für_p_rel'),
    'Ich glaube, dass er dafür ist.': ('dafür-stance', '_für_p_rel'),
}
BAD = ['Er freut sich hierrüber.', 'Er leidet darunterr.', 'Er wartet hierrauf.',
       'Er ist gegen dem Mann.', 'Sie ist für dem Mann.', 'Er ist dafür den Plan.',
       'Sie ist dagegen dem Plan.', 'Er steckt dahinter dem Mann.',
       'Wounter leidet er?', 'Worhinter steckt er?']
SENTENCES = [*TARGETS, *BAD]


def run(parse, ace, image):
    rows = parse(ace, image, SENTENCES, roots=SENTENCE_ROOTS, trees=True)
    for text, readings in zip(SENTENCES, rows):
        if text in BAD:
            if readings:
                yield f'Unexpected analysis: {text}'
        elif not any(all(part in r for part in TARGETS[text]) for r in readings):
            yield f'Missing governed reading: {text}'
