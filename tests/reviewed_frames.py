"""Check selection, degree morphology, and semantic links in a single reading."""
from coord_root import SENTENCE_ROOTS
from coord_series import predicates

GOOD = {
    'Der Mann ist verunglückt.': '_verunglücken_v_n-sein_rel',
    'Die Stimmung kippt.': '_kippen_v_n-sein_rel',
    'Die Stimmung ist gekippt.': '_kippen_v_n-sein_rel',
    'Das Fenster wird gekippt.': '_kippen_v_n-a-haben_rel',
    'Das gekippte Fenster ist offen.': '_kippen_v_',
    'Das Fenster ist gekippt.': '_kippen_v_',
    'Der verunglückte Mann schläft.': '_verunglücken_v_n-sein_rel',
    'Er kippt das Wasser.': '_kippen_v_n-a-haben_rel',
    'Sie hat das Wasser gekippt.': '_kippen_v_n-a-haben_rel',
    'Er verbaut das Gerät.': '_verbauen_v_n-a-haben_rel',
    'Das Gerät ist verbaut.': '_verbauen_v_n-a-haben_rel',
    'Er vergeht sich an dem Kind.': '_vergehen_v_n-an-refl-haben_rel',
    'Er hat sich an dem Kind vergangen.': '_vergehen_v_n-an-refl-haben_rel',
    'Die Zeit ist vergangen.': '_vergehen_v_n-sein_rel',
    'Wir kommunizieren.': '_kommunizieren_v_n-haben_rel',
    'Es sieht nach Regen aus.': '_aus+sehen_v_nach-expl-haben_rel',
    'Es hat nach Regen ausgesehen.': '_aus+sehen_v_nach-expl-haben_rel',
    'Das sieht nach Arbeit aus.': '_aus+sehen_v_n-nach-haben_rel',
    'Sie unterstützt bei der Suche.': '_unterstützen_v_n-bei-haben_rel',
    'Er regt zum Nachdenken an.': '_an+regen_v_n-zu-haben_rel',
    'Das Haus ist resilient.': '_resilient_a_rel',
    'Der Mann ist resilienter.': '_resilient_a_rel',
    'Der resilientere Mann schläft.': '_resilient_a_rel',
    'Der resilienteste Mann schläft.': ' ax-super-est_infl_rule ',
    'Der Mann ist am resilientesten.': ' ax-super-est_infl_rule ',
    'Der schnellste Mann schläft.': ' ax-super_infl_rule ',
    'Der Mann ist vorentscheidend.': '_vorentscheidend_a_rel',
    'Das GPT-basierte System funktioniert.': '_GPT-basiert_a_rel',
    'Das System ist KI-basiert.': '_KI-basiert_a_rel',
    'Die SPD-geführte Regierung schläft.': '_SPD-geführt_a_rel',
    'Sie sieht die mRNA-basierten Impfstoffe.': '_mRNA-basiert_a_rel',
    'Die Spülmaschinen-geeignete Schüssel ist teuer.': '_Spülmaschinen-geeignet_a_rel',
    'Der Bayern-kritische Mann schläft.': '_Bayern-kritisch_a_rel',
    'Die EU-kritischen Männer schlafen.': '_EU-kritisch_a_rel',
    'Ein KI-basiertes System funktioniert.': '_KI-basiert_a_rel',
    'Er arbeitet mit einem KI-basierten System.': '_KI-basiert_a_rel',
}
for ending in ('in den Garten', 'in dem Garten'):
    GOOD[f'Der Weg mündet {ending}.'] = '_münden_v_n-in_rel'
    for aux in ('ist', 'hat'):
        GOOD[f'Der Weg {aux} {ending} gemündet.'] = '_münden_v_n-in_rel'

ROLES = {}
for verb, direct, indirect, sentences in [
    ('entziehen', 'geld', 'mann', ['Er entzieht dem Mann das Geld.',
                                  'Er entzog dem Mann das Geld.',
                                  'Er hat dem Mann das Geld entzogen.']),
    ('auf+halten', 'tür', 'frau', ['Er hält der Frau die Tür auf.',
                                  'Er hat der Frau die Tür aufgehalten.']),
    ('auf+bauen', 'haus', 'pron_n_refl', ['Er baut sich ein Haus auf.',
                                         'Sie hat sich ein Haus aufgebaut.']),
]:
    for text in sentences:
        GOOD[text] = f'_{verb}_v_n-a-d-haben_rel'
        ROLES[text] = (f'_{direct}_n_rel', '_pron_n_refl_rel' if indirect == 'pron_n_refl'
                       else f'_{indirect}_n_rel')

BAD = [
    'Der Mann hat verunglückt.', 'Er ist verunglücken.', 'Er ist geverunglückt.',
    'Die Stimmung hat gekippt.', 'Sie ist das Wasser gekippt.',
    'Er entzieht den Mann das Geld.', 'Er hat dem Mann das Geld geentzieht.',
    'Er hält den Frau die Tür auf.', 'Er verging sich an den Mann.',
    'Er ist sich an dem Mann vergangen.', 'Die Zeit hat vergangen.',
    'Wir haben gekommuniziert.', 'Sie sieht nach den Regen aus.',
    'Sie unterstützt bei die Suche.', 'Er regt zu den Versuch an.',
    'Der resilientste Mann schläft.', 'Der Mann ist am resilientsten.',
    'Der schnelleste Mann schläft.', 'Das KI-basierten System funktioniert.',
    'Das KI-Basierte System funktioniert.', 'Das ki-basierte System funktioniert.',
    'Das ABCXYZ-basierte System funktioniert.', 'Das KI-geführte System funktioniert.',
    'Der SPD-geführten Mann schläft.', 'Das GPT-basierte System funktionieren.',
    'Die Regierung ist SPD-geführte.',
]
SENTENCES = [*GOOD, *BAD]


def matches(text, reading):
    if GOOD[text] not in reading:
        return False
    if text not in ROLES:
        return True
    eps = {p['name']: p for p in predicates(reading)}
    verb = eps.get(GOOD[text], {})
    a, b = ROLES[text]
    return (a in eps and b in eps and verb.get('ARG2') == eps[a]['ARG0']
            and verb.get('ARG3') == eps[b]['ARG0'] and verb['ARG2'] != verb['ARG3'])


def run(parse, ace, image):
    rows = parse(ace, image, SENTENCES, roots=SENTENCE_ROOTS, trees=True)
    for text, readings in zip(SENTENCES, rows):
        if text in BAD:
            if readings:
                yield f'Unexpected analysis in {text}'
        elif not any(matches(text, reading) for reading in readings):
            yield f'Expected reading missing in {text}'
