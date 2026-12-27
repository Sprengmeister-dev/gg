"""Distinguish predicative complements from free adjuncts and results."""
import re
from coord_root import SENTENCE_ROOTS
from coord_series import predicates

WORDS = ('begeistert besorgt bestürzt dankbar empört enttäuscht entsetzt erfreut '
         'erleichtert erstaunt froh glücklich optimistisch schockiert sicher stolz '
         'traurig überzeugt überrascht verärgert wütend zufrieden zuversichtlich').split()
FRAMES = {'gibt': '_geben_v_refl-state-haben_rel', 'zeigt': '_zeigen_v_refl-state-haben_rel'}
CONTENT = {f'Er ist {word}, dass Paul kommt.': ('', word) for word in WORDS}
for form, name in FRAMES.items():
    for word in ['überzeugt', 'zuversichtlich', 'enttäuscht', 'sicher', 'optimistisch']:
        CONTENT[f'Er {form} sich {word}, dass Paul kommt.'] = name, word

QUESTIONS = {
    'Ich bin mir nicht sicher, ob Paul kommt.': 'sicher',
    'Er ist sich nicht sicher, ob Paul kommt.': 'sicher',
    'Sie ist sich unsicher, ob Paul kommt.': 'unsicher',
    'Sie ist unsicher, ob Paul kommt.': 'unsicher',
    'Ich bin mir nicht sicher, wann Paul kommt.': 'sicher',
}
CONTENT.update({
    'Ich bin mir sicher, dass Paul kommt.': ('', 'sicher'),
    'Er ist sich sicher, dass Paul kommt.': ('', 'sicher'),
    'Sie ist sich bewusst, dass Paul kommt.': ('', 'bewusst'),
    'Ich bin mir bewusst, dass Paul kommt.': ('', 'bewusst'),
    'Sie sind sich einig, dass Paul kommt.': ('', 'einig'),
    'Er ist sich gewiss, dass Paul kommt.': ('', 'gewiss'),
})
STATES = {
    f'Er {form} sich {word}.': (name, word)
    for form, name in FRAMES.items() for word in ['müde', 'gelassen', 'überzeugt', 'zuversichtlich']
}
STATES.update({
    'Er fühlt sich müde.': ('_fühlen_v_refl-haben_rel', 'müde'),
    'Er hat sich zuversichtlich gezeigt.': (FRAMES['zeigt'], 'zuversichtlich'),
    'Ich weiß, dass er sich überzeugt gibt.': (FRAMES['gibt'], 'überzeugt'),
    'Sie gibt sich sehr zuversichtlich.': (FRAMES['gibt'], 'zuversichtlich'),
    'Sie zeigt sich sehr zuversichtlich.': (FRAMES['zeigt'], 'zuversichtlich'),
})
GOOD = ['Sie gibt dem Mann das Buch.', 'Ich zeige dir das Haus.', 'Sie zeigt sich im Garten.',
        'Das Kind fühlt sich wohl.', 'Sie ist so froh, dass sie tanzt.', 'Es ist traurig, dass er geht.']
BAD = [
    f'Er ist {word}{clause}.' for word in ['froh', 'dankbar', 'überzeugt', 'zuversichtlich']
    for clause in [' dass Paul kommt', ', dass kommt Paul', ', dass Paul kommen']
]
EXCLUDE = [
    'Er zeigt mir das Haus.', 'Er zeigt sich.', 'Er gibt ihr das Buch.',
    'Er gibt sich das Buch.', 'Ich gebe mir Mühe.', 'Er gibt mich überzeugt.',
    'Ich zeige mir zufrieden.', 'Er zeigt uns enttäuscht.', 'Wir geben sich müde.',
    'Er zeigt sich überzeugten.', 'Sie gibt sich überzeugte.',
]
BAD.extend(['Er ist mir sicher, dass Paul kommt.', 'Ich bin mich sicher, dass Paul kommt.',
            'Ich bin mir nicht sicher ob Paul kommt.', 'Er ist sich unsicher, ob kommt Paul.',
            'Er fühlt sich gewandert.', 'Er fühlt sich gelaufen.', 'Er fühlt sich geschwommen.'])
GOOD.extend(['Er ist sich sicher.', 'Er ist sich sicher, wer kommt.', 'Ich fühle mich verstanden.'])
SENTENCES = [*QUESTIONS, *CONTENT, *STATES, *GOOD, *BAD, *EXCLUDE]


def matches(row, name, word, content):
    eps = {ep['name']: ep for ep in predicates(row)}
    adj = eps.get('_' + word + '_a_rel')
    if not adj or not adj.get('ARG1', '').startswith('x'):
        return False
    if name:
        verb = eps.get(name, {})
        holes = dict(re.findall(r'(h\d+) qeq (h\d+)', row.partition(' ; ')[0]))
        if (verb.get('ARG1') != adj['ARG1'] or verb.get('ARG2') == adj['LBL']
                or holes.get(verb.get('ARG2')) != adj['LBL']):
            return False
    if content:
        lower = eps.get('_kommen_v_n-sein_rel', {})
        return (adj.get('ARG2') == lower.get('LBL') and lower.get('ARG1')
                and lower['ARG1'] == eps.get('named_rel', {}).get('ARG0')
                and lower['ARG1'] != adj['ARG1'])
    return True


def embedded_question(row):
    # The event can first be introduced by a wh-adjunct.
    target = next((ep['ARG0'] for ep in predicates(row)
                   if ep['name'] == '_kommen_v_n-sein_rel'), None)
    return target and re.search(r'\b' + target + r' \[ e [^]]*SF: ques', row.partition(' ; ')[0])


def run(parse, ace, image):
    rows = parse(ace, image, SENTENCES, roots=SENTENCE_ROOTS, trees=True)
    for text, readings in zip(SENTENCES, rows):
        if text in EXCLUDE:
            if any(pred in row for pred in FRAMES.values() for row in readings):
                yield f'{text} Unlicensed presentation frame.'
        elif bool(readings) != (text not in BAD):
            yield f'{text} Unexpected acceptability.'
        elif text in QUESTIONS:
            if not any(matches(r, '', QUESTIONS[text], True)
                       and 'SF: prop' in r.split('RELS:', 1)[0]
                       and embedded_question(r) for r in readings):
                yield f'{text} Missing embedded question or wrong scope.'
        elif text in CONTENT or text in STATES:
            name, word = CONTENT.get(text) or STATES[text]
            if not any(matches(r, name, word, text in CONTENT) for r in readings):
                yield f'{text} Missing holder, scoped property or content.'
