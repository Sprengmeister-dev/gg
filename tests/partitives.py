"""Genitive and prepositional partitives. Check inflection, role separation and the MRS link."""
import re

PARADIGMS = (
    ('Männer', 'Einer', 'Keiner', 'Jeder', 'einen', 'einem'),
    ('Frauen', 'Eine', 'Keine', 'Jede', 'eine', 'einer'),
    ('Kinder', 'Eines', 'Keines', 'Jedes', 'eines', 'einem'),
)
EXPECTED = {}
REJECT = []
for group, one, none, each, acc, dat in PARADIGMS:
    for form, pred in ((one, '_indef_q_rel'), (none, '_kein_q_rel'), (each, '_jed_q_rel')):
        EXPECTED[f'{form} der {group} schläft.'] = pred
        REJECT.append(f'{form} der {group} schlafen.')
    for intro, form in (('Ich sehe', acc), ('Ich helfe', dat), ('Ich spreche mit', dat)):
        EXPECTED[f'{intro} {form} der {group}.'] = '_indef_q_rel'
    for other, wrong, *_ in PARADIGMS:
        if other != group:
            REJECT.append(f'{wrong} der {group} schläft.')
EXPECTED.update({
    'Fast jeder der Männer schläft.': '_fast+jed_q_rel',
    'Fast keine der Frauen schläft.': '_fast+kein_q_rel',
    'Gar keiner der Männer schläft.': '_gar+kein_q_rel',
    'Eine der Sitzbänke der Bergstation ist frei.': '_indef_q_rel',
    'Der Mann legt sich auf eine der Sitzbänke der Bergstation.': '_indef_q_rel',
    'Einer von uns schläft.': '_indef_q_rel',
    'Einer von ihnen schläft.': '_indef_q_rel',
    'Eine von den Frauen schläft.': '_indef_q_rel',
    'Einer von drei Männern schläft.': '_indef_q_rel',
    'Ich helfe einem von euch.': '_indef_q_rel',
    'Ich kenne jeden von euch.': '_jed_q_rel',
    'Sie kennt keinen von uns.': '_kein_q_rel',
    'Einer dieser Männer schläft.': '_indef_q_rel',
    'Einer meiner Freunde schläft.': '_indef_q_rel',
    'Eine der besten Spielerinnen gewinnt.': '_indef_q_rel',
    'Er ist einer der Männer.': '_indef_q_rel',
    'Das ist einer der Schlüsselpunkte in Daytona.': '_indef_q_rel',
    'Er kennt keinen der Männer.': '_kein_q_rel',
    'Er kennt jeden der Männer.': '_jed_q_rel',
    'Einer der Männer, die schlafen, lacht.': '_indef_q_rel',
    'Er kennt einen der Männer und eine der Frauen.': '_indef_q_rel',
})
REJECT.extend((
    'Einer von den Frauen schläft.', 'Einer von dem Mann schläft.',
    'Einer von ihm schläft.', 'Einer von uns schlafen.', 'Einer von die Männer schläft.',
    'Fast jede der Männer schläft.', 'Kein der Männer schläft.', 'Niemand der Männer schläft.',
    'Einen der Männer schläft.', 'Einer dem Mann schläft.', 'Einer der Frau schläft.',
    'Einer des Mannes schläft.', 'Einer den Männern schläft.', 'Er der Männer schläft.',
    'Etwas der Kinder schläft.', 'Nichts der Frauen schläft.', 'Jemand der Männer schläft.',
    'Ich sehe einer der Männer.', 'Ich helfe einen der Männer.',
))
CONTROLS = ('Einer schläft.', 'Jeder schläft.', 'Keiner schläft.', 'Die Mutter der Kinder schläft.',
            'Der Mann der Frau schläft.', 'Die Kinder schlafen.', 'Ein Mann schläft.')
SENTENCES = [*EXPECTED, *REJECT, *CONTROLS]


def linked(reading, pred):
    # Match by role names and variable identity, independently of ACE's numbering.
    rels = [(name, dict(re.findall(r'(LBL|ARG[012]|RSTR): ([xh]\d+)', body)))
            for name, body in re.findall(r'\[ "?([^"< ]+)"?<[^>]+>((?:[^\[\]]|\[[^\]]*\])*)\]', reading)]
    for name, roles in rels:
        if name != 'member_of_rel':
            continue
        x, y, h = roles['ARG1'], roles['ARG2'], roles['LBL']
        if x == y or not any(n == pred and r.get('ARG0') == x and r.get('RSTR') == h for n, r in rels):
            return False
        if not any(n == 'abstr_nom_rel' and r.get('ARG0') == x and r.get('LBL') == h for n, r in rels):
            return False
        if '_von_p_sel_rel<' in reading and not any(
                r.get('ARG1') == x and r.get('ARG2') == y and n == '_von_p_sel_rel' for n, r in rels):
            return False
        if not any(n.endswith('_q_rel') and r.get('ARG0') == y for n, r in rels):
            return False
    return '"member_of_rel"' in reading


def check(results):
    for text, readings in zip(SENTENCES, results):
        if text in REJECT:
            if readings:
                yield f'{text} Unexpected acceptance.'
        elif not readings:
            yield f'{text} Missing analysis.'
        elif text in EXPECTED:
            count = 2 if ' und ' in text else 1
            if not any(r.count('"member_of_rel"') == count and linked(r, EXPECTED[text]) for r in readings):
                yield f'{text} Missing partitive restrictor.'
        elif any('"member_of_rel"' in r for r in readings):
            yield f'{text} Spurious group.'
