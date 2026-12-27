"""Cross-check the hand-written GG examples against both German dictionaries.

Use the German slice of the English Wiktionary in Kaikki JSONL format
and the local German Wiktionary extract prepared by wiktionary.py.
The check concerns surface forms. Valence and readings are reviewed separately.
"""
import argparse
from collections import defaultdict
import gzip
import json
from pathlib import Path
import re

ROOT = Path(__file__).resolve().parents[1]


def reviewed():
    supplement = (ROOT / 'supplement.tdl').read_text(encoding='utf8')
    names = set(re.findall(r'^frame-([^ ]+) :=', supplement, re.M))
    items = {}
    for line in (ROOT / 'tests/news_verbs.tsv').read_text(encoding='utf8').splitlines():
        pred, present, past, perfect, *_ = line.split('\t')
        verb, frame = pred[1:-4].split('_v_')
        if verb.replace('+', '-') not in names:
            continue
        particle, _, base = verb.rpartition('+')
        word = particle + base
        aux = frame.rsplit('-', 1)[-1]
        before, _, after = perfect.rstrip('.').partition(' ist ' if aux == 'sein' else ' hat ')
        if not after or not all(s.startswith(before + ' ') for s in (present, past)):
            raise ValueError(line)
        finite = [s[len(before)+1:].split()[0].rstrip('.') for s in (present, past)]
        items[word] = (finite[0], finite[1], after.split()[-1], particle, aux)
    if not items or len(items) != len(names):
        raise ValueError('Check reviewed verbs and example IDs')
    return items


def check(source, german, entries):
    aux = defaultdict(set)
    with german.open(encoding='utf8') as rows:
        for line in rows:
            w, pos, tags, forms, *_ = json.loads(line)
            if w in entries and pos == 'verb':
                aux[w].update(value for value, features, _ in forms if 'auxiliary' in features)
    matched = set()
    with gzip.open(source, 'rt', encoding='utf8') as rows:
        for line in rows:
            record = json.loads(line)
            word = record['word']
            if word not in entries or record['pos'] != 'verb':
                continue
            pres, past, part, particle, auxiliary = entries[word]
            suffix = ' ' + particle if particle else ''
            forms = defaultdict(set)
            for f in record.get('forms', []):
                forms[frozenset(f.get('tags', []))].add(f['form'])
            if (pres + suffix in forms[frozenset(('present', 'third-person', 'singular'))]
                    and past + suffix in forms[frozenset(('past',))]
                    and part in forms[frozenset(('participle', 'past'))]
                    and auxiliary in aux[word] | forms[frozenset(('auxiliary',))]):
                matched.add(word)
    return sorted(set(entries) - matched)


if __name__ == '__main__':
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('source', type=Path)
    parser.add_argument('german', type=Path)
    args = parser.parse_args()
    entries = reviewed()
    missing = check(args.source, args.german, entries)
    print(f'Matched {len(entries)-len(missing)} of {len(entries)} reviewed paradigms.')
    if missing:
        raise SystemExit('Review required for ' + ', '.join(missing))
