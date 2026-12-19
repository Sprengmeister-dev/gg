"""Extract short UD sentences with a listed, apparently bare singular argument."""
import argparse
import csv
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]


def candidates(path, words):
    for group in path.read_text(encoding='utf8').split('\n\n'):
        rows = [line.split('\t') for line in group.splitlines()
                if line.split('\t')[0].isdigit()]
        if not rows or len(rows) > 15 or not any('VerbForm=Fin' in r[5] for r in rows):
            continue
        text = next((line[9:] for line in group.splitlines() if line.startswith('# text = ')), '')
        if not text.endswith(('.', '!', '?')):
            continue
        blocked = {r[6] for r in rows if r[7].split(':')[0] in
                   ('det', 'nmod', 'nummod', 'case', 'compound', 'conj', 'flat', 'appos')}
        if any(r[0] not in blocked and r[3] == 'NOUN' and 'Number=Sing' in r[5]
               and r[7] in ('nsubj', 'obj', 'iobj') and r[2].lower() in words for r in rows):
            yield text


if __name__ == '__main__':
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('corpora', type=Path, nargs='+')
    with (ROOT / 'scripts/abstracts.tsv').open(encoding='utf8') as src:
        words = {r['lemma'].lower() for r in csv.DictReader(src, delimiter='\t')}
    for file in parser.parse_args().corpora:
        for sentence in candidates(file, words):
            print(sentence)
