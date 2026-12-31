"""Apply singular agreement only to bare, single-referent first names.

The GG lexicon supplies the independently stored human sense. The
dictionary component inventory disambiguates candidate first names from
other types of proper name. Never alter an explicitly plural paradigm.
"""
import argparse
from pathlib import Path
import re

ROOT = Path(__file__).resolve().parents[1]


def assign(text, names):
    entries = text.split('\n\n')
    count = 0
    for i, block in enumerate(entries):
        if not re.search(r' := (?:proper-noun-name|single-person-name)-le &', block):
            continue
        tag = re.search(r'KEYTAG "([^"]+)"', block)
        if (tag and (tag[1] in names or tag[1].title() in names) and 'KEYSORT human,' in block
                and re.search(r'KEYAGR c-[ns]-', block) and f'STEM < "{tag[1]}" >' in block):
            # Legacy input includes upper- and lower-case dictionary
            # keys. Preserve mixed-case spellings such as MacKenzie.
            if tag[1].isupper() or tag[1].islower():
                block = block.replace(f'"{tag[1]}"', f'"{tag[1].title()}"')
            entries[i] = block.replace(' := proper-noun-name-le &', ' := single-person-name-le &')
            count += 1
        elif ' := single-person-name-le &' in block:
            raise ValueError(f'Unexpected restricted entry {block.split(" :=")[0]}')
    return '\n\n'.join(entries), count


if __name__ == '__main__':
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('--write', action='store_true')
    args = parser.parse_args()
    mapping = (ROOT/'tmr/given-names.tdl').read_text(encoding='utf8')
    names = set(re.search(r'\(\?:([\w|]+)\)', mapping)[1].split('|'))
    # Independent given-name statistics also establish the role of
    # singular-only personal names missing from the dictionary list.
    from news_family_names import given_names
    names |= given_names()
    path = ROOT/'lexicon.tdl'
    source = path.read_text(encoding='utf8')
    result, count = assign(source, names)
    if not count:
        raise SystemExit('No first-name senses found')
    if args.write:
        path.write_text(result, encoding='utf8')
    elif result != source:
        raise SystemExit('Review missing first names with --write')
    print(count, 'bare first names')
