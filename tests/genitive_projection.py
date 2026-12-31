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
SENTENCES = [*FAMILIES, *BAD, *GOOD]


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
        elif text.startswith(('Peters ', 'Die Häuser Peters')) and not any('poss_rel' in r for r in rs):
            yield f'{text} Missing possessor.'
