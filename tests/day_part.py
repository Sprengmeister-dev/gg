"""Relative days and degree modifiers on mass determiners."""
from coord_series import predicates

TARGET = 'Ich esse heute Abend sehr viel Rotkraut.'
DAYS = ['vorgestern', 'gestern', 'heute', 'morgen', 'übermorgen']
PARTS = ['Morgen', 'Vormittag', 'Mittag', 'Nachmittag', 'Abend', 'Nacht']
GRID = {f'{day.capitalize()} {part} esse ich sehr viel Rotkraut.': (day, part)
        for day in DAYS for part in PARTS}
GRID[TARGET] = ('heute', 'Abend')
GRID['Sehr viel Rotkraut esse ich heute Abend.'] = ('heute', 'Abend')
NEGATIVE = ['Ich esse heute abend Rotkraut.', 'Ich esse heute Abend sehr das Rotkraut.',
            'Ich esse heute Abend sehr viel rotkraut.', 'Ich esse heute Abend Hund.',
            'Ich esse heute Abende Rotkraut.', 'Er schläft oft Abend.',
            'Heute Woche esse ich Rotkraut.', 'Ich esse sehr das Rotkraut.']
NEGATIVE += [
    'Ich esse heute Abend sehr, viel Rotkraut.',
    'Ich esse heute Abend sehr, wenig Rotkraut.',
    'Ich esse heute Abend sehr viel, Rotkraut.',
    'Ich esse heute, Abend sehr viel Rotkraut.',
    'Er kommt Anfang, nächster Woche.',
]
NEGATIVE += [f'{day.capitalize()}, {part} esse ich sehr viel Rotkraut.'
             for day in DAYS for part in PARTS]
# Loose apposition can still yield independent readings for a number and a noun.
BAD_UNIT = 'Er hat zehn, Euro.'
POSITIVE = {
    'Er hat zehn Euro.': 'cardinal-noun',
    'Er kommt Anfang nächster Woche.': 'no-spr-relational-time-noun-mod',
    'Er kommt heute Abend, obwohl es regnet.': 'heute-day-part',
    'Ich esse heute Abend sehr viel Rotkraut, aber er isst wenig.': 'degree-viel-det',
    'Heute Abend ist er sehr müde.': 'heute-day-part',
    'Gestern Abend war ich im Kino.': 'gestern-day-part',
    'Ich esse Rotkraut.': '_rotkraut_n_rel',
    'Ich esse das Rotkraut.': '_rotkraut_n_rel',
    'Ich esse Blaukraut.': '_blaukraut-wc881f18c90_n_rel',
    'Ich esse heute Abend Rotkraut.': 'heute-day-part',
    'Ich esse heute Abend sehr wenig Rotkraut.': 'degree-wenig-det',
    'Sehr viel Rotkraut esse ich.': 'degree-viel-det',
    'Ich esse heute Abend sehr viel Sauerkraut.': 'degree-viel-det',
    'Ich weiß, dass er heute Abend sehr viel Rotkraut isst.': 'degree-viel-det',
    'Er trinkt sehr viel Wasser.': 'degree-viel-det',
    'Er liebt sie sehr.': '_sehr_a_rel',
    'Er ist sehr müde.': '_sehr_a_rel',
    'Er isst sehr gern Rotkraut.': '_gern_a_rel',
    'Er schläft viel.': 'viel_sadx-d',
    'Das ist wenig.': 'wenig-d-prd',
    'Ich esse am Abend.': '_Abend_n_rel',
    'Heute esse ich.': '_heute_a_rel',
    'Der Abend ist schön.': '_Abend_n_rel',
}
SENTENCES = list(GRID) + NEGATIVE + list(POSITIVE) + [BAD_UNIT]


def check(rows):
    errors = []
    for s, readings in zip(SENTENCES, rows):
        if s == BAD_UNIT and any(' cardinal-noun ' in r for r in readings):
            errors.append(f'{s} Unit rule crossed a comma.')
        if s in NEGATIVE and readings:
            errors.append(f'{s} Unexpected reading.')
        if s in POSITIVE and not any(POSITIVE[s] in r for r in readings):
            errors.append(f'{s} Missing {POSITIVE[s]}.')
        if s not in GRID:
            continue
        if len(readings) != 1:
            errors.append(f'{s} Expected one reading, got {len(readings)}.')
            continue
        day, part = GRID[s]
        relations = list(predicates(readings[0]))
        eps = {p['name']: p for p in relations}
        hcons = readings[0].partition('HCONS:')[2].partition('>')[0]
        try:
            verb, food = eps['_essen_v_n-a-haben_rel'], eps['_rotkraut_n_rel']
            time, when = eps[f'_{part}_n_rel'], eps['unspec_mod_rel']
            amount = eps['_viel_a_rel']
            for noun in (food, time):
                quantifiers = [q for q in relations if q['name'] == 'udef_q_rel'
                               and q['ARG0'] == noun['ARG0']]
                if len(quantifiers) != 1 or f" {quantifiers[0]['RSTR']} qeq {noun['LBL']} " not in hcons:
                    errors.append(f'{s} Wrong quantifier scope for {noun["name"]}.')
            if not (verb['ARG1'] == eps['_pron_n_ppro_rel']['ARG0']
                    and verb['ARG2'] == food['ARG0'] == amount['ARG1']
                    and eps['_sehr_a_rel']['ARG1'] == amount['ARG0']
                    and eps['_sehr_a_rel']['LBL'] == amount['LBL'] == food['LBL']
                    and when['ARG1'] == verb['ARG0']
                    and when['ARG2'] == time['ARG0'] == eps[f'_{day}_a_rel']['ARG1']):
                errors.append(f'{s} Wrong event, amount or interval.')
        except KeyError as e:
            errors.append(f'{s} Missing {e}.')
    return errors
