"""Unicode space separators, number grouping, and punctuation boundaries."""
from coord_root import SENTENCE_ROOTS

SPACES = ('\u00a0\u1680\u2000\u2001\u2002\u2003\u2004\u2005\u2006'
          '\u2007\u2008\u2009\u200a\u202f\u205f\u3000')
WORDS = ['Der' + sep + 'Mann schläft.' for sep in SPACES]
KEEP = [
    '\ufeffDer Mann schläft.', 'Die\u2005Kinder schlafen.', 'Er kennt die A\u202f13.',
    'Der Mann,\u2002der mich fragte, sah mich.', 'Die Kinder spielen im\u2009Garten.',
    'Die\u2007Frau\u202fschläft.', 'Die 10\u202f000 Kinder schlafen.',
]
BAD = [
    'Der\u200bMann schläft.', 'Der\u200dMann schläft.', 'Der\ufeffMann schläft.',
    'der\u2009Mann schläft.', 'Der\u2002Mann schlafen.', 'Der Mann\u2005schläft',
    'Der Mann\u202fder mich fragte, sah mich.',
]
SENTENCES = [*WORDS, *KEEP, *BAD]


def run(parse, ace, image):
    rows = parse(ace, image, SENTENCES, roots=SENTENCE_ROOTS, trees=True)
    for text, readings in zip(SENTENCES, rows):
        if bool(readings) != (text not in BAD):
            yield f'Check space or punctuation: {text!r}'
        if text in WORDS and not any('"_mann_n_rel"<4:8>' in r for r in readings):
            yield f'Incorrect noun boundary: {text!r}'
