"""Case, delimiters, scope and reference of supplements to a nominal."""
import re

from coord_series import predicates
from proper_names import named_arguments

PAIRS = {
    'Peter (SPD) schläft.': [('Peter', 'SPD')],
    'Peter (ÖVP) schläft.': [('Peter', 'ÖVP')],
    'Peter (SPÖ) schläft.': [('Peter', 'SPÖ')],
    'Der Minister (ÖVP) kommt.': [('_minister_n_rel', 'ÖVP')],
    'Er sieht Maria (ÖVP).': [('Maria', 'ÖVP')],
    'Sie hilft der Ministerin (ÖVP).': [('_ministerin_n_rel', 'ÖVP')],
    'Die künstliche Intelligenz (KI) ist wichtig.': [('_intelligenz_n_rel', 'KI')],
    'Maria (ÖVP) liebt Peter (CDU).': [('Maria', 'ÖVP'), ('Peter', 'CDU')],
    'Maria (ÖVP) liebt Peter (SPÖ).': [('Maria', 'ÖVP'), ('Peter', 'SPÖ')],
    'Der Verein (FCB) ist groß.': [('_verein_n_rel', 'FCB')],
    'Der Mann (Zbryskowski) schläft.': [('_mann_n_rel', 'Zbryskowski')],
    'Die Firma (ÖBB) ist groß.': [('_firma_n_rel', 'ÖBB')],
}
BAD = ['Peter (XYZ schläft.', 'Peter XYZ) schläft.', 'Der Mann (SPD schläft.',
       'Der Mann SPD) schläft.', 'Er sieht Maria (ÖVP.', 'Er sieht Maria ÖVP).',
       'Er hat den Verein (XYZ gesehen.', 'Er hat den Verein XYZ) gesehen.',
       'Der Mann (SPD) schlafen.', 'Der Mann (ÖVP) schlafen.', 'Der (ÖVP) Mann schläft.',
       'Peter (und) schläft.', 'Peter schläft (ÖVP).', 'Peter (xyz) schläft.',
       'Sie hilft die Ministerin (ÖVP).', 'Er sieht Maria (ÖVP)']
CONTROL = ['Das Robert-Koch-Institut (RKI) ist wichtig.', 'Das Institut (RKI) warnt ihn.',
           'Das Institut (RKI) warnt vor der Gefahr.', 'Er hat den Verein XYZ gesehen.',
           'Peter (45) (SPD) schläft.', 'Das Buch (2025) ist gut.', 'Er kommt 2023.']
INITIALISMS = [
    'RB Leipzig gewinnt.', 'Er spielt für RB Leipzig.',
    'Die Mannschaft spielt gegen den ASC Göttingen.',
    'RB Leipzig hat seinen Titel im DFB-Pokal verteidigt.',
]
BAD.extend(['RB Leipzig gewinnen.', 'Er spielt gegen rb Leipzig.', 'Er spielt gegen RB leipzig.',
            'Er spielt gegen RB Mann.', 'RB Peter gewinnt.', 'RB XYZ gewinnt.', 'RB Zzzzz gewinnt.'])
# Both the ordinary dictionary arc and the additional first-name
# candidate require access to the opening punctuation.
FULL_NAMES = {
    'Peter (Pia Walker) kommt.': ('Peter', 'Pia', 'Walker'),
    'Peter (Michelle Yeoh) kommt.': ('Peter', 'Michelle', 'Yeoh'),
    'Peter (Thomas Schubert) schläft.': ('Peter', 'Thomas', 'Schubert'),
    'Der Mann (Max Müller) kommt.': ('_mann_n_rel', 'Max', 'Müller'),
    'Er sieht Peter (Karl Schulz).': ('Peter', 'Karl', 'schulz'),  # lexical CARG
    'Er hilft dem Mann (Max Müller).': ('_mann_n_rel', 'Max', 'Müller'),
    'Sie hilft der Frau (Maria Schmidt).': ('_frau_n_rel', 'Maria', 'Schmidt'),
    'Peter (Matt Gaetz) kommt.': ('Peter', 'Matt', 'Gaetz'),
}
BAD.extend(['Peter (Thomas Schubert schläft.', 'Peter Thomas Schubert) schläft.',
            'Peter (Thomas Schubert) schlafen.', 'Peter (Thomas schubert) schläft.',
            'Peter (thomas Schubert) schläft.', 'Er hilft den Mann (Thomas Schubert).',
            'Er sieht Peter (Thomas Schubert)', 'Peter (Matt Gaetz schläft.'])
POSSESSORS = ['Der Mann (Peters Vater) schläft.', 'Die Frau (Peters Mutter) kommt.']
SENTENCES = [*PAIRS, *BAD, *CONTROL, *INITIALISMS, *FULL_NAMES, *POSSESSORS]


def linked(row, person, name):
    def index(value):
        expr = f'"{value}"' if value.startswith('_') else 'named_rel'
        carg = '' if value.startswith('_') else f' CARG: "{value}"'
        match = re.search(fr'{expr}<[^>]+> LBL: h\d+{carg} ARG0: (x\d+)', row)
        return match[1] if match else None

    head, other = index(person), index(name)
    return head and other and re.search(
        fr'"appos_rel"<[^>]+> LBL: h\d+ ARG1: {head} ARG0: e\d+(?: \[[^]]*\])? ARG2: {other} ', row)


def check(rows):
    for text, readings in zip(SENTENCES, rows):
        if bool(readings) != (text not in BAD):
            yield f'{text} Unexpected acceptability.'
        if text in INITIALISMS:
            if not any('initialism-place-name' in row and 'compound_rel' in row
                       and 'np-to-det' not in row for row in readings):
                yield f'{text} No independently licensed name.'
            continue
        if text in POSSESSORS:
            if len(readings) != 1 or 'poss_rel' not in readings[0]:
                yield f'{text} Expected one possessor with inflection inside punctuation.'
            continue
        if text in FULL_NAMES:
            host, given, family = FULL_NAMES[text]
            # Thomas can independently be the genitive of the stored
            # surname Thoma. Count this potential possessor separately.
            full = [row for row in readings if 'poss_rel' not in row]
            owners = [row for row in readings if 'poss_rel' in row]
            if len(full) != 1 or len(owners) > 1:
                yield f'{text} Expected a unique full name.'
            if owners and (given != 'Thomas' or 'Thoma' not in named_arguments(owners[0])):
                yield f'{text} Unexpected possessive reading.'
            for row in full:
                names = named_arguments(row)
                if (not linked(row, host, family) or given not in names or family not in names
                        or not any(p['name'] == 'compound_rel' and p.get('ARG1') == names[family]
                                   and p.get('ARG2') == names[given] for p in predicates(row))):
                    yield f'{text} Expected a full personal name linked to its host.'
            continue
        pairs = PAIRS.get(text)
        if not pairs:
            continue
        if len(pairs) == 1 and len(readings) > 1:
            yield f'{text} Duplicated supplement.'
        for row in readings:
            if row.count('"appos_rel"') != len(pairs) or not all(linked(row, *p) for p in pairs):
                yield f'{text} Incorrect apposition.'
