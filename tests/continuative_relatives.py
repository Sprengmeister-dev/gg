"""A sentential antecedent is neither a nominal head nor an interrogative."""
import re
from coord_series import predicates
from coord_root import SENTENCE_ROOTS

WAS = [
    'Er schläft, was mich freut.', 'Er schläft, was mich überrascht.',
    'Er kommt, was ich weiß.', 'Er bleibt, was ich begrüße.',
    'Er ist krank, was mich überrascht.', 'Er ist krank, was bedeutet, dass er nicht kommt.',
    'Die Kinder schlafen, was uns freut.', 'Er hat geschlafen, was mich überrascht.',
]
PP = ['Er schläft, worüber ich mich freue.', 'Er kommt, womit ich rechne.',
      'Er kommt, worauf ich hoffe.']
CAUSE = [
    'Er ist krank, weshalb er nicht kommt.', 'Er ist krank, weswegen er nicht kommt.',
    'Er ist krank, weshalb er zu Hause bleibt.', 'Er schläft, weshalb ich gehe.',
    'Es regnet, weshalb wir zu Hause bleiben.',
]
NOUN = [f'Das ist der Grund, {word} er geht.' for word in ['warum', 'weshalb', 'weswegen', 'wieso']]
NOUN.extend(['Das sind die Gründe, warum ich komme.', 'Der Grund, warum er kommt, ist klar.',
             'Er kennt den Grund, warum sie kommt.', 'Es gibt viele Gründe, warum sie kommt.'])
NOUN_PP = ['Das ist das Buch, worüber wir reden.', 'Das ist das Thema, worüber wir sprechen.',
           'Das ist das Geschenk, worüber ich mich freue.', 'Das ist etwas, worauf ich hoffe.',
           'Das ist etwas, womit ich rechne.']
BAD = ['Er schläft was mich freut.', 'Er schläft, was freut mich.', 'Er schläft, was mich freuen.',
       'Er schläft, wer mich freut.', 'Er schläft, der mich freut.', 'Er schläft, die mich freut.',
       'Er schläft, warum sie kommt.', 'Er schläft, weshalb kommt sie.',
       'Er schläft weshalb sie geht.', 'Er schläft, weshalb sie gehst.',
       'Das ist der Mann, warum er geht.', 'Der Mann, warum er geht, schläft.',
       'Der Grund warum er kommt, ist klar.', 'Der Grund, warum er kommt ist klar.',
       'Das ist der Grund, warum kommt er.', 'Er schläft, worüber freue ich mich.']
OTHER = ['Er fragt, warum sie kommt.', 'Warum schläft er?', 'Weshalb kommt er?',
         'Das ist der Mann, der mich freut.', 'Er freut sich darüber, dass ich komme.',
         'Er rechnet damit, dass sie kommt.', 'Worüber freut er sich?']
SENTENCES = WAS + PP + CAUSE + NOUN + NOUN_PP + BAD + OTHER


def bound(row, text):
    eps = list(predicates(row))
    link = next((e for e in eps if e['name'] == 'continuation_rel'), None)
    fact = next((e for e in eps if e['name'] == 'clausal_antecedent_rel'), None)
    if not link or not fact or link['ARG1'] != fact['ARG1']:
        return False
    if f"INDEX: {link['ARG1']} " not in row.partition(' ; ')[0]:
        return False
    if not any(e['name'] == 'pronoun_q_rel' and e['ARG0'] == fact['ARG0']
               and f"{e['RSTR']} qeq {fact['LBL']}" in row for e in eps):
        return False
    labels = {link['ARG2']}
    for e in eps:
        if e['name'] == '_neg_a_rel' and e['LBL'] in labels:
            labels.update(re.findall(e['ARG1'] + r' qeq (h\d+)', row))
    local = [e for e in eps if e['LBL'] in labels and '_v_' in e['name']]
    if text in WAS:
        return any(fact['ARG0'] in (e.get('ARG1'), e.get('ARG2')) for e in local)
    if text in CAUSE:
        return any(e['name'] == '_grund_p_rel' and e.get('ARG2') == fact['ARG0']
                   and e.get('ARG1') in {v['ARG0'] for v in local} for e in eps)
    return any('_p_sel_rel' in e['name'] and e.get('ARG2') == fact['ARG0']
               and any(e['ARG0'] in v.values() for v in local) for e in eps)


def nominal(row, pp):
    eps = list(predicates(row))
    if any(e['name'] == 'continuation_rel' for e in eps):
        return False
    anchors = {e['ARG0'] for e in eps if e['name'] == '_grund_n_rel' or
               (pp and ('_n_' in e['name'] or e['name'] == 'abstr_nom_rel'))}
    return any(e.get('ARG2') in anchors and ('_p_sel_rel' in e['name'] if pp
               else e['name'] == '_grund_p_rel') for e in eps)


def run(parse, ace, image):
    for text, rows in zip(SENTENCES, parse(ace, image, SENTENCES, roots=SENTENCE_ROOTS, trees=True)):
        extra = [r for r in rows if 'continuation_rel' in r]
        if bool(rows) != (text not in BAD):
            yield f'{text} Unexpected acceptability.'
        elif text in WAS + PP + CAUSE and not any(bound(r, text) for r in extra):
            yield f'{text} Missing reference to the assertion.'
        elif text in NOUN + NOUN_PP and not any(nominal(r, text in NOUN_PP) for r in rows):
            yield f'{text} Missing nominal antecedent.'
        elif text in OTHER and extra:
            yield f'{text} Unexpected clausal antecedent.'
