"""Selected correlates with a dative, a reflexive, or a referential subject."""
from coord_root import SENTENCE_ROOTS
from correlated_arguments import INF, THAT, valid

FRAMES = {
    'Mir liegt daran': '_liegen_v_d-an-h-expl-haben_rel',
    'Mir liegt es daran': '_liegen_v_d-an-h-expl-haben_rel',
    'Es liegt mir daran': '_liegen_v_d-an-h-expl-haben_rel',
    'Mir liegt viel daran': '_liegen_v_d-an-h-expl-haben_rel',
    'Er pocht darauf': '_pochen_v_n-auf-h-haben_rel',
    'Sie beharrt darauf': '_beharren_v_n-auf-h-haben_rel',
    'Sie vertraut darauf': '_vertrauen_v_n-auf-h-haben_rel',
    'Er kämpft dafür': '_kämpfen_v_n-für-h-haben_rel',
    'Er erinnert sich daran': '_erinnern_v_n-refl-an-h-haben_rel',
}
EXPECTED = {f'{stem}, {clause}.': (name, clause)
            for stem, name in FRAMES.items() for clause in [THAT, INF]}
EXPECTED.update({
    f'Er erinnert daran, {THAT}.': ('_erinnern_v_n-an-h-haben_rel', THAT),
    f'Sie verlässt sich darauf, {THAT}.': ('_verlassen_v_n-refl-auf-h-haben_rel', THAT),
})
GOOD = ['Ihr liegt viel an dem Plan.', 'Der Schlüssel liegt auf dem Tisch.',
        'Er erinnert ihn an das Buch.', 'Sie verlässt das Haus.']
BAD = [
    'Mich liegt daran, dass Paul kommt.', 'Es liegt mich daran, das Buch zu lesen.',
    'Mir liegen daran, dass Paul kommt.', 'Mir liegt darauf, dass Paul kommt.',
    'Es liegt mir daran, dem Buch zu lesen.', 'Mir liegt daran das Buch zu lesen.',
    'Er pocht damit, dass Paul kommt.', 'Er beharrt dafür, dass Paul kommt.',
    'Sie vertraut darauf, dass Paul kommen.', 'Er erinnert sich daran, dass kommt Paul.',
    'Er kämpft dafür, dem Buch zu lesen.', 'Mir liegt daran, das Buch lesen.',
]
SENTENCES = [*EXPECTED, *GOOD, *BAD]


def run(parse, ace, image):
    rows = parse(ace, image, SENTENCES, roots=SENTENCE_ROOTS, trees=True)
    for text, readings in zip(SENTENCES, rows):
        if bool(readings) != (text not in BAD):
            yield f'{text} Unexpected acceptability.'
        elif text in EXPECTED and not any(valid(r, *EXPECTED[text]) for r in readings):
            yield f'{text} Missing argument or incorrect controller.'
