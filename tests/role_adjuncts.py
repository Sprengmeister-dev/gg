"""Subject roles, collective readings, comparisons and selected object roles."""
import re

from coord_root import SENTENCE_ROOTS
from pnc import quantified
from questions import linked

NOUNS = {'Lehrer': 'lehrer', 'Ärzte': 'arzt', 'Profis': 'profi',
         'Ärztinnen': 'ärztin', 'Experten': 'experte'}
PLURAL = {frame.format(word): stem for word, stem in NOUNS.items()
          for frame in ('Sie arbeiten als {}.', 'Als {} arbeiten sie.',
                        'Wir arbeiten als {}.', 'Ihr arbeitet als {}.',
                        'Sie haben als {} gearbeitet.', 'Sie wollen als {} arbeiten.',
                        'Er glaubt, dass sie als {} arbeiten.',
                        'Die Männer arbeiten als {}.')}
PLURAL.update({'Als Profis haben sie keinen Urlaub.': 'profi',
               'Als Ärzte helfen sie den Kindern.': 'arzt',
               'Sie arbeiten als gute Ärzte.': 'arzt',
               'Als Kinder lebten sie in Berlin.': 'kind',
               'Die Männer kamen als Gäste.': 'gast'})
SINGULAR = {'Er arbeitet als Lehrer.': 'lehrer', 'Er arbeitet als Arzt.': 'arzt',
            'Sie arbeiten als Team.': 'team', 'Sie arbeiten als Gruppe.': 'gruppe'}
KEEP = ['Er ist Profi.', 'Sie ist Expertin.', 'Er ist Experte.',
        'Der Mann ist Arzt.', 'Er sieht sie als Ärzte.', 'Sie sehen ihn als Arzt.',
        'Er sieht ihn als Arzt.', 'Wir sehen ihn als Arzt.',
        'Sie halten ihn für einen guten Arzt.', 'Die Frau ist Ärztin.',
        'Der Mann gilt als Lehrer.', 'Er sieht den Profi.',
        'Er arbeitet als Teil der Gruppe.', 'Er ist schneller als Profis.',
        'Er läuft schneller als Lehrer.', 'Er arbeitet mit Ärzten.',
        'Er kommt als Gast.', 'Sie arbeiten als Mannschaft.',
        'Sie kennen ihn als Arzt.', 'Er kennt die Männer als Ärzte.',
        'Er arbeitet als solcher.', 'Er kennt ihn als solchen.']
BAD = [f'{before} {role}{after}' for role in ('Ärzte', 'Profis', 'Ärztinnen')
       for before, after in [('Er arbeitet als', '.'), ('Ich arbeite als', '.'),
                             ('Er hat als', ' gearbeitet.'), ('Er will als', ' arbeiten.'),
                             ('Er glaubt, dass er als', ' arbeitet.')]]
BAD.extend(['Als Profis hat er keinen Urlaub.', 'Sie arbeiten als Ärzten.',
            'Sie arbeiten als guten Ärzte.', 'Sie arbeiten als Arzt.',
            'Sie arbeiten als Profi.', 'Sie arbeiten als Ärztin.',
            'Sie arbeiten als ärzte.', 'Sie arbeiten als Ärzte',
            'Er sieht Profi.', 'Profi schläft.', 'Er hilft Profi.'])
# The two conjuncts share syntactic category but have independent subjects.
PARATAXIS = [
    'Peter schläft, die Kinder lachen.', 'Die Kinder lachen, Peter schläft.',
    'Die Weihnachtsmärkte stehen vor der Tür, die Vorfreude steigt.',
    'Sie arbeiten als Ärzte, Peter schläft.', 'Peter schläft, sie arbeiten als Ärzte.',
]
BAD.extend(['Er arbeitet als Ärzte, die Kinder lachen.',
            'Die Kinder lachen, er arbeitet als Ärzte.'])
SENTENCES = [*PLURAL, *SINGULAR, *KEEP, *PARATAXIS, *BAD]


def run(parse, ace, image):
    rows = parse(ace, image, SENTENCES, roots=SENTENCE_ROOTS, trees=True)
    for text, readings in zip(SENTENCES, rows):
        if text in BAD:
            if readings:
                yield f'Unexpected role, number, case or spelling: {text}'
            continue
        if not readings:
            yield f'Missing analysis: {text}'
            continue
        if text in PARATAXIS:
            if not any(' recursive-ev-coord ' in row and 'implicit_coord_rel' in row
                       for row in readings):
                yield f'Missing asyndetic coordination: {text}'
            continue
        if text in KEEP:
            continue
        number = 'pl' if text in PLURAL else 'sg'
        pred = f'_{PLURAL.get(text) or SINGULAR[text]}_n_rel'
        valid = False
        for row in readings:
            if not linked(row, '_als_p_rel', 'ARG2', pred):
                continue
            valid = True
            role = re.search(r'_als_p_rel"?<[^>]+>(?:[^\[\]]|\[[^\]]*\])*ARG2: (x\d+)', row)
            if (not quantified(row, pred) or not role or
                    not re.search(rf'\b{role[1]} \[ x [^]]*NUM: {number}\b', row)):
                yield f'Unbound or mismatching role noun: {text}'
        if not valid:
            yield f'No relation to the role: {text}'
