"""Test nominal predicates, not just the availability of a name reading."""
from coord_root import SENTENCE_ROOTS

EXPECTED, EXCLUDED = {}, {}


def expect(group, sentence, lemma):
    group.setdefault(sentence, set()).add('_'+lemma.lower()+'_n_rel')


for prefix in ['', 'Linien', 'Reise', 'Shuttle', 'Hotel', 'Pendel', 'Transfer', 'Flughafen']:
    w = (prefix+'bus').capitalize()
    for t in [f'Der {w} kommt.', f'Die {w}se kommen.', f'Er hilft den {w}sen.',
              f'Der Preis des {w}ses ist hoch.']:
        expect(EXPECTED, t, w)
    for t in [f'Die {w}e kommen.', f'Die {w}sen kommen.', f'Er hilft den {w}en.',
              f'Er hilft den {w}se.', f'Der Preis des {w}es ist hoch.']:
        expect(EXCLUDED, t, w)

for w in ['Gremium', 'Kriterium', 'Podium', 'Präsidium', 'Konsortium', 'Gymnasium',
          'Ministerium', 'Finanzministerium', 'Museum', 'Zentrum', 'Studium',
          'Stadium', 'Stadion', 'Datum', 'Forum', 'Album']:
    plural = w[:-2] + 'en'
    for t in [f'Das {w} ist wichtig.', f'Die {plural} sind wichtig.',
              f'Er kennt die {plural}.', f'Der Preis des {w}s ist hoch.']:
        expect(EXPECTED, t, w)
    for t in [f'Die {w}en sind wichtig.', f'Die {plural} ist wichtig.',
              f'Die {w} sind wichtig.']:
        expect(EXCLUDED, t, w)

expect(EXPECTED, 'Die Utensilien sind wichtig.', 'Utensil')
expect(EXCLUDED, 'Die Utensile sind wichtig.', 'Utensil')
expect(EXPECTED, 'Er kommt mit dem Busse.', 'Bus')
SENTENCES = [*EXPECTED, *EXCLUDED]


def run(parse, ace, image):
    for t, rs in zip(SENTENCES, parse(ace, image, SENTENCES, roots=SENTENCE_ROOTS, trees=True)):
        for pred in EXPECTED.get(t, set()) | EXCLUDED.get(t, set()):
            if any(f'"{pred}"' in r for r in rs) != (pred in EXPECTED.get(t, set())):
                yield f'{t} Check {pred}.'
