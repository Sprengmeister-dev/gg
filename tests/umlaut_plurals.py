"""Case and number after stem alternation, including zero plurals."""
from coord_root import SENTENCE_ROOTS

# Singular, nominative plural and dative plural. Test attested spellings
# independently of the ACE suffix table.
FORMS = {
    'Graben': ('Gräben', 'Gräben'), 'Schnabel': ('Schnäbel', 'Schnäbeln'),
    'Schwager': ('Schwäger', 'Schwägern'), 'Sattel': ('Sättel', 'Sätteln'),
    'Kloster': ('Klöster', 'Klöstern'), 'Busch': ('Büsche', 'Büschen'),
    'Draht': ('Drähte', 'Drähten'), 'Frosch': ('Frösche', 'Fröschen'),
    'Gans': ('Gänse', 'Gänsen'), 'Hals': ('Hälse', 'Hälsen'),
    'Kalb': ('Kälber', 'Kälbern'), 'Korn': ('Körner', 'Körnern'),
    'Magd': ('Mägde', 'Mägden'), 'Sarg': ('Särge', 'Särgen'),
    'Schnaps': ('Schnäpse', 'Schnäpsen'), 'Storch': ('Störche', 'Störchen'),
    'Absturz': ('Abstürze', 'Abstürzen'), 'Volk': ('Völker', 'Völkern'),
    'Wams': ('Wämser', 'Wämsern'), 'Wurst': ('Würste', 'Würsten'),
    'Rehkalb': ('Rehkälber', 'Rehkälbern'), 'Bratwurst': ('Bratwürste', 'Bratwürsten'),
}
FORMS_BY_TEXT = {text: lemma for lemma, (pl, dat) in FORMS.items()
                 for text in (f'Die {pl} fehlen.', f'Er spricht von den {dat}.')}
CONTROL = ['Der Graben ist tief.', 'Die Gräben sind tief.', 'Er lebt in Gräben.',
           'Er steht in den Gräben.', 'Er kennt den Schwager.', 'Die Gabeln fehlen.',
           'Die Kabel fehlen.', 'Die Wagen fehlen.', 'Die Raben fehlen.']
# Unknown spellings may have an independent generic name analysis under
# a definite article. Quantified NPs give a stricter negative control.
NAME_ONLY = ['Die Gräbenn fehlen.', 'Er spricht von den Gräbenn.',
             'Die Gäbeln fehlen.', 'Die Käbel fehlen.', 'Die Räben fehlen.']
BAD = ['Zwei Gräbenn fehlen.', 'Er kennt zwei Gräbenn.', 'Die Klöstern fehlen.',
       'Die Schnäbeln fehlen.', 'Er spricht von den Schnäbel.', 'Die Völkern fehlen.',
       'Die Kälbern fehlen.', 'Die Fröschen fehlen.', 'Die Würsten fehlen.',
       'Zwei Gäbeln fehlen.', 'Zwei Käbel fehlen.', 'Zwei Räben fehlen.']
# The sense of the head determines the plural. A whole-word analysis
# of Datenbank must survive the competing productive Daten + Bank.
SENSES = {
    'Banken': 'bank_finance', 'Bänke': 'bank', 'Datenbanken': 'datenbank',
    'Zentralbanken': 'zentralbank', 'Hypothekenbanken': 'hypothekenbank',
    'Investitionsbanken': 'investitionsbank', 'Volksbanken': 'volksbank',
    'Schulbänke': 'schulbank', 'Werkbänke': 'werkbank', 'Anklagebänke': 'anklagebank',
}
BANKS = {f'Die {word} fehlen.': f'_{pred}_n_rel' for word, pred in SENSES.items()}
BAD.extend(f'Zwei {base}bänke fehlen.' for base in
           ('Zentral', 'Hypotheken', 'Investitions', 'Volks', 'Daten'))
SENTENCES = [*FORMS_BY_TEXT, *CONTROL, *BAD, *NAME_ONLY, *BANKS]


def run(parse, ace, image):
    batch = parse(ace, image, SENTENCES, roots=SENTENCE_ROOTS, trees=True)
    for text, rs in zip(SENTENCES, batch):
        if text in NAME_ONLY:
            if any(' generic_name ' not in row or ' nx-umlaut_infl_rule ' in row for row in rs):
                yield f'Invalid umlaut as a common noun: {text}'
        elif text in BAD:
            if rs:
                yield f'Incorrect plural: {text}'
        elif not rs:
            yield f'Missing noun: {text}'
        elif text in BANKS:
            if not all(BANKS[text] in r and 'compound_rel' not in r for r in rs):
                yield f'Sense or lexical priority: {text}'
        elif text in FORMS_BY_TEXT:
            if not any(' nx-umlaut_infl_rule ' in r and 'named_rel' not in r for r in rs):
                yield f'Expected the common noun with umlaut: {text}'
        elif text == 'Er lebt in Gräben.' and not any('named_rel' in r for r in rs):
            yield f'Lost homonymous place name: {text}'
