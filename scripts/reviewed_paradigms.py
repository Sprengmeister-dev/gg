"""Validate reviewed noun senses and recover their attested case paradigms."""

import argparse
import csv
from pathlib import Path
import re

from wiktionary import BLOCKED, GENDERS, ROOT, SHA, entries, noun_forms

TABLE = ROOT / 'scripts/reviewed_paradigms.tsv'
FORMS = ROOT / 'reviewed-nouns.tab'


def selected():
    with TABLE.open(encoding='utf8') as f:
        rows = list(csv.DictReader(f, delimiter='\t'))
    out = {r['word']: r for r in rows}
    if len(out) != len(rows) or not rows:
        raise ValueError('Missing or repeated entries')
    return out


def paradigms(data, decisions):
    found = {}
    for word, pos, tags, forms, senses, _ in data:
        if word not in decisions or pos != 'noun' or set(tags) & BLOCKED:
            continue
        record = decisions[word]
        if {GENDERS[t] for t in tags if t in GENDERS} != {record['gender']}:
            raise ValueError(f'Gender mismatch for {word}')
        number, forms = noun_forms(word, forms)
        if not number:
            continue
        # Homographs have distinct inflections. This entry denotes a
        # celebrity, not an eye condition or a bird.
        if word == 'Star' and ('stars', 'nx-dict-c-p', 'star') not in forms:
            continue
        # The historical variant is not the modern fortress paradigm.
        if word == 'Burg':
            forms = {f for f in forms if not f[0].startswith('bürg')}
        if word in found:
            raise ValueError(f'Multiple paradigms for {word}')
        found[word] = (number, forms)
    if found.keys() != decisions.keys():
        raise ValueError(f'Unresolved entries {decisions.keys() - found.keys()}')
    return found


def render(found):
    header = ('; German Wiktionary contributors via Kaikki/Wiktextract, CC BY-SA 4.0\n'
              '; https://creativecommons.org/licenses/by-sa/4.0/\n'
              '; Selected and converted by scripts/reviewed_paradigms.py.\n'
              f'; Source SHA256 {SHA}\n')
    return header + ''.join(' '.join(row)+'\n' for row in sorted(
        {f for _, forms in found.values() for f in forms}))


def apply(text, found, decisions):
    blocks = text.split('\n\n')
    seen = set()
    for i, block in enumerate(blocks):
        m = re.search(r'MORPH.LIST.FIRST.STEM < "([^"]+)" >', block)
        if not m or m[1].capitalize() not in decisions:
            continue
        word = m[1].capitalize()
        rec = decisions[word]
        if f'KEYREL "{rec["predicate"]}"' not in block:
            continue
        if rec['previous'] == 'g' and 'MCLASS ' not in block:
            # A missing class licensed every compatible inflection.
            # Only supply it to the reviewed simple noun entry.
            if ' := count-noun-le &' not in block or 'KEYAGR c-n-g,' not in block:
                raise ValueError(f'Check underspecified entry for {word}')
            block = re.sub(r' (\],\n   TOKENS[.])', ',\n                    MCLASS nclass-dict '+r'\1', block)
        if word in seen or not re.search(r'MCLASS nclass-[\w_+-]+ ', block):
            raise ValueError(f'Check existing paradigm for {word}')
        number = {'sg': 's', 'both': 'n'}[found[word][0]]
        new_agr = 'c-' + number + '-' + rec['gender']
        block, n = re.subn(f'KEYAGR (?:c-[sn]-{rec["previous"]}|{new_agr}),',
                           'KEYAGR '+new_agr+',', block)
        if n != 1:
            raise ValueError(f'Check agreement for {word}')
        # ACE matches table stems exactly. Capitalization is checked on
        # the token by strict_case_dict_noun_lfr.
        block = block.replace(f'STEM < "{m[1]}" >', f'STEM < "{word.lower()}" >')
        blocks[i] = re.sub(r'MCLASS nclass-[\w_+-]+ ', 'MCLASS nclass-dict ', block)
        seen.add(word)
    if seen != decisions.keys():
        raise ValueError(f'Missing lexical entries {decisions.keys() - seen}')
    return '\n\n'.join(blocks)


if __name__ == '__main__':
    p = argparse.ArgumentParser(description=__doc__)
    p.add_argument('--write', action='store_true')
    args = p.parse_args()
    reviewed = selected()
    found = paradigms(entries(), reviewed)
    lexicon = ROOT / 'lexicon.tdl'
    result = apply(lexicon.read_text(encoding='utf8'), found, reviewed)
    table = render(found)
    if args.write:
        lexicon.write_text(result, encoding='utf8')
        FORMS.write_text(table, encoding='utf8')
    if result != lexicon.read_text(encoding='utf8') or table != FORMS.read_text(encoding='utf8'):
        p.error('Review differences before regenerating with --write')
    print(len(found), 'reviewed paradigms')
