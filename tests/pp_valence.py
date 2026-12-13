"""Report potentially overlapping explicit PP slots in GG's native lexicon.

Review candidates manually. A shared syntactic frame may encode distinct senses.
"""
import argparse
from collections import defaultdict
from itertools import combinations
from pathlib import Path
import re

FILES = ('lexicon.tdl', 'quoted-lex.tdl', 'GG.main.new.tdl', 'GG.main.skip.tdl')


def source(path):
    text = path.read_text(encoding='utf8')
    return re.sub(r';[^\n]*', '', re.sub(r'#\|.*?\|#', '', text, flags=re.S))


def frames(directory):
    groups = defaultdict(list)
    for filename in FILES:
        entries = re.split(r'(?m)(?=^\S+\s*:=)', source(directory / filename))
        for entry in entries:
            if '-pform' not in entry:
                continue
            header = re.match(r'(\S+)\s*:=\s*(\S+)', entry)
            if not header:
                continue
            name, kind = header.groups()
            stem = re.search(r'\bSTEM\s*<\s*([^>]+?)\s*>', entry, re.I)
            particle = re.search(r'--VCOMPFORM\s+([\w-]+)', entry, re.I)
            for slot, form in re.findall(r'--(O?COMPFORM)\s+([\w-]+-pform)', entry, re.I):
                if not stem:
                    raise ValueError(f'Cannot determine stem for {name}')
                key = stem[1], kind, particle[1] if particle else '', slot
                groups[key].append((name, form))
    return groups


def overlaps(directory, groups):
    children = defaultdict(set)
    for child, rhs in re.findall(r'^([\w-]+-pform)\s*:=\s*([^.]+)\.',
                                 source(directory / 'sorts.tdl'), re.M):
        for parent in re.findall(r'[\w-]+-pform', rhs):
            children[parent].add(child)

    def descendants(form):
        return {form}.union(*(descendants(child) for child in children[form]))

    for entries in groups.values():
        for (a, left), (b, right) in combinations(entries, 2):
            shared = descendants(left) & descendants(right)
            if shared:
                yield a, b, ', '.join(sorted(shared))


if __name__ == '__main__':
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('directory', nargs='?', type=Path, default=Path(__file__).resolve().parents[1])
    root = parser.parse_args().directory
    groups = frames(root)
    matches = list(overlaps(root, groups))
    print(f'{sum(map(len, groups.values()))} PP slots, {len(matches)} candidate pairs')
    for match in matches:
        print(*match, sep='\t')
