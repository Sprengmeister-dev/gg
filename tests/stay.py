"""Selected predicates vs. free modifiers on lexical bleiben."""
from coord_series import predicates

PROVERB = 'Wer nicht fragt, bleibt dumm.'
SELECTED = [PROVERB, 'Sie bleiben dumm.', 'Dumm bleibt er.',
            'Ich glaube, dass er dumm bleibt.', 'Er bleibt sehr dumm.',
            'Er bleibt dümmer.', 'Er bleibt intelligent.'] + [
    f'Er bleibt {word}.' for word in 'dumm doof klug schlau gescheit'.split()]
CONTROLS = {
    'Er hat das Fenster weit geöffnet.': ['haben-t', 'haben-aux-gen'],
    'Er bleibt.': ['bleiben_cop-var'],
    'Er bleibt hier.': ['bleiben_cop-var', 'bleiben-raising'],
    'Er bleibt freiwillig.': ['bleiben_cop-var'],
    'Er bleibt allein hier.': ['prd-secondary-predication-lrule'],
    'Er fragt dumm.': ['dumm-isect', 'dumm-isect-prd'],
    'Er lacht dumm.': ['dumm-isect'],
    'Er antwortet klug.': ['klug-isect'],
    'Er ist dumm.': ['dumm-isect-prd'],
    'Er wird dumm.': ['dumm-isect-prd'],
    'Er ist dumm geblieben.': ['bleiben-raising'],
    'Er will dumm bleiben.': ['bleiben-raising'],
}
SENTENCES = SELECTED + list(CONTROLS)


def check(rows):
    errors = []
    for sentence, readings in zip(SENTENCES, rows):
        if sentence in SELECTED and (len(readings) != 1 or ' bleiben-raising ' not in readings[0]):
            errors.append(f'{sentence} Expected just the selected predicate, got {len(readings)}.')
        for rule in CONTROLS.get(sentence, []):
            if not any(f' {rule} ' in row for row in readings):
                errors.append(f'{sentence} Missing {rule}.')
        if sentence == PROVERB:
            for row in readings:
                eps = {p['name']: p for p in predicates(row)}
                person = eps.get('_fragen-nach_v_n-haben_rel', {}).get('ARG1', '')
                adj = eps.get('_dumm_a_rel', {})
                stay = eps.get('_bleiben_v_sein_rel', {})
                constraint = f"{stay.get('ARG2')} qeq {adj.get('LBL')}"
                hcons = row.partition('HCONS:')[2].partition('>')[0]
                if f' {constraint} ' not in hcons:
                    errors.append(f'{sentence} Missing scope constraint {constraint}.')
                if (not person.startswith('x') or person != adj.get('ARG1')
                        or stay.get('ARG1') != adj.get('LBL')):
                    errors.append(f'{sentence} Wrong holder or scope of dumm.')
    return errors
