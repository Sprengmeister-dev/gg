"""Build a bound given-name inventory from Berlin's aggregate counts."""
import argparse
from collections import Counter
import json
from pathlib import Path
import re

ROOT = Path(__file__).resolve().parents[1]
REV = '34ce79c5eccb7bc1f24087a7a3edb1a100bf39e4'


def totals(table):
    if isinstance(table, int):
        return table
    return sum(map(totals, table.values()))


def inventory(folder):
    total, years = Counter(), Counter()
    for year in range(2012, 2024):
        data = json.loads((folder / f'berlin{year}.json').read_text())
        counts = Counter()
        for district in [*data['common_names'].values(), data['rare_names']]:
            for word, values in district.items():
                if re.fullmatch('[A-ZÄÖÜ][a-zäöüß]{2,}', word):
                    counts[word] += totals(values)
        total.update(counts)
        years.update(counts.keys())
    return sorted(word for word in total if total[word] >= 10 and years[word] >= 3)


def render(names):
    if not names:
        raise ValueError('No registered names')
    return f''';;; Berlin Open Data, Landesamt für Bürger- und Ordnungsangelegenheiten
;;; https://github.com/berlin/haeufige-vornamen-berlin/tree/{REV}
;;; 2012–2023, CC BY 3.0 DE https://creativecommons.org/licenses/by/3.0/de/
;;; Aggregated, filtered and converted by scripts/registered_names.py.
;;; Only in front of a prospective surname. Keep all ordinary arcs.
registered_given_tmr := {render_rule(names)}'''


def render_rule(names):
    if not names:
        raise ValueError('Empty set of given names')
    return f'''token_mapping_rule &
[ +CONTEXT < [ +FORM ^({'|'.join(names)})$,
               +CLASS non_ne, +ID #id, +FROM #f, +TO #t, +PRED #p ],
             [ +FORM ^[[:upper:]][[:lower:]]+$ ] >,
  +OUTPUT < [ +FORM "${{C1:+FORM:1}}", +TRAIT generic_trait, +CLASS registered_given_ne,
              +ID #id, +FROM #f, +TO #t, +PRED #p,
              +CARG "${{C1:+FORM:1}}", +TNT null_tnt, +STAG null_tnt ] >,
  +POSITION "C1<C2, O1@C1" ].
'''


if __name__ == '__main__':
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('folder', type=Path)
    parser.add_argument('--write', action='store_true')
    args = parser.parse_args()
    path = ROOT / 'tmr' / 'registered-names.tdl'
    names = inventory(args.folder)
    result = render(names)
    if args.write:
        path.write_text(result)
    if path.read_text() != result:
        parser.error('Regenerate with --write')
    print(len(names), 'registered names')
