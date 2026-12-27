"""Infinitival subjects, predicative labels, dative and subject control.

Check attachment and the identity of the understood subject in individual
readings. Only a controlled construction should identify the two indices.
"""
from coord_root import SENTENCE_ROOTS
from coord_series import predicates

PERSONAL = {
    'Er ist bereit, das Buch zu lesen.': '_bereit_a_rel',
    'Er hat es geschafft, das Buch zu lesen.': '_schaffen_v_n-h-expl-haben_rel',
    'Er hat sich entschieden, das Buch zu lesen.': '_entscheiden_v_n-h-refl-haben_rel',
    'Er ist entschlossen, das Buch zu lesen.': '_entschlossen_a_rel',
    'Er wagt es nicht, das Buch zu lesen.': '_wagen-v_v_n-h-expl-haben_rel',
    'Sie liebt es, das Buch zu lesen.': '_lieben_v_n-h-expl-haben_rel',
    'Er vermeidet es, das Buch zu lesen.': '_vermeiden_v_n-h-expl-haben_rel',
    'Er vermeidet, das Buch zu lesen.': '_vermeiden_v_n-h-haben_rel',
}
DATIVE = {
    'Es gelingt ihm, das Buch zu lesen.': 'gelingen',
    'Ihm gelingt es, das Buch zu lesen.': 'gelingen',
    'Dem Mann gelingt es, das Buch zu lesen.': 'gelingen',
    'Dem Mann gelingt, das Buch zu lesen.': 'gelingen',
    'Das Buch zu lesen, gelingt dem Mann.': 'gelingen',
    'Es ist ihm gelungen, das Buch zu lesen.': 'gelingen',
    'Ihm ist es gelungen, das Buch zu lesen.': 'gelingen',
    'Es gelingt ihm nicht, das Buch zu lesen.': 'gelingen',
    'Ihm gelingt es nicht, das Buch zu lesen.': 'gelingen',
    'Es gelingt ihr heute, das Buch zu lesen.': 'gelingen',
    'Ich glaube, dass es ihm gelingt, das Buch zu lesen.': 'gelingen',
    'Es glückte ihr, das Buch zu lesen.': 'glücken',
    'Es misslang ihm, das Buch zu lesen.': 'misslingen',
    'Es missglückte ihm, das Buch zu lesen.': 'missglücken',
    'Ihr fällt es schwer, das Buch zu lesen.': 'schwer+fallen',
    'Es fällt ihr heute schwer, das Buch zu lesen.': 'schwer+fallen',
    'Es fällt ihr nicht schwer, das Buch zu lesen.': 'schwer+fallen',
    'Das Buch zu lesen, fällt ihr schwer.': 'schwer+fallen',
    'Es fällt ihr schwer, das Buch zu lesen.': 'schwer+fallen',
    'Es fällt ihm leicht, das Buch zu lesen.': 'leicht+fallen',
    'Es ist ihm schwergefallen, das Buch zu lesen.': 'schwer+fallen',
}
EVALUATION = ['Es ist wichtig, das Buch zu lesen.', 'Wichtig ist, das Buch zu lesen.',
              'Das Buch zu lesen, ist wichtig.', 'Es ist möglich, das Buch zu lesen.',
              'Es ist schwierig, das Buch zu lesen.', 'Es ist nicht möglich, das Buch zu lesen.']
LABELS = ['Das Ziel ist es, das Problem zu lösen.', 'Sein Ziel ist, das Problem zu lösen.',
          'Ziel ist es, das Problem zu lösen.', 'Das Problem zu lösen, ist sein Ziel.',
          'Die Lösung ist, das Problem zu lösen.', 'Es ist sein Ziel, das Problem zu lösen.',
          'Seine Aufgabe ist es, das Problem zu lösen.']
NOMINAL = {
    'Der Plan, das Buch zu lesen, ist gut.': 'plan',
    'Der Versuch, das Buch zu lesen, scheitert.': 'versuch',
    'Er hat den Wunsch, das Buch zu lesen.': 'wunsch',
    'Er hat die Möglichkeit, das Buch zu lesen.': 'möglichkeit',
    'Er hat das Recht, das Buch zu lesen.': 'recht',
    'Er hat die Aufgabe, das Buch zu lesen.': 'aufgabe',
}
CLOSED = ['Es gelingt ihm, dem Mann zu helfen.', 'Es gelingt dem Mann, der Frau zu helfen.',
          'Es gelingt Peter, Maria zu sehen.', 'Es gelingt Peter und Maria, dem Mann zu helfen.']
CONTROLS = [*CLOSED, 'Es gelingt nicht, das Buch zu lesen.', 'Es gelingt, dem Mann zu helfen.',
            'Es ist nicht gelungen, das Buch zu lesen.', 'Es gelingt ihm zu lesen.',
            'Es gelingt ihm, zu lesen.', 'Es gelingt ihm und dem Mann zu lesen.',
            'Es ist ihr nicht schwergefallen, das Buch zu lesen.',
            'Er ist bereit.', 'Es ist möglich zu kommen.', 'Er ist bereit, zu kommen.',
            'Der Plan zu kommen ist gut.', 'Der Plan, zu kommen, ist gut.',
            'Der Versuch ist gescheitert.', 'Der Versuch gelingt ihm.', 'Das ist ihm gelungen.',
            'Der Plan ist geglückt.', 'Der Versuch ist misslungen.', 'Der Plan ist missglückt.',
            'Die Aufgabe ist schwierig.', 'Er hat ein Ziel.', 'Die Ziele sind wichtig.',
            'Er ist verletzt Weltmeister geworden.', 'Der Mann ist wichtig.',
            'Es gelingt den Kindern, das Problem zu lösen.', 'Sie ist bereit, ihm zu helfen.',
            'Ich bin bereit, dir zu helfen.', 'Es gilt, den Mann zu sehen.', 'Es gilt das Buch zu lesen.',
            'Ziel der Regierung ist es, die Kosten zu senken.', 'Der Plan ist, das Haus zu verkaufen.',
            'Die Entscheidung, das Haus zu verkaufen, ist richtig.']
BAD = [
    'Es gelingt ihm, dem Mann zu sehen.', 'Es gelingt, den Mann zu helfen.', 'Es hat nicht gelungen, das Buch zu lesen.',
    'Es ist gelungen, den Mann zu helfen.', 'Es gelingt nicht das Buch zu lesen.',
    'Es gelingt ihm das Buch zu lesen.', 'Er liebt es das Buch zu lesen.',
    'Er hat es geschafft das Buch zu lesen.', 'Es fällt ihm schwer das Buch zu lesen.',

    'Der Plan morgen zu kommen ist gut.', 'Der Plan, morgen zu kommen ist gut.',
    'Der Plan morgen zu kommen, ist gut.', 'Der Plan, morgen kommen, ist gut.',
    'Der Plan, den Mann zu helfen, ist gut.', 'Der Versuch, dem Mann zu sehen, scheitert.',
    'Der Tisch, morgen zu kommen, ist gut.', 'Der Hund, das Buch zu lesen, schläft.',
    'Er ist müde, das Buch zu lesen.', 'Er ist wichtig, das Buch zu lesen.',
    'Er ist bereit, dem Mann zu sehen.', 'Er ist bereit, den Mann zu helfen.',
    'Er ist bereit, das Buch lesen.', 'Er ist bereit das Buch zu lesen.',
    'Es ist wichtig das Buch zu lesen.', 'Es ist möglich das Buch zu lesen.',
    'Es fällt ihn schwer, das Buch zu lesen.', 'Es gelingt ihn, das Buch zu lesen.',
    'Der Mann gelingt es, das Buch zu lesen.', 'Es gelingen ihm, das Buch zu lesen.',
    'Es hat ihm gelungen, das Buch zu lesen.', 'Es gelingt ihm, den Mann zu helfen.',
    'Der Versuch hat ihm gelungen.', 'Der Versuch hat misslungen.', 'Der Versuch hat geglückt.',
    'Das Buch ist es, den Mann zu finden.', 'Der Mann ist es, das Problem zu lösen.',
    'Sein Ziel ist es, dem Mann zu sehen.', 'Sein Ziel ist es, den Mann zu helfen.',
    'Dem Ziel ist es, den Mann zu finden.', 'Die Aufgabe ist es, das Buch lesen.',
    'Der Mann sieht Ziel.', 'Er löst Aufgabe.', 'Ziel kommt.', 'Ziel ist wichtig.',
]
SENTENCES = [*PERSONAL, *DATIVE, *EVALUATION, *LABELS, *NOMINAL, *CONTROLS, *BAD]


def attached(text, reading):
    eps = {ep['name']: ep for ep in predicates(reading)}
    read = eps.get('_lesen_v_n-a-haben_rel', {})
    if text in LABELS:
        solve = eps.get('_lösen_v_n-a-haben_rel', {})
        desc = eps.get('_sein_v_content-sein_rel', {})
        return bool(solve and desc and desc.get('ARG2') == solve['LBL']
                    and desc.get('ARG1') != solve.get('ARG1'))
    if not read:
        return False
    if text in NOMINAL:
        return eps.get(f'_{NOMINAL[text]}_n_rel', {}).get('ARG1') == read['LBL']
    if text in EVALUATION:
        return any(ep.get('ARG1') == read['LBL'] for k, ep in eps.items() if k.endswith('_a_rel'))
    if text in DATIVE:
        name = f'_{DATIVE[text]}_v_d-h-sein_rel'
    else:
        name = PERSONAL[text]
    return bool(read.get('ARG1') and eps.get(name, {}).get('ARG1') == read['ARG1']
                and read.get('ARG2') == eps.get('_buch_n_rel', {}).get('ARG0'))


def run(parse, ace, image):
    rows = parse(ace, image, SENTENCES, roots=SENTENCE_ROOTS, trees=True)
    for text, readings in zip(SENTENCES, rows):
        if text in BAD:
            if readings:
                yield f'Unlicensed infinitival frame in {text}'
        elif not readings:
            yield f'Missing analysis in {text}'
        elif text not in CONTROLS and not any(attached(text, r) for r in readings):
            yield f'Incorrect controller or content in {text}'
        elif text in CLOSED and len(readings) != 1:
            yield f'Unclosed list or apposition at the infinitive boundary in {text}'
        elif text in DATIVE and any(' recursive-nom-coord ' in r for r in readings):
            yield f'Correlate treated as an enumerated object in {text}'
