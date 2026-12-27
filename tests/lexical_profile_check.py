"""Smoke tests for post-filter categories. Run with an actual GG image."""
import argparse
from pathlib import Path
import sys

sys.path.insert(0, str(Path(__file__).resolve().parents[1] / 'scripts'))
from lexical_profile import compare, profile


def main():
    p = argparse.ArgumentParser(description=__doc__)
    p.add_argument('image', type=Path)
    p.add_argument('--ace', default='ace-lexical-profile')
    args = p.parse_args()
    lines = ['Der Radkranz fehlt.', 'Der Zwirbeldax schläft.', 'Ich rtsdq rtzqx.',
             'Die Kinder spielen im Garten.']
    data = list(profile(args.ace, args.image, lines))
    assert [stage for stage, _ in data] == ['filtered', 'filtered', 'lex', 'filtered'], data
    for i, status in [(0, 'match'), (1, 'only-name')]:
        words = lines[i][:-1].split()+['.']
        tags = [('DET', 'ART'), ('NOUN', 'NN'), ('VERB', 'VVFIN'), ('PUNCT', '$.')]
        row = {'text': lines[i], 'tokens': [
            [str(j), w, w, pos, tag, '_', '0', 'root']
            for j, (w, (pos, tag)) in enumerate(zip(words, tags), 1)]}
        assert [t[2] for t in compare(row, data[i][1])] == ['match', status, 'match']
        row['tokens'][2][4] = 'APPR'
        assert list(compare(row, data[i][1]))[-1][2] == 'category'
        assert list(compare(row, {}))[1][2] == 'uncovered'
        assert list(compare(row, {(0, lines[i].rindex(" ")): {'N'}})) == [[3, 'APPR', 'uncovered', []]]
    assert 'P' in data[3][1][19, 21]
    print('Lexical profile checks passed.')


if __name__ == '__main__':
    main()
