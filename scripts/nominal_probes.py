"""Probe inflected UD noun forms in fixed definite frames, including controls."""
import argparse
import csv
from pathlib import Path
import re
from lexical_coverage import measure


def probe(row):
    word, features = row[1], row[5]
    if row[3] != 'NOUN' or not re.fullmatch(r'[A-ZÄÖÜ][\w-]+', word):
        return None
    plural = 'Number=Plur' in features
    if not plural and 'Number=Sing' not in features:
        return None
    genders = ('Masc', 'Fem', 'Neut')
    column = 3 if plural else next((i for i, g in enumerate(genders)
                                    if 'Gender=' + g in features), None)
    if column is None:
        return None
    frames = [
        ('Nom', 'Der Die Das Die', '{} {} ' + ('sind' if plural else 'ist') + ' wichtig.'),
        ('Acc', 'den die das die', 'Er kennt {} {}.'),
        ('Dat', 'dem der dem den', 'Er spricht mit {} {}.'),
        ('Gen', 'des der des der', 'Er kennt den Namen {} {}.'),
    ]
    for case, articles, frame in frames:
        if 'Case=' + case in features:
            return frame.format(articles.split()[column], word)
    return None


def jobs(paths, ids):
    seen = set()
    for path in paths:
        for block in path.read_text(encoding='utf8').split('\n\n'):
            key = re.search(r'^# sent_id = (.+)$', block, re.M)
            if not key or key[1] not in ids:
                continue
            for line in block.splitlines():
                row = line.split('\t')
                if row[0].isdigit():
                    text = probe(row)
                    if text and text not in seen:
                        seen.add(text)
                        yield key[1] + '/' + row[0], text


if __name__ == '__main__':
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('image', type=Path)
    parser.add_argument('paths', nargs='+', type=Path)
    parser.add_argument('--ace', default='ace')
    parser.set_defaults(workers=2, timeout=6, memory=600)
    args = parser.parse_args()
    table = Path(__file__).resolve().parents[1] / 'docs/nominal-heads.tsv'
    with table.open(encoding='utf8') as src:
        ids = {r['id'] for r in csv.DictReader(src, delimiter='\t')
               if r['gg1334'] in ('ok', 'zero')}
    for result in measure(args, list(jobs(args.paths, ids))):
        print(result['id'], result['status'], sep='\t')
