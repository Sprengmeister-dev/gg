"""A name and its dependent genitive have separate possessive marking."""
from coord_root import SENTENCE_ROOTS
from news_combinations import person

FAMILIES = {f'Peter Schmidt-{last} schläft.': 'Schmidt-' + last
            for last in ('Müller', 'Bäcker', 'Hammer')}
BAD = ['Peter der Stadt Buch ist alt.', 'Peter des Mannes Buch ist alt.',
       'Peter der Stadt Haus ist groß.', 'Die Häuser Männer sind schön.',
       'Der Besuch zwei Kinder ist wichtig.', 'Der Besuch Kinder ist wichtig.',
       'Der Besuch Kinder aus Berlin ist wichtig.', 'Der Besuch zwei Kinder aus Frankfurt ist wichtig.', 'Er ist einer Männer.']
GOOD = ['Peters Buch ist alt.', 'Die Häuser Peters sind schön.',
        'Das Buch des Lehrers ist gut.', 'Die Ankunft neuer Wettbewerber ist wichtig.',
        'Die Meinung Studierender ist wichtig.', 'Die Hilfe der Verletzten ist wichtig.',
        'Das Berlin der Zukunft ist schön.', 'Das Berlin der zwanziger Jahre ist schön.',
        'Das Haus des Bruders des Mannes ist schön.', 'Der Sohn der Schwester meines Vaters schläft.',
        'Die Freunde meiner Kinder kommen.', 'Der Mann kennt Kinder.',
        'Er ist einer der Männer.', 'Er kennt zwei der Männer.', 'Die Hälfte aller Kinder kommt.']
GOOD.extend(f'Der Besuch {det} Kinder ist wichtig.' for det in
            ('kleiner', 'der', 'vieler', 'aller', 'dreier', 'zweier'))
# An uninflected numeral is transparent to case marking on another word.
GOOD.extend(['Der Kauf je zweier Computer ist teuer.', 'Der Kauf 512 alter Computer ist teuer.',
             'Der Preis der 512 Bit ist hoch.', 'Der Preis fünf alter Bücher ist hoch.',
             'Der Vater vier kleiner Kinder schläft.', 'Die Mutter 15 kleiner Kinder schläft.',
             'Die Mutter der 15 Kinder schläft.', 'Er kennt die Mutter von vier Kindern.'])
# Je can head a rate PP here. Exclude only the false genitive parse.
RATES = ['Der Preis je zwei Computer ist hoch.', 'Der Preis je 512 Computer ist hoch.']
BAD.extend(['Der Kauf 512 Computer ist teuer.', 'Der Preis fünf Bücher ist hoch.',
            'Der Vater vier Kinder schläft.', 'Die Mutter 15 Kinder schläft.',
            'Drei Sekunden 512 Bit sind erforderlich.'])
SHARED = ['Die Zahl der Männer und Frauen ist groß.', 'Die Zahl der Kinder und Frauen ist groß.',
          'Die Zahl der Männer, Frauen und Kinder ist groß.',
          'Die Zahl der Männer und der Frauen ist groß.',
          'Die Zahl der beiden Jungen und Mädchen ist groß.',
          'Die Zahl der fünf Männer und sechs Frauen ist groß.']
BAD.extend(['Die Zahl Männer und Frauen ist groß.', 'Die Zahl fünf Männer und Frauen ist groß.',
            'Die Zahl Männer und der Frauen ist groß.'])
SENTENCES = [*FAMILIES, *BAD, *GOOD, *RATES, *SHARED]


def run(parse, ace, image):
    rows = parse(ace, image, SENTENCES, trees=True, roots=SENTENCE_ROOTS)
    for text, rs in zip(SENTENCES, rows):
        if text in FAMILIES:
            if not rs or not all(person(r, 'Peter', FAMILIES[text]) and 'poss_rel' not in r for r in rs):
                yield f'{text} Missing family name or false possessive.'
        elif text in BAD:
            if rs:
                yield f'{text} Genitive without a visible exponent.'
        elif not rs:
            yield f'{text} Lost valid control.'
        elif text in SHARED and not any(' n-mod-gen-np ' in r and
                                         (' coord ' in r or ' plural-article-attributive ' in r)
                                         for r in rs):
            yield f'{text} Missing coordinated genitive.'
        elif text in RATES and any('je-counted-denominator ' not in r or 'n-mod-gen-np ' in r for r in rs):
            yield f'{text} Distributed numeral misidentified as a genitive.'
        elif text.startswith(('Peters ', 'Die Häuser Peters')) and not any('poss_rel' in r for r in rs):
            yield f'{text} Missing possessor.'
