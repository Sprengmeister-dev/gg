"""Keep productive hyphenated nouns intact, preserving stored token sequences."""
from pathlib import Path
import re

ROOT = Path(__file__).resolve().parents[1]
PREFIXES = (ROOT / 'scripts/hyphen-prefixes.txt').read_text().splitlines()
SPLIT = ROOT / 'tmr/split.tdl'


def pattern():
    # Lexicalized sequences must still reach multi-token lexicon lookup.
    left = {w.lower(): w for w in PREFIXES}
    protected = set()
    for file in ('lexicon', 'supplement', 'wiktionary'):
        data = (ROOT / (file + '.tdl')).read_text(encoding='utf8')
        for parts in re.findall(r'STEM < ((?:"[\w-]+-", )+"\w+") >', data):
            word = ''.join(re.findall(r'"([^"]+)"', parts))
            prefix, head = word.rsplit('-', 1)
            if prefix.lower() in left:
                protected.add(left[prefix.lower()] + '-' + head[0].upper() + head[1:])
    # Time nouns select time_rel, incompatible with the lexical
    # compound rule's reg-nom-rel. Keep the older syntactic path.
    lexicon = (ROOT / 'lexicon.tdl').read_text()
    # Both types project time-mass-noun-lex. A sort restriction may
    # intervene before MORPH, so search only within the same entry.
    times = re.findall(
        r':= (?:time-mass-noun-le|temporal-mass-le) &(?:(?!\n\s*\n|:=).)*?'
        r'MORPH\.LIST\.FIRST\.STEM < "(\w+)" >', lexicon, re.S)
    special = '|'.join(sorted(set(times)))
    # ACE delimits regexes with ^ and $, hence the internal boundary assertion.
    exceptions = '|'.join(sorted(protected))
    prefixes = '|'.join(PREFIXES)
    return (f'^(?!(?!(?:{exceptions}))(?:{prefixes})-(?!(?:{special})(?![[:alpha:]]))[A-ZÄÖÜ][[:alpha:]]+'
            '(?![[:alnum:]-]))(.+)[–-]([[:alnum:]]+-?)$')


if __name__ == '__main__':
    text = SPLIT.read_text()
    before, after = text.split('alphabetic_hyphen_tmr :=', 1)
    SPLIT.write_text(before + 'alphabetic_hyphen_tmr :=' +
                     re.sub(r'\+FORM \^.*?\$,', '+FORM ' + pattern() + ',', after, count=1))
