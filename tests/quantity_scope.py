"""Cardinal scope, case, compatible thresholds and distribution."""
import re
from coord_root import SENTENCE_ROOTS

SCOPE = 'Jeweils bis zu drei Männer kommen.'
GOOD = [
    'Er zahlt je einen Euro.', 'Er kommt mit je einem Euro.', 'Jeweils ein Euro fehlt.',
    'Er spricht von jeweils einem Euro.', 'Er spricht von mindestens einem Euro.',
    SCOPE, 'Je zwei Männer kommen.', 'Je vier Kinder schlafen.',
    'Er spricht von je vier Frauen.', 'Er spricht von je einer Frau.',
    'Er spricht von je einem Mann.', 'Er spricht von je bis zu fünf Männern.',
    'Er spricht von höchstens einem Mann.', 'Er spricht von mindestens einer Frau.',
    'Jeweils höchstens drei Kinder schlafen.', 'Jeweils über zehn Frauen kommen.',
    'Jeweils rund zehn Frauen kommen.', 'Jeweils mindestens drei Frauen kommen.',
    'Er spricht von zusätzlich zehn Euro.', 'Er spricht von derzeit zehn Euro.',
    'Er spricht von zusammen zehn Euro.', 'Er spricht von zehn Euro.',
    'Er zahlt je zwei Euro.', 'Er zahlt je vier Euro.', 'Er kommt mit je zehn Männern.',
    'Er wohnt bei je drei Männern.', 'Er lebt mit je vier Kindern.',
    'Er zahlt je einen Betrag.', 'Er spricht von jeweils zehn.',
]
BAD = [
    'Je drei Männer kommt.', 'Je jeweils drei Männer kommen.',
    'Jeweils je drei Männer kommen.', 'Je je drei Männer kommen.', 'Je Mann kommen.',
    'Er spricht von je eine Frau.', 'Er spricht von je einen Mann.',
    'Er spricht von je den Männern.', 'Er spricht von je dem Mann.',
    'Bis zu bis zu drei Männer schlafen.', 'Höchstens höchstens fünf Männer kommen.',
    'Er spricht von je.', 'Je drei Kinder schläft.', 'Jeweils höchstens drei Kinder schläft.',
    'Er wohnt bei je drei Männer.', 'Er kommt mit je zehn Männer.', 'Er lebt mit je vier Kinder.',
]
SENTENCES = GOOD + BAD


def ordered(r):
    def scope(pred):
        return re.search(r'"'+re.escape(pred)+r'"<[^>]+> LBL: (h\d+) ARG1: (h\d+)', r)
    outer, threshold = scope('_jeweils_a_distrib_rel'), scope('_bis+zu_a_bound_rel')
    count = re.search(r'card_rel<[^>]+> LBL: (h\d+) CARG: "3" ARG1: (x\d+)', r)
    return (outer and threshold and count and
            f'{outer[2]} qeq {threshold[1]}' in r and f'{threshold[2]} qeq {count[1]}' in r and
            re.search(fr'"_mann_n_rel"<[^>]+> LBL: h\d+ ARG0: {count[2]}\b', r))


def run(parse, ace, image):
    for t, rs in zip(SENTENCES, parse(ace, image, SENTENCES, roots=SENTENCE_ROOTS, trees=True)):
        if bool(rs) != (t in GOOD):
            yield f'{t} Unexpected acceptability.'
        if t == SCOPE and (len(rs) != 1 or not ordered(rs[0])):
            yield f'{t} Check distribution over the bound and the cardinal argument.'
