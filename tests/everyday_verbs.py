"""Sense and argument structure for everyday activities."""
import re

from coord_root import SENTENCE_ROOTS
from questions import linked


INTRANSITIVE = {
    'duschen': ['Ich dusche.', 'Du duschst.', 'Er duscht.', 'Wir duschen.',
                'Sie duschte.', 'Er hat geduscht.', 'Ich will duschen.',
                'Ich glaube, dass er duscht.', 'Ich dusche jeden Morgen.',
                'Ich dusche jeden Abend.', 'Ich dusche jeden Tag.',
                'Ich dusche jeden Nachmittag.', 'Ich dusche jede Nacht.'],
    'bügeln': ['Er bügelt.'], 'naschen': ['Sie nascht.'],
    'schrubben': ['Sie schrubbt.'], 'streamen': ['Er streamt.'],
    'googeln': ['Sie googelt.'], 'schummeln': ['Er schummelt.'],
    'zwitschern': ['Die Vögel zwitschern.'], 'miauen': ['Die Katze miaut.'],
    'planschen': ['Die Kinder planschen.'], 'plaudern': ['Sie plaudert.'],
    'pusten': ['Er pustet.'], 'wiehern': ['Das Pferd wiehert.'],
    'twittern': ['Sie twittert.'], 'schnurren': ['Die Katze schnurrt.'],
    'simsen': ['Sie simst.'],
}
OBJECTS = {
    'duschen': ['Ich dusche mich.', 'Du duschst dich.', 'Er duscht sich.',
                'Er duscht das Kind.', 'Er duscht jeden Morgen das Kind.', 'Sie hat das Kind geduscht.',
                'Das Kind wird geduscht.'],
    'kämmen': ['Er kämmt sich.', 'Sie kämmt das Kind.'],
    'bügeln': ['Er bügelt das Hemd.'], 'naschen': ['Sie nascht Schokolade.'],
    'schrubben': ['Er schrubbt den Boden.'], 'streamen': ['Sie streamt den Film.'],
    'googeln': ['Er googelt den Namen.'], 'eincremen': ['Sie cremt das Kind ein.'],
}
CASES = {text: (lemma, frame) for sample, frame in
         [(INTRANSITIVE, 'n'), (OBJECTS, 'n-a')]
         for lemma, sentences in sample.items() for text in sentences}
BAD = [
    'Ich duscht.', 'Du dusche.', 'Er duschen.', 'Er duscht dem Kind.',
    'Er duscht den Kind.', 'Er duscht sich das Kind.', 'Er hat geduschen.',
    'Er ist das Kind geduscht.', 'Er hat geduschtet.', 'Er kämmt dem Kind.',
    'Die Katze miaut den Mann.', 'Die Kinder planschen den Ball.',
    'Das Pferd wiehert den Jungen.', 'Er schummelt dem Kind.',
]
SENTENCES = [*CASES, *BAD]


def run(parse, ace, image):
    rows = parse(ace, image, SENTENCES, trees=True, roots=SENTENCE_ROOTS)
    for text, rs in zip(SENTENCES, rows):
        if text in BAD:
            if rs:
                yield f'{text} Unexpected parse.'
            continue
        lemma, frame = CASES[text]
        stem = r'ein\+cremen' if lemma == 'eincremen' else lemma
        pattern = rf'_{stem}(?:-w[0-9a-f]+)?_v_{frame}-haben_rel'
        if not any(re.search(pattern, r) for r in rs):
            yield f'{text} Missing {lemma} {frame}.'
        if ' jede' in text:
            if not any('unspec_temp_rel' in r and re.search(pattern, r) for r in rs):
                yield f'{text} Missing temporal modifier.'
            if 'das Kind' not in text and any('_v_n-a-haben_rel' in r for r in rs):
                yield f'{text} Time expression treated as a patient.'
        if 'das Kind' in text and lemma == 'duschen' and not any(
                linked(r, pred, 'ARG2', '_kind_n_rel') for r in rs
                for pred in re.findall(pattern, r)):
            yield f'{text} Missing patient.'
