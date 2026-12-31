"""An implicit recipient leaves theme selection and verbal morphology intact."""
from coord_root import SENTENCE_ROOTS
from coord_series import predicates

# Lexical predication, finite verb, theme, separated particle.
FRAMES = [
    ('mit+bringen', 'bringt', 'das Buch', 'mit'),
    ('aus+leihen', 'leiht', 'das Buch', 'aus'),
    ('aus+teilen', 'teilt', 'die Bücher', 'aus'),
    ('aus+händigen', 'händigt', 'das Buch', 'aus'),
    ('dar+bieten', 'bietet', 'das Lied', 'dar'),
    ('durch+geben', 'gibt', 'die Meldung', 'durch'),
    ('zu+faxen', 'faxt', 'den Text', 'zu'),
    ('zu+rufen', 'ruft', 'den Namen', 'zu'),
    ('diktieren', 'diktiert', 'den Text', ''),
    ('kredenzen', 'kredenzt', 'den Wein', ''),
    ('offerieren', 'offeriert', 'den Wein', ''),
    ('schenken', 'schenkt', 'das Buch', ''),
    ('spendieren', 'spendiert', 'das Bier', ''),
    ('verleihen', 'verleiht', 'das Buch', ''),
    ('verschreiben', 'verschreibt', 'das Medikament', ''),
    ('erleichtern', 'erleichtert', 'die Aufgabe', ''),
    ('übermitteln', 'übermittelt', 'den Brief', ''),
    ('versperren', 'versperrt', 'den Weg', ''),
    ('weisen', 'weist', 'den Weg', ''),
    ('schulden', 'schuldet', 'das Geld', ''),
    ('erstatten', 'erstattet', 'die Kosten', ''),
    ('überreichen', 'überreicht', 'das Buch', ''),
]
EXPECTED = {
    ' '.join(filter(bool, ['Peter', verb, dat, theme, particle])) + '.':
        ('_' + name + '_v_n-a-d-haben_rel', bool(dat))
    for name, verb, theme, particle in FRAMES for dat in ('', 'ihr')
}
PARTICIPLES = [
    'mitgebracht', 'ausgeliehen', 'ausgeteilt', 'ausgehändigt', 'dargeboten',
    'durchgegeben', 'zugefaxt', 'zugerufen', 'diktiert', 'kredenzt', 'offeriert',
    'geschenkt', 'spendiert', 'verliehen', 'verschrieben',
    'erleichtert', 'übermittelt', 'versperrt', 'gewiesen', 'geschuldet', 'erstattet', 'überreicht',
]
assert len(PARTICIPLES) == len(FRAMES)
for (name, _, theme, _), part in zip(FRAMES, PARTICIPLES):
    for dat in ('', 'ihr '):
        EXPECTED[f'Peter hat {dat}{theme} {part}.'] = ('_' + name + '_v_n-a-d-haben_rel', bool(dat))
EXPECTED.update({
    'Den Text diktiert Peter.': ('_diktieren_v_n-a-d-haben_rel', False),
    'Das Buch schenkt Peter ihr.': ('_schenken_v_n-a-d-haben_rel', True),
})
GOOD = ['Sie weist die Richtung.', 'Den Weg weist die Frau.', 'Er weist einen neuen Weg.',
        'Er hat den Pfad gewiesen.', 'Die Frau weist den Kurs.', 'Er weist den Ausweg.',
        'Der Weg wird gewiesen.', 'Er weist das Ziel.', 'Sie weist die Marschrichtung.',
        'Das Buch wird mitgebracht.', 'Der Text wird diktiert.',
        'Ich weiß, dass er das Buch mitbringt.', 'Ich weiß, dass er ihr das Buch mitbringt.']
BAD = [
    'Er weist den Mann.', 'Sie weist ein Buch.', 'Das Papier weist gegenwärtig einen.',
    'Er hat ein Bier gespendiert.', 'Er hat ihr ein Bier gespendiert.',
    'Er hat dem Buch mitgebracht.', 'Er hat ihr dem Buch mitgebracht.',
    'Er hat ihr den Buch mitgebracht.', 'Er hat das Buch mitgebringt.',
    'Er hat das Buch gemitbracht.', 'Er hat das Buch mit gebracht.',
    'Er diktiert dem Text.', 'Er spendiert dem Getränk.', 'Er überreicht dem Buch.',
    'Er hat dem Buch ausgeteilt.', 'Er hat dem Buch ausgeliehen.',
    'Er hat das Buch ihr ihm mitgebracht.', 'Er verschreibt ihr dem Medikament.',
]
# 'dem' can itself be the recipient before a bare mass noun.
DEICTIC = 'Er spendiert dem Bier.'
SENTENCES = [*EXPECTED, *GOOD, DEICTIC, *BAD]


def matches(row, name, dative):
    eps = list(predicates(row))
    verb = next((ep for ep in eps if ep['name'] == name), None)
    if not verb:
        return False
    args = {ep['ARG0']: ep['name'] for ep in eps if '_n_' in ep['name'] or '_n-' in ep['name'] or ep['name'] == 'named_rel'}
    return (args.get(verb['ARG1']) == 'named_rel'
            and verb['ARG2'] in args and verb['ARG2'] != verb['ARG1']
            and (args.get(verb['ARG3'], '').startswith('_pron_n_') if dative
                 else verb['ARG3'].startswith('i') and verb['ARG3'] not in args))


def run(parse, ace, image):
    rows = parse(ace, image, SENTENCES, roots=SENTENCE_ROOTS, trees=True)
    for text, readings in zip(SENTENCES, rows):
        if bool(readings) != (text not in BAD):
            yield f'{text} Unexpected acceptability.'
        elif text == DEICTIC:
            for row in readings:
                eps = {ep['name']: ep for ep in predicates(row)}
                frame = eps['_spendieren_v_n-a-d-haben_rel']
                if (frame['ARG2'] != eps['_bier_n_rel']['ARG0']
                        or frame['ARG3'] != eps['_pron_n_deictic_rel']['ARG0']):
                    yield f'{text} The dative must be the demonstrative.'
        elif text in EXPECTED and not any(matches(r, *EXPECTED[text]) for r in readings):
            yield f'{text} Missing recipient frame or wrong argument realization.'
