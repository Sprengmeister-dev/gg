"""Independent distributional diagnostics for articleless singulars.

Only the 2022 training archive is accepted. Counts are a review aid.
Predicted category or frequency never licenses an analysis at runtime.
"""
import argparse
from collections import Counter, defaultdict
import csv
from pathlib import Path
import re
import sys

from news_family_names import NEWS, training, verify


# An uninflected quantity expression such as viel contrasts with viele.
# A noun followed by a singular finite verb offers a different diagnostic.
# Count PPs separately since the preposition can license a bare noun.
NOUN = r'([A-ZÄÖÜ][a-zäöüß]{3,})(?![\w-])'
BOUNDARY = r'(?=$|[.,!?:;]| [a-zäöüß])'
QUANTITY = re.compile(r'(?<![\w-])([Vv]iel|[Ww]enig|[Gg]enug) ' + NOUN + BOUNDARY)
INITIAL = re.compile(r'^' + NOUN +
                     r' (ist|war|wird|bleibt|hat|macht|hilft|kann|muss|soll|darf|fehlt|gibt|kostet|bringt)\b')
OBLIQUE = re.compile(r'(?<![\w-])([Mm]it|[Ff]ür|[Oo]hne|[Gg]egen|[Aa]us|[Bb]ei|[Vv]on|'
                      r'[Dd]urch|[Uu]nter|[Ww]egen|[Tt]rotz|[Vv]or|[Nn]ach|[Ii]n|[Aa]uf) ' + NOUN + BOUNDARY)
OBJECT = re.compile(r'(?<![\w-])(braucht|zeigt|fordert|verlangt|gibt|schafft|findet|bietet|bekommt|'
                    r'erfordert|bedeutet|sucht|leistet|erzeugt|hat|haben) ' + NOUN + BOUNDARY)


def observe(texts):
    counts = defaultdict(lambda: defaultdict(Counter))
    seen = set()
    for text in texts:
        # Do not count repeated agency copy twice.
        if text in seen:
            continue
        seen.add(text)
        for key, pattern in (('q', QUANTITY), ('subj', INITIAL), ('obj', OBJECT), ('pp', OBLIQUE)):
            for a, b in set(pattern.findall(text)):
                noun, context = (a, b) if key == 'subj' else (b, a)
                counts[noun][key][context.lower()] += 1
    return counts


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('archive', type=Path)
    args = parser.parse_args()
    verify(args.archive, NEWS)
    counts = observe(training(args.archive))
    out = csv.writer(sys.stdout, delimiter='\t', lineterminator='\n')
    out.writerow(('noun', 'quantity', 'initial', 'object', 'prepositions', 'verbs', 'contexts'))
    for noun, row in sorted(counts.items()):
        out.writerow((noun, *(sum(row[key].values()) for key in ('q','subj','obj')),
                      len(row['pp']), len(set(row['subj']) | set(row['obj'])),
                      ' '.join(f'{key}:{word}:{n}' for key in ('q','subj','obj','pp')
                               for word, n in sorted(row[key].items()))))


if __name__ == '__main__':
    main()
