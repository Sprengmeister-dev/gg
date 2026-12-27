"""Sentence roots, case concord, embedded question binding and MRS scope."""
import re

from coord_root import SENTENCE_ROOTS
from questions import linked

# The historical attachment suite includes predicative 'aus' as a
# secondary state in both of these viewpoint examples.
ATTACHMENT_COUNTS = {
    'Wird der Mann von der Brücke aus gesehen worden sein?': 4,
    'Der Mann wurde von der Frau von der Brücke aus gesehen.': 6,
}
TOPIC = {
    'Wie weit er reist, sagt etwas darüber aus, wann er ankommt.': (
        '_aus+sagen_v_h-a-topic-h-haben_rel',
        [('ARG1', '_reisen_v_n-sein_rel'), ('ARG3', '_an+kommen_v_n-sein_rel')]),
    'Er sagt etwas darüber aus, wie weit er reist.': (
        '_aus+sagen_v_n-a-topic-h-haben_rel', [('ARG3', '_reisen_v_n-sein_rel')]),
    'Er hat etwas darüber ausgesagt, wie weit er reist.': (
        '_aus+sagen_v_n-a-topic-h-haben_rel', [('ARG3', '_reisen_v_n-sein_rel')]),
    'Ich weiß, dass er etwas darüber aussagt, wie weit er reist.': (
        '_aus+sagen_v_n-a-topic-h-haben_rel', [('ARG3', '_reisen_v_n-sein_rel')]),
}
COMPARE = {
    'Er schläft wie ein Kind.': ('_schlafen_v_n-haben_rel', '_kind_n_rel'),
    'Wie ein Kind schläft er.': ('_schlafen_v_n-haben_rel', '_kind_n_rel'),
    'Wie der Mann schläft die Frau.': ('_schlafen_v_n-haben_rel', '_mann_n_rel'),
    'Ein Mann wie er schläft.': ('_mann_n_rel', '_pron_n_ppro_rel'),
    'Männer wie er schlafen.': ('_mann_n_rel', '_pron_n_ppro_rel'),
    'Einem Mann wie ihm hilft Peter.': ('_mann_n_rel', '_pron_n_ppro_rel'),
    'Einen Mann wie ihn kennt Peter.': ('_mann_n_rel', '_pron_n_ppro_rel'),
}
QUESTION = {
    'Wann er schläft, weiß ich.': ('_wissen_v_n-h-haben_rel', 'ARG2', '_schlafen_v_n-haben_rel'),
    'Warum er schläft, weiß ich.': ('_wissen_v_n-h-haben_rel', 'ARG2', '_schlafen_v_n-haben_rel'),
    'Wie weit er reist, weiß ich.': ('_wissen_v_n-h-haben_rel', 'ARG2', '_reisen_v_n-sein_rel'),
    'Wovon sie geredet haben, weiß ich nicht.': ('_wissen_v_n-h-haben_rel', 'ARG2', '_reden_v_n-von-haben_rel'),
    'Wann er schläft, ist wichtig.': ('_wichtig_a_rel', 'ARG1', '_schlafen_v_n-haben_rel'),
    'Wann er schläft, interessiert mich.': ('_interessieren_v_h-a-haben_rel', 'ARG1', '_schlafen_v_n-haben_rel'),
    'Mich interessiert, wann er schläft.': ('_interessieren_v_h-a-haben_rel', 'ARG1', '_schlafen_v_n-haben_rel'),
    'Wie weit er reist, sagt nichts aus.': ('_aus+sagen_v_h-a-haben_rel', 'ARG1', '_reisen_v_n-sein_rel'),
}
CONTROLS = [
    'Wie sein Bruder schläft Peter.', 'Peter schläft wie sein Bruder.',
    'Er schläft wie ich.', 'Wie fast alle Männer erlebte auch Peter einen Einbruch.',
    'Er lief so schnell wie der Mann.', 'Er ist so groß wie sein Bruder.',
    'Er ist größer als sein Bruder.', 'Er lief schneller als der Mann.',
    'Wer ihm hilft, weiß ich.', 'Wo er wohnt, weiß ich.', 'Wie alt er ist, weiß ich.',
    'Wie viele Bücher er liest, weiß ich.', 'Welches Buch er liest, weiß ich.',
    'Wem er hilft, weiß ich.', 'Wen er sieht, weiß ich.',
    'Woher er kommt, weiß ich.', 'Wohin er geht, weiß ich.',
    'Worüber sie sich unterhalten haben, weiß ich nicht.',
    'Ob er schläft, interessiert mich.', 'Dass er schläft, interessiert mich.',
    'Er fragt, wie es mir geht.', 'Wie schläft er?', 'Wie alt ist er?',
    'Wann schläft er, und wo?', 'Ich weiß, wann er schläft.', 'Er sagt, dass sie kommt.',
    'Das Licht ist aus.', 'Der Film ist aus.', 'Er macht das Licht aus.',
    'Er sagt vor Gericht aus.', 'Der Zeuge sagt aus, dass er schläft.',
]
NEG = [
    'Er sagt dem Mann darüber aus, wie weit er reist.',
    'Er sagt etwas darauf aus, wie weit er reist.',
    'Er sagt etwas danach aus, wie weit er reist.',
    'Er sagt etwas darüber aus wann er ankommt.',
    'Wie weit er reist, sagen nichts aus.',
    'Männer wie ihn schlafen.', 'Männer wie ihm schlafen.',
    'Einem Mann wie ihn hilft Peter.', 'Einen Mann wie ihm kennt Peter.',
    'Er hilft einem Mann wie ihn.', 'Er kennt einen Mann wie ihm.',
    'Er schläft wie einen Mann.', 'Wie einen Mann schläft er.', 'Wie einem Mann schläft er.',
    'Er schläft wie einem Kind.', 'Wie mich schläft er.', 'Wie ihn schläft er.',
    'Er lief schneller wie der Mann.', 'Er läuft langsamer wie der Mann.',
    'Er ist größer wie sein Bruder.', 'Er ist größer wie ich.',
    'Wann er schläft, glaube ich.', 'Wann er schläft, behaupte ich.',
    'Wann er schläft, hoffe ich.', 'Dass er schläft, frage ich mich.',
    'Ich hoffe, wann er schläft.', 'Ich behaupte, wann er schläft.',
    'Wie wie die Frau schläft er.', 'Wann er schläft weiß ich.',
    'Wann er schlafen, weiß ich.', 'Wann er schläft, ich weiß.',
    'Warum er schläft, besucht Peter die Frau.', 'Wann er schläft, trinkt Peter den Wein.',
    'Wie weit er reist, schläft Peter.', 'Wie weit er reist, liest Peter das Buch.',
    'Wo er wohnt, interessiert dem Mann.', 'Ob er kommt, interessiert.',
    'Wie er arbeitet, sagt den Mann aus.', 'Ob er kommt, sagt dem Mann aus.',
]
SENTENCES = [*TOPIC, *COMPARE, *QUESTION, *CONTROLS, *NEG]


def selected(row, source, role, target):
    # Unlike a nominal object, the clause is selected by its local handle.
    predicates = dict(re.findall(r'\[ "([^"]+)"<[^>]+> LBL: (.*?)(?=  \[ | > HCONS:)', row))
    if source not in predicates or target not in predicates:
        return False
    handle = predicates[target].split()[0]
    return (f'{role}: {handle} ' in predicates[source] and 'wh_q_rel' in row
            and ' int-clause ' in row and 'SF: prop ]' in row.split(' RELS:')[0])


def check(rows):
    for text, readings in zip(SENTENCES, rows):
        if bool(readings) != (text not in NEG):
            yield f'{text} Unexpected sentence classification.'
        elif text in TOPIC:
            pred, roles = TOPIC[text]
            if not any(all(selected(r, pred, *role) for role in roles) for r in readings):
                yield f'{text} Missing selected clause or incorrect role in the same reading.'
        elif text in COMPARE:
            if not any(all(linked(r, '_wie_p_compare_rel', role, pred)
                           for role, pred in zip(('ARG1', 'ARG2'), COMPARE[text])) for r in readings):
                yield f'{text} Missing comparison anchor or standard.'
        elif text in QUESTION and not any(selected(r, *QUESTION[text]) for r in readings):
            yield f'{text} Missing interrogative argument or incorrect matrix force.'


def run(parse, ace, image):
    return check(parse(ace, image, SENTENCES, roots=SENTENCE_ROOTS, trees=True))
