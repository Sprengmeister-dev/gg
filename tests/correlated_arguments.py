"""The pronominal part and the clausal part realize a single argument."""
from coord_root import SENTENCE_ROOTS
from coord_series import predicates

# Frame selection, independent of the contents of the lower clause.
FRAMES = {
    'Es geht darum': '_gehen_v_um-h-expl-sein_rel',
    'Es ging darum': '_gehen_v_um-h-expl-sein_rel',
    'Es ist darum gegangen': '_gehen_v_um-h-expl-sein_rel',
    'Es geht mir darum': '_gehen_v_d-um-h-expl-sein_rel',
    'Mir geht es darum': '_gehen_v_d-um-h-expl-sein_rel',
    'Es kommt darauf an': '_an+kommen_v_auf-h-expl-sein_rel',
    'Es kam darauf an': '_an+kommen_v_auf-h-expl-sein_rel',
    'Es ist darauf angekommen': '_an+kommen_v_auf-h-expl-sein_rel',
    'Es kommt mir darauf an': '_an+kommen_v_d-auf-h-expl-sein_rel',
    'Mir kommt es darauf an': '_an+kommen_v_d-auf-h-expl-sein_rel',
    'Er besteht darauf': '_bestehen_v_n-auf-h-haben_rel',
    'Sie denkt daran': '_denken_v_n-an-h-haben_rel',
    'Wir rechnen damit': '_rechnen_v_n-mit-h-haben_rel',
    'Ich warte darauf': '_warten_v_n-auf-h-haben_rel',
    'Sie träumen davon': '_träumen_v_n-von-h-haben_rel',
    'Er hat daran gedacht': '_denken_v_n-an-h-haben_rel',
    'Sie hat davon geträumt': '_träumen_v_n-von-h-haben_rel',
}
INF = 'das Buch zu lesen'
THAT = 'dass Paul kommt'
WHETHER = 'ob Paul kommt'
SELECTED = {
    f'{matrix}, {clause}.': (name, clause)
    for matrix, name in FRAMES.items()
    for clause in ([INF, THAT, WHETHER] if '-expl-' in name else [INF, THAT])
}
GOOD = [
    'Es geht darum.', 'Es geht um den Plan.', 'Darum geht es.',
    'Es kommt darauf an.', 'Es kommt auf den Plan an.',
    'Er denkt an den Plan.', 'Er wartet auf den Mann.',
    'Er besteht darauf.', 'Er träumt davon.', 'Er rechnet damit.',
    'Die Stadt hat entschieden, die Brücke zu bauen.',
    'Der Vorschlag, das Buch zu lesen, ist gut.',
    'Der Vorschlag ist gut.',
]
BAD = [
    f'{matrix}{rest}.'
    for matrix in ('Es geht darum', 'Es kommt darauf an', 'Er denkt daran', 'Er rechnet damit')
    for rest in (' das Buch zu lesen', ', das Buch lesen', ', dem Buch zu lesen',
                 ' dass Paul kommt', ', dass kommt Paul', ', dass Paul kommen')
] + [
    'Es geht mich darum, das Buch zu lesen.',
    'Es kommt mich darauf an, das Buch zu lesen.',
    'Es geht darauf, das Buch zu lesen.',
    'Es kommt darum an, das Buch zu lesen.',
    'Er denkt damit, das Buch zu lesen.',
    'Er besteht damit, das Buch zu lesen.',
    'Er rechnet darauf, das Buch zu lesen.',
    'Er besteht darauf, ob er kommt.',
    'Er rechnet damit, ob er kommt.',
    'Er träumt davon, ob er kommt.',
]
QUESTION = 'wann Paul kommt'
# Finite-only senses do not automatically acquire a control complement.
for stem, name in {
    'Die Frau achtet darauf': '_achten_v_n-auf-h-haben_rel',
    'Wir arbeiten daran': '_arbeiten_v_n-an-h-haben_rel',
    'Er hofft darauf': '_hoffen_v_n-auf-h-haben_rel',
    'Der Mann droht damit': '_drohen_v_n-mit-h-haben_rel',
    'Er plädiert dafür': '_plädieren_v_n-für-h-haben_rel',
    'Sie kümmert sich darum': '_kümmern_v_n-refl-um-h-haben_rel',
    'Er bemüht sich darum': '_bemühen_v_n-refl-um-h-haben_rel',
    'Ich freue mich darauf': '_freuen_v_n-refl-auf-h-haben_rel',
    'Wir freuen uns darüber': '_freuen_v_n-refl-über-h-haben_rel',
}.items():
    for clause in [INF, THAT]:
        SELECTED[f'{stem}, {clause}.'] = name, clause
for stem, name in {
    'Sie glaubt daran': '_glauben_v_n-an-h-haben_rel',
    'Das beruht darauf': '_beruhen_v_n-auf-h-haben_rel',
    'Er sorgt dafür': '_sorgen_v_n-für-h-haben_rel',
    'Das führt dazu': '_führen_v_n-zu-h-haben_rel',
    'Er setzt darauf': '_setzen_v_n-auf-h-haben_rel',
    'Er redet davon': '_reden_v_n-von-h-haben_rel',
    'Wir sprechen davon': '_sprechen_v_n-von-h-haben_rel',
    'Wir erzählen davon': '_erzählen_v_n-von-h-haben_rel',
    'Sie geht davon aus': '_aus+gehen_v_n-von-h-sein_rel',
    'Das trägt dazu bei': '_bei+tragen_v_n-zu-h-haben_rel',
    'Er weist darauf hin': '_hin+weisen_v_n-auf-h-haben_rel',
}.items():
    SELECTED[f'{stem}, {THAT}.'] = name, THAT
for stem, name in {
    'Er zweifelt daran': '_zweifeln_v_n-an-h-haben_rel',
    'Das hängt davon ab': '_ab+hängen_v_n-von-h-haben_rel',
    'Er redet darüber': '_reden_v_n-über-h-haben_rel',
    'Wir sprechen darüber': '_sprechen_v_n-über-h-haben_rel',
    'Sie entscheidet darüber': '_entscheiden_v_n-über-h-haben_rel',
    'Sie denkt darüber nach': '_nach+denken_v_n-über-h-haben_rel',
    **{key: FRAMES[key] for key in ('Es geht darum', 'Es kommt darauf an',
                                   'Es geht mir darum', 'Es kommt mir darauf an')},
}.items():
    for clause in [WHETHER, QUESTION]:
        SELECTED[f'{stem}, {clause}.'] = name, clause
SELECTED['Sie entscheidet sich dafür, das Buch zu lesen.'] = '_entscheiden_v_n-refl-für-h-haben_rel', INF
SELECTED['Er verzichtet darauf, das Buch zu lesen.'] = '_verzichten_v_n-auf-h-haben_rel', INF
GOOD += [
    'Darum geht es, das Buch zu lesen.', 'Darauf kommt es an, das Buch zu lesen.',
    'Er wartet darauf, abgeholt zu werden.', 'Es geht darum, gesehen zu werden.',
    'Er liest das Buch darüber.', 'Wir sprechen über den Plan.',
    'Es kommt mir darauf an.', 'Das hängt davon ab.',
    'Die Frau kümmert sich um den Mann.', 'Er freut sich auf den Besuch.',
    'Er läuft so schnell, dass er den Bus erreicht.',
    'Er wartet schon so lange darauf, dass er müde ist.',
]
BAD += [
    'Er schläft damit, dass Paul kommt.',
    'Er rechnet damit, wann Paul kommt.',
    'Er kümmert mich darum, das Buch zu lesen.',
    'Ich kümmere sich darum, das Buch zu lesen.',
    'Er sorgt damit, dass Paul kommt.',
    'Er denkt darüber nach, ob kommt Paul.',
    'Er hängt davon ab, ob Paul kommen.',
    'Das hängt davon ab ob Paul kommt.',
    'Wir rechnen damit, dass Paul kommen.',
    'Sie geht davon aus, ob Paul kommt.',
]
SELECTED.update({
    'Er denkt darüber nach, das Buch zu lesen.': ('_nach+denken_v_n-über-h-haben_rel', INF),
    'Das liegt daran, dass Paul kommt.': ('_liegen_v_n-an-h-haben_rel', THAT),
    'Er ist dabei, das Buch zu lesen.': ('_sein_v_n-progress-h-sein_rel', INF),
    'Ich war dabei, das Buch zu lesen.': ('_sein_v_n-progress-h-sein_rel', INF),
    'Er ist in der Lage, das Buch zu lesen.': ('_sein_v_n-ability-h-sein_rel', INF),
    'Wir sind in der Lage, das Buch zu lesen.': ('_sein_v_n-ability-h-sein_rel', INF),
})
GOOD += [
    'Er ist imstande, das Buch zu lesen.', 'Er war nicht in der Lage, ihr zu helfen.',
    'Das liegt am Wetter.', 'Er war dabei.', 'Er denkt an das Buch.',
    'Er weiß, dass sie dabei ist, das Buch zu lesen.',
    'Er weiß, dass es mir darum geht, das Buch zu lesen.',
    'Er ist in der Lage, das Buch zu lesen, und er ist müde.',
]
BAD += [
    'Er ist dabei das Buch zu lesen.', 'Er ist dabei, das Buch lesen.',
    'Er ist dabei, dem Buch zu lesen.', 'Er ist dazu, das Buch zu lesen.',
    'Er sind dabei, das Buch zu lesen.', 'Er ist in der Lage das Buch zu lesen.',
    'Er ist in der Lage, das Buch lesen.', 'Er ist in der lage, das Buch zu lesen.',
    'Er ist imstande das Buch zu lesen.', 'Es geht darauf, dass Paul kommt.',
    'Es geht daran, dass Paul kommt.', 'Es kommt darum an, dass Paul kommt.',
    'Er kommt darauf an, wer das Buch liest.',
]
# These strings also have independent modal or adjunct derivations.
# None may use the newly introduced predicative constructions.
OTHER = ['Er ist in die Lage, das Buch zu lesen.', 'Er ist in der Lage, dem Buch zu lesen.',
         'Er ist dabei, dass er kommt.', 'Er ist in der Lage, dass er kommt.']
SENTENCES = [*SELECTED, *GOOD, *BAD, *OTHER]


def valid(row, name, clause):
    eps = {ep['name']: ep for ep in predicates(row)}
    matrix = eps.get(name, {})
    lower = eps.get('_lesen_v_n-a-haben_rel' if clause == INF else '_kommen_v_n-sein_rel', {})
    controlled = '_v_d-' in name or '_v_n-' in name
    role = 'ARG2' if controlled else 'ARG1'
    if not lower or matrix.get(role) != lower['LBL']:
        return False
    if clause != INF:
        if lower.get('ARG1') != eps.get('named_rel', {}).get('ARG0'):
            return False
        if 'SF: prop ]' not in row.partition(' RELS:')[0]:
            return False
        if ('SF: ques ]' in row) != (clause in (WHETHER, QUESTION)):
            return False
    if '_v_d-' in name and matrix.get('ARG1') != eps.get('_pron_n_rel', {}).get('ARG0'):
        return False
    if clause == INF:
        if not lower.get('ARG1') or lower.get('ARG2') != eps.get('_buch_n_rel', {}).get('ARG0'):
            return False
        if controlled and lower['ARG1'] != matrix.get('ARG1'):
            return False
    return 'abstr_nom_rel' not in eps and 'dass_final' not in eps


def run(parse, ace, image):
    rows = parse(ace, image, SENTENCES, roots=SENTENCE_ROOTS, trees=True)
    for text, readings in zip(SENTENCES, rows):
        if text in OTHER:
            if any(' sein-progress ' in r or ' sein-ability ' in r for r in readings):
                yield f'{text} Spurious predicative construction.'
        elif bool(readings) != (text not in BAD):
            yield f'{text} Unexpected acceptability.'
        elif text in SELECTED:
            if not any(valid(r, *SELECTED[text]) for r in readings):
                yield f'{text} Missing scoped argument or wrong controller.'
            if any('nominal_content_rel' in r for r in readings):
                yield f'{text} Unlicensed nominal content.'
