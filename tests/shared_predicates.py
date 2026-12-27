"""Different auxiliary selections on both sides of a shared subject."""
import re
from coord_root import SENTENCE_ROOTS
from coord_series import predicates

MIXED = [
    'Er hat geschlafen und will gehen.', 'Er will gehen und hat geschlafen.',
    'Ich habe geschlafen und will gehen.', 'Wir haben geschlafen und wollen gehen.',
    'Ihr habt geschlafen und wollt gehen.', 'Du hast geschlafen und willst gehen.',
    'Er hat geschlafen oder will gehen.', 'Er hat geschlafen, aber will gehen.',
    'Er hat geschlafen – und will gehen.',
]
EMBEDDED = [
    'Er ist überzeugt, dass sie kommt, und hofft, bald zu kommen.',
    'Er gibt sich überzeugt, dass sie kommt, und hofft darauf, bald zu kommen.',
]
GOOD = [
    'Er hat geschlafen und hofft, bald zu kommen.', 'Er hat geschlafen und legt sich hin.',
    'Er ist gegangen und will schlafen.', 'Er kann schlafen und hat gegessen.',
    'Er kann schlafen und ist gegangen.', 'Er will schlafen und ist müde.',
    'Er ist müde und will schlafen.', 'Er ist überzeugt und hofft, bald zu kommen.',
    'Er gibt sich überzeugt, dass sie kommt, und hat geschlafen.',
    'Sie gibt sich zuversichtlich, dass er kommt, und will helfen.',
    'Er sagt, dass sie kommt, und will gehen.', 'Er hat geschlafen, aber er will gehen.',
    'Er hat geschlafen – und er will gehen.', 'Er hat geschlafen und will gehen und muss arbeiten.',
    'Gestern hat er geschlafen und will heute gehen.',
    'Ich weiß, dass er geschlafen hat und gehen will.',
]
BAD = [
    'Ich habe geschlafen und willst gehen.', 'Wir haben geschlafen und will gehen.',
    'Ihr habt geschlafen und wollen gehen.', 'Du hast geschlafen und will gehen.',
    'Er hat geschlafen und wollen gehen.', 'Er haben geschlafen und will gehen.',
    'Er hat geschlafen und will gegangen.', 'Er hat geschlafen und will geht.',
    'Er hat geschlafen und will dem Mann sehen.', 'Er hat geschlafen und will den Mann helfen.',
    'Er hat geschlafen und den Mann sieht.', 'Er hat geschlafen und er gehen will.',
    'Er sagt, dass sie kommt und will gehen.', 'Er sagt dass sie kommt, und will gehen.',
    'Er ist sicher, dass sie kommt und will gehen.', 'Gestern hat er geschlafen und wollen heute gehen.',
    'Ich weiß, dass er geschlafen hat und gehen wollen.',
]
FINAL = [
    'Der Mann, der heute schläft und morgen arbeitet, kommt.',
    'Der Mann, der sie kennt und sie liebt, kommt.',
    'Der Mann, der schläft und nach Hause gehen will, kommt.',
    'Der Mann, der geschlafen hat und gehen will, kommt.',
    'Wer heute schläft und morgen arbeitet, kommt.',
    'Wer heute schläft und morgen gehen will, kommt.',
    'Wer viel liest und wenig schreibt, lernt.',
    'Ich weiß, wer heute schläft und morgen arbeitet.',
    'Ich weiß, wer kommt und hier bleibt.',
    'Ich weiß, was ihn ärgert und sie freut.',
    'Ich weiß, was sie freut und ihn ärgert.',
    'Ich weiß, wer ihn sieht und sie freut.',
    'Ich weiß, wer ihn freut und sie sieht.',
    'Der Mann, der ihn ärgert und sie freut, kommt.',
    'Ich weiß, was ihnen gefällt und am Herzen liegt.',
    'Ich weiß, wer geschlafen hat und gehen will.',
    'Ich kenne den Mann, der hier lebt und dort arbeitet.',
]
INDEPENDENT = [
    'Ich kenne den Mann, den sie sieht und er kennt.',
    'Ich weiß, wer kommt und wen sie sieht.',
    'Ich weiß, dass er schläft und sie arbeitet.',
    'Ich weiß, wer schläft und wer arbeitet.',
]
BAD.extend([
    'Der Mann, der heute schläft und morgen arbeiten, kommt.',
    'Die Männer, die heute schlafen und morgen arbeitet, kommen.',
    'Wer heute schläft und will morgen gehen, kommt.',
    'Ich weiß, wer schläft und morgen arbeiten.',
    'Ich weiß, wer heute schläft und will morgen gehen.',
])
SENTENCES = MIXED + EMBEDDED + GOOD + BAD + FINAL + INDEPENDENT


def final_subject(text, row):
    if ' coord-comp-final-subject ' not in row:
        return False
    verbs = {p['name'].split('_v_')[0]: p.get('ARG1')
             for p in predicates(row) if '_v_' in p['name']}
    if 'freut' in text:
        first = 'ärgert' if 'ärgert' in text else 'sieht'
        rule = 'coord-atb-external' if text.index(first) < text.index('freut') else 'coord-atb-internal'
        if f' {rule} ' not in row:
            return False
        expected = ['_freuen', '_ärgern' if first == 'ärgert' else '_sehen']
    elif 'schläft und morgen arbeitet' in text:
        expected = ['_schlafen', '_arbeiten']
    elif 'geschlafen hat und gehen will' in text:
        expected = ['_schlafen', '_gehen', '_wollen']
    else:
        return True
    who = verbs.get(expected[0])
    return who and all(verbs.get(key) == who for key in expected)


def shared(row):
    eps = {ep['name']: ep for ep in predicates(row)}
    who = eps.get('_pron_n_ppro_rel', {}).get('ARG0')
    return who and all(eps.get(name, {}).get('ARG1') == who for name in (
        '_schlafen_v_n-haben_rel', '_wollen_v_modal-haben_rel', '_gehen_v_n-sein_rel'))


def embedded(row, presentation):
    eps = list(predicates(row))
    subjects = [ep['ARG0'] for ep in eps if ep['name'] == '_pron_n_ppro_rel']
    if len(subjects) != 2 or subjects[0] == subjects[1]:
        return False
    holes = dict(re.findall(r'(h\d+) qeq (h\d+)', row.partition(' ; ')[0]))
    he, she = subjects
    arrivals = {ep['ARG1']: ep['LBL'] for ep in eps if ep['name'] == '_kommen_v_n-sein_rel'}
    if set(arrivals) != {he, she}:
        return False
    if presentation and not any(ep['name'] == '_geben_v_refl-state-haben_rel'
                                and ep['ARG1'] == he for ep in eps):
        return False
    return (any(ep['name'] == '_überzeugt_a_rel' and ep['ARG1'] == he
                and ep.get('ARG2') == arrivals[she] for ep in eps)
            and any(ep['name'].startswith(('_hoffen_v_', '_hoffen-dass_v_')) and ep['ARG1'] == he
                    and holes.get(ep.get('ARG2'), ep.get('ARG2')) == arrivals[he] for ep in eps))


def run(parse, ace, image):
    for text, rows in zip(SENTENCES, parse(ace, image, SENTENCES, roots=SENTENCE_ROOTS, trees=True)):
        if bool(rows) != (text not in BAD):
            yield f'{text} Unexpected acceptability.'
        elif text in FINAL and not any(final_subject(text, r) for r in rows):
            yield f'{text} Missing shared final subject.'
        elif text in INDEPENDENT and any(' coord-comp-final-subject ' in r for r in rows):
            yield f'{text} False subject sharing.'
        elif text in MIXED and not any(shared(r) for r in rows):
            yield f'{text} Missing shared participant.'
        elif text in EMBEDDED and not any(embedded(r, 'gibt' in text) for r in rows):
            yield f'{text} Lost matrix subject, embedded subject or control.'
