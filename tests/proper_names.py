"""Name spelling, inflection, evidence for surnames and MRS attachment."""
import re
from questions import linked

NOVEL = ('QZX', 'XQZ', 'TSMC', 'MSN', 'AOL', 'AMD')
NAMES = {
    'IBM wächst.': 'IBM',
    'SAP wächst.': 'SAP',
    'BMW wächst.': 'BMW',
    'Die CeBIT beginnt.': 'CeBIT',
    'Die IFA beginnt.': 'IFA',
    'MobilCom wächst.': 'MobilCom',
    'Er arbeitet bei IBM.': 'IBM',
    'Er arbeitet bei SAP.': 'SAP',
    'Peter sieht IBM heute.': 'IBM',
    'IBM und SAP arbeiten.': 'IBM',
    'Die USA sind groß.': 'USA',
    'AT&T arbeitet.': 'AT&T',
    'Er arbeitet bei AT&T.': 'AT&T',
    'Die BMW fahren.': 'BMW',
    'Er ist bei eBay.': 'eBay',
    'Microsoft arbeitet.': 'Microsoft',
    'Der BUND arbeitet.': 'BUND',
    'Er arbeitet bei VIA.': 'VIA',
    'DeCSS ist neu.': 'DeCSS',
    'QZX und XQZ wachsen.': 'QZX',
}
for name in NOVEL:
    for pattern in ('{} wächst.', 'Peter sieht {}.', 'Er arbeitet bei {}.', 'Er sieht {} heute.'):
        NAMES[pattern.format(name)] = name
COMPLEX = {
    'Anna Müller-Schmidt arbeitet.': ('Anna', 'Müller-Schmidt'),
    'Peter Schmidt-Müller schläft.': ('Peter', 'Schmidt-Müller'),
    'Christiane Schulzki-Haddouti schläft.': ('Christiane', 'Schulzki-Haddouti'),
    'Anna Müller-Schmidt arbeitet bei SAP.': ('Anna', 'Müller-Schmidt'),
    'Peter sieht Anna Müller-Schmidt.': ('Anna', 'Müller-Schmidt'),
}
TITLES = [f'{title} Müller-Schmidt schläft.' for title in ('Herr', 'Frau', 'Herr Dr.', 'Frau Dr.')]
GENITIVE = {
    'Die Wirtschaft Deutschlands wächst.': ('Deutschland', '_wirtschaft_n_rel'),
    'Die Wirtschaft Frankreichs wächst.': ('Frankreich', '_wirtschaft_n_rel'),
    'Das Buch Annas ist gut.': ('Anna', '_buch_n_rel'),
    'Die Kinder Annas schlafen.': ('Anna', '_kind_n_rel'),
    'Die Hauptstadt Deutschlands ist Berlin.': ('Deutschland', '_hauptstadt_n_rel'),
}
CONTROLS = {
    'Die SMS sind neu.': '_sms_n_rel',
    'Der " Mann " schläft.': 'quoted-constituent',
    'Ein " Generalverdacht " ist schlecht.': 'quoted-constituent',
    'Deutschlands Wirtschaft wächst.': 'np-to-det',
    'Der Chef des Unternehmens schläft.': 'n-mod-gen-np',
    'Die Wirtschaft von Deutschland wächst.': 'CARG: "Deutschland"',
    'Das 40-Bit-System ist gut.': '_40-Bit_a_rel',
    'Der Mann schläft.': '_mann_n_rel',
    'Die SMS ist neu.': '_sms_n_rel',
    'Die Kinder schlafen.': '_kind_n_rel',
    'Der Hund Bello schläft.': 'enge-apposition-rule',
    'Der Apfel-Kuchen ist gut.': '_kuchen_n_rel',
    'Die Hauptstadt Berlin ist groß.': 'enge-apposition-rule',
}
CODES = {'Er hat 120 EUR.': 'euro', 'Er hat 120 USD.': 'dollar', 'Er hat 120 CHF.': 'franc'}
NEGATIVE = [
    'Ibm arbeitet.', 'ibm arbeitet.', 'sap arbeitet.', 'Sap arbeitet.',
    'QZX wachsen.', 'XQZ wachsen.', 'IBM wachsen.', 'SAP wachsen.',
    'QZX und XQZ wächst.', 'SAP und IBM wächst.', 'Der MANN schläft.',
    'DIE schläft.', 'DER Mann schläft.', 'Die KINDER schlafen.', 'Peter sieht DER.',
    'Der MaNn schläft.', 'Die Frau IST müde.', 'SIE arbeitet für SAP.',
    'Peter Und Maria schlafen.', 'Die Usa sind groß.', 'Er ist bei Ebay.',
    'Ich sehe Müller-Schmidt.', 'Er sieht Mann-Frau.', 'Der Müller-Schmidt schläft.',
    'Mann schläft.', 'Er sieht Kunde.',
]
NO_GENITIVE = ['Die Wirtschaft Deutschland wächst.', 'Das Buch Anna ist gut.',
               'Das Buch Xorvants ist gut.', 'QZX Chef schläft.']
# A label or two ordered bounds supply numerical evidence. Check all
# analyses so that one good MRS cannot hide a second, spurious name.
ROMAN = {f'Er liest Kapitel {s}.': (s,) for s in (
    'I', 'IV', 'V', 'IX', 'X', 'XII', 'XL', 'XC', 'CD', 'CM', 'MCMXCIX', 'MMMCMXCIX')}
ROMAN.update({
    'Er liest Band II.': ('II',),
    'Er liest Artikel IV.': ('IV',),
    'Er liest Kapitel IV und V.': ('IV', 'V'),
    'Er liest Kapitel XII bis XV.': ('XII', 'XV'),
    'Er sieht IV bis VII.': ('IV', 'VII'),
    'Er sieht von IV bis VII.': ('IV', 'VII'),
    'Zwischen IV und VII liegen drei Stufen.': ('IV', 'VII'),
    'Er liest Kapitel 4.': ('4',),
})
ABBREVIATIONS = {
    'Er arbeitet bei IV.': ('IV',),
    'Die IV zahlt.': ('IV',),
    'Er arbeitet bei MD.': ('MD',),
    'Er spricht mit IV und VII.': ('IV', 'VII'),
    'Zwischen IV und SAP liegt ein Haus.': ('IV', 'SAP'),
}
NON_NUMERALS = ['Er liest Kapitel ' + s + '.' for s in ('IIX', 'IC', 'IIII', 'VX', 'MMMM')]
SENTENCES = [*ROMAN, *ABBREVIATIONS, *NON_NUMERALS, *NAMES, *COMPLEX, *TITLES, *GENITIVE, *CONTROLS, *CODES, *NEGATIVE, *NO_GENITIVE]


def named_arguments(row):
    return dict(re.findall(r'named_rel"?<[^>]+> LBL: h\d+ CARG: "([^"]+)" ARG0: (x\d+)', row))


def check(rows):
    for text, readings in zip(SENTENCES, rows):
        if any('--NAME-SOURCE:' in r for r in readings):
            yield f'{text} Internal name provenance leaked into MRS.'
        if text in NON_NUMERALS:
            if any('card_rel' in r for r in readings):
                yield f'{text} Noncanonical Roman notation parsed as number.'
            continue
        if text in NEGATIVE:
            if readings:
                yield f'{text} Unexpected name or agreement.'
            continue
        if text in NO_GENITIVE:
            if any('n-mod-gen-name' in r or 'np-to-det ' in r for r in readings):
                yield f'{text} Unlicensed genitive.'
            continue
        if not readings:
            yield f'{text} Missing analysis.'
            continue
        if text in ROMAN or text in ABBREVIATIONS:
            for reading in readings:
                cards = set(re.findall(r'card_rel"?<[^>]+> LBL: h\d+ CARG: "([^"]+)"', reading))
                names = set(named_arguments(reading))
                expected = set(ROMAN.get(text) or ABBREVIATIONS[text])
                good, bad = (cards, names) if text in ROMAN else (names, cards)
                if not expected <= good or expected & bad:
                    yield f'{text} Unexpected numerals {cards} or names {names}.'
                    break
        if text in NAMES:
            name = NAMES[text]
            if not any(name in named_arguments(r) for r in readings):
                yield f'{text} Lost name {name}.'
            if name in NOVEL and not all('generic_initialism ' in r for r in readings):
                yield f'{text} Competing initialism analysis.'
            if name in ('IBM', 'SAP', 'BMW', 'IFA', 'CeBIT', 'BUND', 'VIA') and any(
                    'generic_initialism ' in r for r in readings):
                yield f'{text} Guessed an already licensed name.'
        if text in COMPLEX:
            first, last = COMPLEX[text]
            for r in readings:
                args = named_arguments(r)
                if (first not in args or last not in args or 'complex-ne ' not in r or
                        not re.search(r'"compound_rel"<[^>]*> LBL: h\d+ ARG1: ' +
                                      args[last] + r' ARG0: e\d+.*?ARG2: ' + args[first] + r'\b', r)):
                    yield f'{text} Broken link between name components.'
                    break
        if text in TITLES:
            if len(readings) != 1 or set(named_arguments(readings[0])) != {'Müller-Schmidt'}:
                yield f'{text} Title reinterpreted as name.'
        if text in GENITIVE:
            name, head = GENITIVE[text]
            if not any('n-mod-gen-name ' in r and 'px-poss_infl_rule ' in r and
                       linked(r, 'poss_rel', 'ARG1', head) and name in named_arguments(r) and
                       re.search(r'"poss_rel"<[^>]*> LBL:[^>]*?ARG2: ' + named_arguments(r)[name] + r'\b', r)
                       for r in readings):
                yield f'{text} Missing genitive attachment or reversed possession.'
        if text in CONTROLS and not any(CONTROLS[text] in r for r in readings):
            yield f'{text} Lost control {CONTROLS[text]}.'
        if text in CODES and not all('_' + CODES[text] + '_n_currency_rel' in r and
                                     not named_arguments(r) for r in readings):
            yield f'{text} Currency code misidentified as name.'
