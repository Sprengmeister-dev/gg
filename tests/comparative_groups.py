"""Distribution and proportional thresholds have distinct nominal domains."""
from coord_root import SENTENCE_ROOTS
from coord_series import predicates

GROUPS = [f'Immer {op} {domain} schlafen.' for op in ('mehr', 'weniger')
          for domain in ('der Kinder', 'dieser Menschen', 'von den Kindern', 'von ihnen', 'von uns', 'von euch')]
GROUPS.extend(['Er kennt immer mehr von ihnen.', 'Er hilft immer mehr von ihnen.',
               'Er sieht immer mehr der Kinder.', 'Er hilft immer mehr der Kinder.',
               'Mit immer mehr von ihnen spricht er.', 'Mehr von ihnen kommen.', 'Mehr der Kinder kommen.'])
SHARES = [f'{op} als {denominator} schläft.' for op in ('Mehr', 'Weniger')
          for denominator in ('jeder zweite Mann', 'jede zweite Frau', 'jedes dritte Kind',
                              'jeder Zweite', 'jede Dritte', 'jeder zweite der Männer')]
SHARES.extend(['Er hilft mehr als jedem zweiten Mann.', 'Er kennt mehr als jeden zweiten Mann.',
               'Er kennt mehr als jede zweite Frau.', 'Er hilft mehr als jedem Dritten.'])
OTHER = ['Er hilft mehr als jeder zweite Mann.', 'Weniger als ein Drittel der Kinder schläft.',
         'Er trinkt mehr Wasser.', 'Er hilft einem von ihnen.', 'Er arbeitet mehr als sie.',
         'Der zweite Mann kommt.', 'Fast jeder Zweite kommt.', 'Mehr als ein Kind schläft.']
BAD = ['Mehr von ihnen kommt.', 'Mehr der Kinder kommt.', 'Mehr von ihnen schläft.',
       'Mehr die Kinder kommen.', 'Mehr von den Kinder kommen.', 'Mehr von ihm kommen.',
       'Mehr von der Frau kommen.', 'Mehr des Mannes kommen.', 'Mehr von die Kinder kommen.',
       'Mehr als jeder Mann schläft.', 'Mehr als der zweite Mann schläft.',
       'Mehr als jeder dritte Mann schlafen.', 'Mehr als jede zweite Mann schläft.',
       'Deutlich weniger weniger Kinder schlafen.']
SENTENCES = GROUPS + SHARES + OTHER + BAD


def subset(row, text):
    eps = list(predicates(row))
    rels = {e['name']: e for e in eps}
    subset = rels.get('subset_n_rel', {}).get('ARG0')
    edge = rels.get('member_of_rel', {})
    group = edge.get('ARG2')
    if not subset or not group or subset == group or subset != edge.get('ARG1'):
        return False
    if ' von ' in text and rels.get('_von_p_sel_rel', {}).get('ARG2') != group:
        return False
    if 'immer' in text.lower() and rels.get('_immer_a_grad_rel', {}).get('ARG1') != subset:
        return False
    return any('_v_' in e['name'] and subset in (e.get('ARG1'), e.get('ARG2')) for e in eps) or (
        text.startswith('Mit ') and any('_mit_p_' in e['name'] and e.get('ARG2') == subset for e in eps))


def threshold(row):
    rels = {e['name']: e for e in predicates(row)}
    ord_ = rels.get('ord_rel', {})
    bound = rels.get('_mehr+als_a_rel') or rels.get('_weniger+als_a_rel') or {}
    return (ord_ and bound and bound.get('ARG1') == ord_.get('ARG1') == rels.get('_jed_q_rel', {}).get('ARG0')
            and bound['LBL'] == ord_['LBL'] and ' imperative ' not in row)


def run(parse, ace, image):
    for text, rows in zip(SENTENCES, parse(ace, image, SENTENCES, roots=SENTENCE_ROOTS, trees=True)):
        if bool(rows) != (text not in BAD):
            yield f'{text} Unexpected acceptability.'
        elif text in GROUPS and not any(subset(row, text) for row in rows):
            yield f'{text} Missing subset or domain.'
        elif text in SHARES and not any(threshold(row) for row in rows):
            yield f'{text} Missing threshold on the ordinal.'
        elif text in OTHER and any('subset_n_rel' in row or '-share ' in row for row in rows):
            yield f'{text} Unexpected proportional reading.'
        if any('subset_n_rel' in row and any(rule in row for rule in
               [' time-v-mod ', ' day-v-mod ', ' distance-v-mod ']) for row in rows):
            yield f'{text} A subset is not a measurement.'
