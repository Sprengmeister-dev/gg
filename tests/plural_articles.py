"""Definite plural sharing requires two distinct definite restrictors."""
import re
from coord_root import SENTENCE_ROOTS

GOOD = {}
for conj in ['und', 'oder', 'sowie']:
    for right, kind in [('Studierenden', 'substantive'), ('jungen Frauen', 'attributive')]:
        for frame in ['Die Lehrer {} {} kommen.', 'Er sieht die Lehrer {} {}.',
                      'Er hilft den Lehrern {} {}.', 'Die Fragen der Lehrer {} {} fehlen.']:
            GOOD[frame.format(conj, right)] = (conj, kind)
GOOD['Die jungen Lehrer und älteren Schüler kommen.'] = ('und', 'attributive')
GOOD['Die Lehrer und Geflüchteten kommen.'] = ('und', 'substantive')
DEICTIC = 'Die Lehrer und die Studierenden kommen.'
CONTROL = ['Die Lehrer und Studierende kommen.', 'Die Lehrer und die Geflüchteten kommen.',
           'Die Lehrer und die jungen Frauen kommen.', 'Die Frauen und Kinder kommen.',
           'Die Eltern und Kinder kommen.', 'Die Lehrer und ihre Schüler kommen.',
           'Die Lehrer und junge Frauen kommen.', 'Viele Lehrer und Studierende kommen.']
BAD = ['Lehrer und jungen Frauen kommen.', 'Die Lehrer und jungen Schüler kommt.',
       'Die Lehrer und jungen Schülern kommen.', 'Die Lehrer und studierenden kommen.',
       'Die Lehrer oder Studierenden kommt.', 'Die Lehrer kommen und jungen Schüler.',
       'Die Lehrer und Studierenden kommt.', 'Die Lehrer sowie jungen Frauen kommt.',
       'Die Lehrer, und jungen Frauen kommen.']
SENTENCES = [*GOOD, *CONTROL, *BAD, DEICTIC]


def linked(line, conj, kind, first='_lehrer_n_rel'):
    if 'plural-article-' + kind + ' ' not in line:
        return False
    group = re.search(fr'"_{conj}_coord_rel"<[^>]*> LBL: (h\d+) ARG0: (x\d+).*?'
                      r'L-INDEX: (x\d+) .*?R-INDEX: (x\d+)', line, re.I)
    if not group:
        return False
    _, idx, left, right = group.groups()
    if len({idx, left, right}) != 3:
        return False
    pred = 'abstr_nom_rel' if kind == 'substantive' else r'_[^" ]+_n_rel'
    for arg, name in [(left, first), (right, pred)]:
        nominal = re.search(fr'"{name}"<[^>]+> LBL: (h\d+) ARG0: {arg}\b', line)
        quant = re.search(fr'"_def_q_rel"<[^>]+> LBL: h\d+ ARG0: {arg}\b[^>]*? RSTR: (h\d+)', line)
        if not nominal or not quant or f'{quant[1]} qeq {nominal[1]}' not in line:
            return False
    return bool(re.search(fr'"udef_q_rel"<[^>]+> LBL: h\d+ ARG0: {idx}\b', line))


def deictic_object(line):
    """The second die can be the object of transitive studieren."""
    pron = re.search(r'"_pron_n_deictic_rel"<15:18> LBL: h\d+ ARG0: (x\d+)', line)
    return (line.count('det-nbar ') == 1 and pron and
            re.search(fr'"_studieren_v_n-a-haben_rel"<19:31>[^>]*? ARG2: {pron[1]}\b', line))


def run(parse, ace, image):
    rows = parse(ace, image, SENTENCES, trees=True, roots=SENTENCE_ROOTS)
    for text, readings in zip(SENTENCES, rows):
        shared = [line for line in readings if 'plural-article-' in line]
        if text == DEICTIC:
            if not any('plural-article-' not in r and r.count('det-nbar ') == 2 for r in readings):
                yield f'{text} Missing independent articles.'
            if not all(deictic_object(r) and linked(r, 'und', 'substantive') for r in shared):
                yield f'{text} The second article cannot be realized twice.'
        elif text in GOOD:
            # Both [Fragen der Lehrer] und [Studierenden] and Fragen
            # [der Lehrer und Studierenden] are possible attachments.
            lower = [linked(line, *GOOD[text]) for line in shared]
            upper = [text.startswith('Die Fragen der ') and linked(line, *GOOD[text], '_frage_n_rel')
                     for line in shared]
            if not any(lower) or not all(a or b for a, b in zip(lower, upper)):
                yield f'{text} Missing or incorrectly quantified plural sharing ({len(shared)}).'
        elif text in CONTROL and (not readings or shared):
            yield f'{text} Independent coordination lost or spurious sharing.'
        elif text in BAD and readings:
            yield f'{text} Unexpected analysis.'
