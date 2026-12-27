"""Check regular number correspondences inside GG's strong past tables."""
from pathlib import Path
import re
from collections import defaultdict


def check():
    source = (Path(__file__).resolve().parents[1] / 'irr-spelling-verb-inflr.tdl').read_text()
    forms = defaultdict(lambda: defaultdict(set))
    for mood, number, suffixes in re.findall(
            r'^VX-PAST-(?:(IND|CONJ)-)?(SG|PL)-1-3-irr_infl_rule\s*:=\s*%suffix ([^\n]+)',
            re.sub(r'#\|.*?\|#', '', source, flags=re.S), re.M):
        for stem, form in re.findall(r'\((\w+) (\w+)\)', suffixes):
            for m in ([mood] if mood else ['IND', 'CONJ']):
                forms[m, number][stem].add(form)
    for mood in ['IND', 'CONJ']:
        sg, pl = forms[mood, 'SG'], forms[mood, 'PL']
        if not sg or not pl:
            yield f'Past table missing for {mood}.'
        for stem, values in sg.items():
            for form in sorted(values):
                expected = form + ('n' if form.endswith('e') else 'en')
                if expected not in pl.get(stem, set()):
                    yield f'{mood} {stem}: {form} lacks plural {expected}.'


if __name__ == '__main__':
    errors = list(check())
    if errors:
        raise SystemExit('\n'.join(errors))
    print('Strong past singular/plural correspondences passed.')
