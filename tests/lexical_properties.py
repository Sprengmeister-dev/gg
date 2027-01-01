"""Check shared inflectional classes and the intended property in the MRS."""
import argparse
from pathlib import Path
import sys

sys.path.insert(0, str(Path(__file__).resolve().parents[1]))
from scripts import property_adjectives as props

ROOTS = ('utterance-v-scnd', 'utterance-turn-seq', 'utterance-coord')
GOOD = {
    'Das Ergebnis ist respektabel.': 'respektabel',
    'Das Haus ist grundsolide.': 'grundsolide',
    'Sie ist wohlauf.': 'wohlauf',
    'Das Essen ist appetitlich.': 'appetitlich',
    'Die Frau ist nicht identifizierbar.': 'identifizierbar',
    'Die Entscheidung ist rechtens.': 'rechtens',
    'Der Hund ist handzahm.': 'handzahm',
    'Die Maschine ist höhenverstellbar.': 'höhenverstellbar',
    'Das Auto ist wiederverwendbar.': 'wiederverwendbar',
    'Sie ist beeindruckend.': 'beeindruckend',
    'Der Mann ist zugänglich.': 'zugänglich',
    'Die demografische Entwicklung ist wichtig.': 'demografisch',
    'Die smarte Uhr ist teuer.': 'smart',
    'Ein schüchterner Mann schläft.': 'schüchtern',
    'Sie ist schüchtern.': 'schüchtern',
    'Sie ist topfit.': 'topfit',
    'Die Stadt ist fahrradfreundlich.': 'fahrradfreundlich',
    'Der Lehrer hilft dem betrunkenen Mann.': 'betrunken',
    'Er findet den betrunkenen Mann.': 'betrunken',
    'Ein alter Mann ist betrunken.': 'betrunken',
    'Die kantonale Verwaltung arbeitet.': 'kantonal',
    'Die geochemische Analyse ist teuer.': 'geochemisch',
    'Das Resultat ist irreführend.': 'irreführend',
    'Eine flexible Lösung ist zukunftssicher.': 'zukunftssicher',
    'Das Haus ist überteuerter als der Wagen.': 'überteuert',
    'Das überteuertste Haus steht dort.': 'überteuert',
}
BAD = [
    'Die Frau sind wohlauf.', 'Der wohlaufe Mann schläft.', 'Der rechtens Mann schläft.',
    'Das Haus ist grundsoliden.', 'Die Frau ist identifizierbaren.',
    'Eine demografischen Entwicklung ist wichtig.', 'Der betrunkenen Mann schläft.',
    'Der betrunkene Mann schlafen.', 'Die schwerbehinderten Frau schläft.',
    'Er hilft den betrunkenen Mann.', 'Ein schuleigenen Buch fehlt.',
    'Das Gerät ist fehleranfälligste.', 'Die Frau ist schüchternste.',
    'Der betrunkener Mann schläft.', 'Die geochemisch Analyse ist teuer.',
    'Der Demografische Wandel ist wichtig.',
]
SENTENCES = [*GOOD, *BAD]


def run(parse, ace, image):
    items = props.inventory(props.TABLE.read_text(encoding='utf8').splitlines())
    if props.OUTPUT.read_text(encoding='utf8') != '\n'.join(props.generate(items))+'\n':
        yield 'Regenerate property-adjectives.tdl'
    for sentence, rows in zip(SENTENCES, parse(ace, image, SENTENCES, roots=ROOTS)):
        if sentence in BAD:
            if rows:
                yield f'{sentence} Unexpected reading'
        elif not any(f'"_{GOOD[sentence]}_a_rel"' in row for row in rows):
            yield f'{sentence} Missing property'


def probes(items):
    # Syntactic probes only. No claim that a particular adjective is
    # semantically felicitous with the generic test noun.
    for lemma, (use, degree) in items.items():
        if 'A' in use:
            yield lemma, f'Der {lemma}e Mann schläft.'
        if 'P' in use:
            yield lemma, f'Der Mann ist {lemma}.'
        if degree == 'st' and 'P' in use:
            yield lemma, f'Der Mann ist {lemma}er als die Frau.'
        if degree == 'st' and 'A' in use:
            yield lemma, f'Der {lemma}ste Mann schläft.'


if __name__ == '__main__':
    from regression import parse
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('image')
    parser.add_argument('--ace', default='ace')
    args = parser.parse_args()
    items = props.inventory(props.TABLE.read_text(encoding='utf8').splitlines())
    tests = list(probes(items))
    for offset in range(0, len(tests), 200):
        batch = tests[offset:offset+200]
        output = parse(args.ace, args.image, [s for _, s in batch], roots=ROOTS)
        for (lemma, text), rows in zip(batch, output):
            if not any(f'"_{lemma}_a_rel"' in row for row in rows):
                raise SystemExit(f'Missing predicate for {lemma} in {text}')
    print(f'Passed {len(tests)} property probes.')
