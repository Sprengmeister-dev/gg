"""Strong inflection, case government and semantic selection of bare loads."""
from pnc import quantified
from questions import linked

SENSES = {
    'Druck': '_druck_n_pressure_rel', 'Zeitdruck': '_zeitdruck_n_rel',
    'Kostendruck': '_kostendruck_n_pressure_rel', 'Leistungsdruck': '_leistungsdruck_n_rel',
    'Konkurrenzdruck': '_konkurrenzdruck_n_rel', 'Leidensdruck': '_leidensdruck_n_pressure_rel',
    'Wettbewerbsdruck': '_wettbewerbsdruck_n_pressure_rel',
    'Nachfragedruck': '_nachfragedruck_n_rel',
}
FRAMES = {
    'Erheblicher {} überrascht mich.': ('_überraschen_v_n-a-haben_rel', 'ARG1'),
    'Erheblichen {} spürte er.': ('_spüren_v_n-a-haben_rel', 'ARG2'),
    'Er spürte erheblichen {}.': ('_spüren_v_n-a-haben_rel', 'ARG2'),
    'Er verspürt erheblichen {}.': ('_verspüren_v_n-a-haben_rel', 'ARG2'),
    'Er hat erheblichen {} gespürt.': ('_spüren_v_n-a-haben_rel', 'ARG2'),
    'Er hat erheblichen {} verspürt.': ('_verspüren_v_n-a-haben_rel', 'ARG2'),
    'Er trotzt erheblichem {}.': ('_trotzen_v_n-d-haben_rel', 'ARG2'),
    'Er widersteht erheblichem {}.': ('_widerstehen_v_n-d-haben_rel', 'ARG2'),
    'Erheblichem {} widersteht er.': ('_widerstehen_v_n-d-haben_rel', 'ARG2'),
    'Wegen erheblichen {}s arbeitet er.': ('_wegen_p_rel', 'ARG2'),
    'Trotz erheblichen {}s arbeitet er.': ('_trotz_p_rel', 'ARG2'),
    'Er steht unter erheblichem {}.': ('_unter_p_state_rel', 'ARG2'),
    'Er ist unter {}.': ('_unter_p_state_rel', 'ARG2'),
    'Er gerät unter erheblichen {}.': ('_geraten_v_n-pressure-unter-sein_rel', 'ARG2'),
    'Er arbeitet ohne {}.': ('_ohne_p_rel', 'ARG2'),
    'Er arbeitet mit erheblichem {}.': ('_mit_p_rel', 'ARG2'),
}
POSITIVE = {template.format(noun): (pred, role, sense)
            for noun, sense in SENSES.items() for template, (pred, role) in FRAMES.items()}
NEGATIVE = [template.format(noun) for noun in SENSES for template in (
    'Er spürt erheblichem {}.', 'Er widersteht erheblichen {}.',
    'Er spürt erheblichen {}s.', 'Wegen erheblichen {} arbeitet er.',
    'Er steht unter erheblichen {}.', 'Er gerät unter erheblichem {}.',
    'Er trotzt erheblichen {}s.', 'Wegen {}s arbeitet er.', 'Er kauft {}.', 'Er verkauft {}.', 'Er hilft {}.', 'Er steht vor {}.',
)] + ['Er kauft alten Kupferstich.', 'Er spürt großen Tisch.', 'Er kauft mir Druck.',
      'Er kauft druck.', 'Er spürt erheblichen druck.', 'Er spürt erheblichen Drücken.']
CONTROLS = {
    'Er kauft einen Druck.': '_druck_n_print_rel',
    'Er steht vor dem Druck.': '_druck_n_print_rel',
    'Er spürt den Druck.': '_druck_n_pressure_rel',
    'Er spürt Druck.': '_druck_n_pressure_rel',
    'Er widersteht Druck.': '_druck_n_pressure_rel',
    'Erheblicher Druck wird gespürt.': '_spüren_v_n-a-haben_rel',
    'Er ist unter zehn.': '_unter_a_rel',
    'Er spürt wirtschaftlichen Druck.': '_druck_n_pressure_rel',
    'Er widersteht politischem Druck.': '_druck_n_pressure_rel',
    'Er arbeitet trotz des Drucks.': '_druck_n_pressure_rel',
    'Er arbeitet trotz starkem Druck.': '_druck_n_pressure_rel',
    'Er weiß, dass er erheblichen Druck spürt.': '_spüren_v_n-a-haben_rel',
    'Er hat den Mann gespürt.': '_spüren_v_n-a-haben_rel',
    'Er wird unter Druck gesetzt.': '_setzen_v_n-a-pressure-unter-haben_rel',
    'Er leidet unter Druck.': '_leiden_v_n-unter-haben_rel',
    'Er arbeitet ohne Geld.': '_geld_n_rel',
    'Er hilft dem Mann.': '_helfen_v_n-d-haben_rel',
    'Er spürte erheblichen wirtschaftlichen Druck.': '_druck_n_pressure_rel',
}
SENTENCES = [*POSITIVE, *NEGATIVE, *CONTROLS]
assert len(set(SENTENCES)) == len(SENTENCES)


def check(rows):
    for text, readings in zip(SENTENCES, rows):
        if text in NEGATIVE:
            if readings:
                yield f'{text} Unexpected analysis.'
        elif text in CONTROLS:
            if not any(CONTROLS[text] in r for r in readings):
                yield f'{text} Missing {CONTROLS[text]}.'
            if text == 'Er leidet unter Druck.':
                for pred in ('_unter_p_state_rel', '_leiden_v_n-unter-haben_rel'):
                    if not any(linked(r, pred, 'ARG2', SENSES['Druck']) for r in readings):
                        yield f'{text} Missing {pred} attachment.'
                if any('_unter_a_rel' in r for r in readings):
                    yield f'{text} Spurious scalar reading.'
        else:
            pred, role, sense = POSITIVE[text]
            if len(readings) != 1:
                yield f'{text} Expected a unique analysis, got {len(readings)}.'
            for r in readings:
                if not (quantified(r, sense) and linked(r, pred, role, sense)
                        and '_druck_n_print_rel' not in r):
                    yield f'{text} Check sense, argument and quantifier.'
                if 'erheblich' in text.lower() and not linked(r, '_erheblich_a_rel', 'ARG1', sense):
                    yield f'{text} Check adjective attachment.'
