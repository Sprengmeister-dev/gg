"""Word-internal gender marks on a closed inventory of human plurals."""
from coord_root import SENTENCE_ROOTS
from coord_series import predicates
from questions import linked

PAIRS = {
    'Helfer': 'Helfer', 'Lehrer': 'Lehrer', 'Teilnehmer': 'Teilnehmer',
    'Vertreter': 'Vertreter', 'Täter': 'Täter', 'Besetzer': 'Besetzer',
    'Migrant': 'Migrant', 'Wirt': 'Wirt', 'Schüler': 'Schüler',
    'Ärzt': 'Arzt', 'Kolleg': 'Kollege', 'Anwält': 'Anwalt',
    'Bürgermeister': 'Bürgermeister', 'Psycholog': 'Psychologe',
}
POSITIVE = {
    template.format(stem + mark + 'innen'): ('_' + lemma.lower() + '_inclusive_n_rel', role)
    for stem, lemma in PAIRS.items() for mark in (':', '*')
    for template, role in (
        ('Die {} schlafen.', ('_schlafen_v_n-haben_rel', 'ARG1')),
        ('Er sieht die {}.', ('_sehen_v_n-a-haben_rel', 'ARG2')),
        ('Er hilft den {}.', None),
        ('Das Haus der {} ist schön.', None),
    )
}
POSITIVE.update({
    'Helfer:innen schlafen.': ('_helfer_inclusive_n_rel', None),
    'Die neuen Helfer*innen arbeiten.': ('_helfer_inclusive_n_rel', None),
    'Er weiß, dass die Helfer:innen kommen.': ('_helfer_inclusive_n_rel', None),
    'Die Helfer:innen, die ich kenne, kommen.': ('_helfer_inclusive_n_rel', None),
})
UNLICENSED = ['Die ' + form + ' schlafen.' for form in (
    'Arzt:innen', 'Anwalt*innen', 'Tische:innen', 'Haus:innen', 'Tisch*innen', 'Forschungswörster:innen', 'Flumpfer*innen',
    'Erxpert:innen', 'Erxperten:innen', 'Helfer:inne', 'Helfer::innen', 'Helfer:*innen',
    'Helferinn:en', 'Helfer:innenen', 'Lehrer:Innen', 'helfer*innen',
    'Helfer: innen', 'Lehrerin:innen', 'Männer:innen', 'Helfer*innenen')]
BAD = [
    'Die Helfer:innen schläft.', 'Die Ärzt*innen schläft.', 'Der Schüler:innen schläft.',
    'Er hilft die Lehrer:innen.', 'Er sieht dem Lehrer*innen.',
    'Die Helfer:innen schlafen', 'Er weiß dass die Lehrer*innen kommen.',
    'Die Helfer:innen: schlafen.', 'Die Lehrer*innen; schlafen.',
]
KEEP = [
    'Die Helfer schlafen.', 'Der Helfer schläft.', 'Er hilft den Helfern.',
    'Die Lehrerinnen schlafen.', 'Der Arzt schläft.', 'Die Ärzte schlafen.',
    'Er sagt: „Die Helfer kommen.“', 'Die Lehrer schlafen.',
    'Er weiß, dass die Lehrer kommen.', 'Die Teilnehmer kommen.',
]
SENTENCES = [*POSITIVE, *UNLICENSED, *BAD, *KEEP]


def run(parse, ace, image):
    rows = parse(ace, image, SENTENCES, roots=SENTENCE_ROOTS, trees=True)
    for text, readings in zip(SENTENCES, rows):
        marked = [r for r in readings if ' nx-person-inclusive_infl_rule ' in r]
        if text in POSITIVE:
            name, role = POSITIVE[text]
            if not any(any(p['name'] == name for p in predicates(r))
                       and (not role or linked(r, *role, name)) for r in marked):
                yield f'Check plural and human role: {text}'
        elif marked or any('_inclusive_n_rel' in r for r in readings):
            yield f'Unlicensed role or suffix: {text}'
        elif text in KEEP and not readings:
            yield f'Lost existing reading: {text}'
        elif (text in BAD or text in UNLICENSED) and readings:
            yield f'Check case, number or punctuation: {text}'
