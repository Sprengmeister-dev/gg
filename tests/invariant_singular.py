"""Feminine singular paradigms must not rely on generic fallback."""
from pathlib import Path
import re

LEXICON = (Path(__file__).resolve().parents[1] / 'lexicon.tdl').read_text(encoding='utf8')
NOUNS = re.findall(
    r'^([^\s]+) := [^\s]+ &\s*\[ MORPH.LIST.FIRST.STEM < ([^>]+) >,'
    r'\s+SYNSEM.LKEYS \[ [^\]]*KEYAGR c-s-f,[^\]]*KEYREL "([^"]+)",'
    r'[^\]]*MCLASS nclass-invariant-f-sg ', LEXICON, re.M)
assert len(NOUNS) == LEXICON.count('MCLASS nclass-invariant-f-sg ') == 70
ENTRIES = {'Er kennt die ' + ''.join(re.findall(r'"([^"]+)"', form)) + '.': (name, pred)
           for name, form, pred in NOUNS}
EXTRA = ['Die Milch ist gut.', 'Er trinkt Milch.', 'Er trinkt Milch und Wasser.',
         'Er hat 3 Liter Milch.', 'Er hat zwei Liter Milch.']
INVALID = ['Die Milch sind gut.', 'Er trinkt den Milch.', 'Er trinkt das Milch.']
SENTENCES = [*ENTRIES, *EXTRA, *INVALID]


def check(rows):
    for text, readings in zip(SENTENCES, rows):
        if text in INVALID:
            if readings:
                yield f'{text} Wrong gender or number.'
        elif text in ENTRIES:
            name, pred = ENTRIES[text]
            paths = [r for r in readings if f' {name} ' in r and f'"{pred}"' in r]
            if not paths:
                yield f'{text} Missing lexical entry {name}.'
            elif any('nx-umlaut_sg_infl_rule' in r or 'nx-c-s+nga-p_infl_rule' in r for r in paths):
                yield f'{text} Incorrect inflection class.'
        elif not readings or any('"_milch_n_rel"' not in r for r in readings):
            yield f'{text} Missing milk.'
