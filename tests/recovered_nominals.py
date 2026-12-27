"""Exercise every recovered noun as a noun, including syncretic forms."""
from collections import defaultdict
from pathlib import Path
import sys

from coord_root import SENTENCE_ROOTS

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT))
from scripts.orthographic_nouns import NOUNS


def inventory():
    predicates = defaultdict(set)
    forms = {}
    with (ROOT / 'wiktionary-senses.tsv').open(encoding='utf8') as senses:
        for line in senses:
            pred, _, tail = line.partition('\t')
            lemma = tail.split('\t', 1)[0]
            if lemma in NOUNS and pred.endswith('_n_rel'):
                predicates[lemma].add(pred)
    with (ROOT / 'wiktionary.tab').open(encoding='utf8') as table:
        for line in table:
            parts = line.split()
            if len(parts) != 3:
                continue
            form, rule, stem = parts
            word = stem.split('~')[0].capitalize()
            if word in NOUNS and rule.startswith('nx-dict-') and rule.endswith('-p'):
                if rule.split('-')[2] == 'c' or 'n' in rule.split('-')[2]:
                    forms.setdefault(word, form.capitalize())
    for word, (gender, number, kind) in NOUNS.items():
        if not predicates[word]:
            raise ValueError(f'Missing predicate for {word}')
        article = dict(f='Die', m='Der', n='Das')[gender]
        wrong = 'Die' if gender != 'f' else 'Das'
        yield f'{article} {word} fehlt.', predicates[word], True
        yield f'{wrong} {word} fehlt.', predicates[word], False
        if number == 'both':
            yield f'Die {forms[word]} fehlen.', predicates[word], True
        else:
            yield f'Die {word} fehlen.', predicates[word], False


CASES = list(inventory())
SENTENCES = [s for s, _, _ in CASES]


def run(parse, ace, image):
    rows = parse(ace, image, SENTENCES, roots=SENTENCE_ROOTS)
    for (text, predicates, expected), readings in zip(CASES, rows):
        found = any(p in reading for p in predicates for reading in readings)
        if found != expected:
            yield f'{"Missing" if expected else "Unexpected"} nominal reading: {text}'
