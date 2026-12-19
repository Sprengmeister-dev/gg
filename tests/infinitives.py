"""Check conversion, bare pressure readings and selected complements."""
from pathlib import Path

from coord_series import predicates
from questions import linked

ROOT = Path(__file__).resolve().parents[1]
# Frozen regression inventory. Never consulted by the grammar.
WORDS = (ROOT / 'tests/infinitive-forms.txt').read_text().splitlines()
assert len(WORDS) == len(set(WORDS)) == 2569


def event_link(mrs, lemma):
    eps = list(predicates(mrs))
    targets = {(ep['ARG1'], ep['span']) for ep in eps
               if ep['name'] == 'nominalization_rel' and ep['ARG0'].startswith('x')}
    return any((ep['LBL'], ep['span']) in targets and ep['ARG0'].startswith('e')
               and ep['name'].split('_v_')[0][1:].replace('+', '') == lemma
               for ep in eps if '_v_' in ep['name'])


NOMINAL = {f'Das {w.capitalize()} ist gut.': w for w in WORDS}
NOMINAL.update({'Schlafen ist gesund.': 'schlafen', 'Das schnelle Laufen ist gesund.': 'laufen',
                'Das Lesen ist gut.': 'lesen', 'Das Wandern ist gesund.': 'wandern'})
PRESSURE = {f'{prefix}druck ist gefährlich.': f'_{prefix.lower()}druck_n'
            for prefix in ('Zeit', 'Kosten', 'Leistungs', 'Wettbewerbs', 'Konkurrenz',
                           'Leidens', 'Nachfrage')}
PRESSURE.update({s: '_druck_n_pressure_rel' for s in
                 ('Druck ist gefährlich.', 'Wirtschaftlicher Druck überrascht mich.',
                  'Erheblicher Druck ist gefährlich.', 'Er steht unter Druck.')})
TARGET = 'Erheblicher wirtschaftlicher Druck hat mich zum Schlafen veranlasst.'
SELECTED = {TARGET: 'nominalization_rel',
            'Er hat mich zum Schlafen veranlasst.': 'nominalization_rel',
            'Er veranlasst mich zum Lachen.': 'nominalization_rel',
            'Er hat mich zum schnellen Schlafen veranlasst.': 'nominalization_rel',
            'Ich wurde zum Schlafen veranlasst.': 'nominalization_rel',
            'Er hat mich zur Abreise veranlasst.': '_abreise_n_rel',
            'Er hat mich zu einer Reise veranlasst.': '_reise_n_rel',
            'Er hat mich zum Kauf veranlasst.': '_kauf_n_rel',
            'Er hat mich zu dem Kauf veranlasst.': '_kauf_n_rel'}
OLD = 'Er hat den Kauf veranlasst.'
CONTROL = ['Er hat mich veranlasst, zu schlafen.', 'Ich wurde veranlasst, zu schlafen.',
           'Er hat mich dazu veranlasst, zu schlafen.']
NEGATIVE = ['Erhebliche Druck ist gefährlich.', 'Erheblicher Druck sind gefährlich.',
            'Er kauft Druck.', 'Er hilft Druck.', 'Großer Tisch ist schön.',
            'Das schlafen ist gesund.', 'Das Schlafens ist gesund.', 'Der Schlafen ist gesund.',
            'Das Schlafen sind gesund.', 'Er hat Zeit zum schlafen.',
            'Er hat mich zur Schlafen veranlasst.', 'Er hat mich zum Abreise veranlasst.',
            'Er hat mich zu den Kauf veranlasst.', 'Er hat mir zum Schlafen veranlasst.',
            'Er hat mich zum Schlafens veranlasst.', 'Er hat mir veranlasst, zu schlafen.']
SENTENCES = [*NOMINAL, *PRESSURE, *SELECTED, OLD, *CONTROL, *NEGATIVE]


def check(rows):
    errors = []
    for text, readings in zip(SENTENCES, rows):
        if text in NEGATIVE:
            if readings:
                errors.append(f'{text} Unexpected analysis.')
            continue
        if not readings:
            errors.append(f'{text} Missing analysis.')
            continue
        if text in NOMINAL and not any(event_link(r, NOMINAL[text]) for r in readings):
            errors.append(f'{text} Missing event link.')
        if text in PRESSURE and (len(readings) != 1 or PRESSURE[text] not in readings[0]):
            errors.append(f'{text} Check zero article and sense.')
        person = '_pron_n_ppro_rel' if text.startswith('Ich ') else '_pron_n_rel'
        if text in SELECTED:
            v = '_veranlassen_v_n-a-zu-haben_rel'
            for r in readings:
                if not (linked(r, v, 'ARG3', SELECTED[text]) and '_zu_p_sel_rel' in r
                        and '_haben_v_n-a-haben_rel' not in r
                        and linked(r, v, 'ARG2', person)):
                    errors.append(f'{text} Check selected arguments.')
                if text == TARGET and not (linked(r, v, 'ARG1', '_druck_n_pressure_rel')
                                           and '_schlafen_v_n-haben_rel' in r and 'PERF: +' in r):
                    errors.append(f'{text} Check subject, event and tense.')
        if text == OLD and not any(linked(r, '_veranlassen_v_n-a-haben_rel', 'ARG2', '_kauf_n_rel')
                                  for r in readings):
            errors.append(f'{text} Lost transitive frame.')
        if text in CONTROL and not all(
                linked(r, '_schlafen_v_n-haben_rel', 'ARG1', person)
                and linked(r, '_veranlassen_v_n-a-h-haben_rel', 'ARG2', person)
                for r in readings):
            errors.append(f'{text} Check object control.')
    return errors
