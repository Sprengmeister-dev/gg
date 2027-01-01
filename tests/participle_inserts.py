"""Detached perfect participles must predicate of their nominal host."""
from coord_root import SENTENCE_ROOTS
from coord_series import predicates
from questions import linked

BORN = ('_gebären_v_n-a-haben_rel', 'ARG2')
MOVE = ('_übersiedeln_v_n-sein_rel', 'ARG1')
INSERTS = {
    'Der Mann, in Berlin geboren, schläft.': (*BORN, 'mann'),
    'Die Frau, in Berlin geboren, schläft.': (*BORN, 'frau'),
    'Die Kinder, in Berlin geboren, schlafen.': (*BORN, 'kind'),
    'Er sieht den Mann, in Berlin geboren, im Garten.': (*BORN, 'mann'),
    'Er hilft der Frau, in Berlin geboren, im Garten.': (*BORN, 'frau'),
    'Der Mann, von der Frau gesehen, schläft.': ('_sehen_v_n-a-haben_rel', 'ARG2', 'mann'),
    'Der Mann, in Berlin angekommen, schläft.': ('_an+kommen_v_n-sein_rel', 'ARG1', 'mann'),
    **{f'Der Mann, {phrase}, schläft.': (*MOVE, 'mann') for phrase in (
        'nach Wien übersiedelt', 'nach Wien übergesiedelt',
        'als Kind von Kiew nach Wien übersiedelt',
        'als 12-Jähriger von Kiew nach Wien übersiedelt')},
}
BAD = [
    'Er hat Bier und sie Wein, getrunken.', 'Er hat Wasser und sie Saft, getrunken.',
    'Der Mann; in Berlin geboren, schläft.', 'Der Mann: in Berlin geboren, schläft.',
    'Der Mann, in Berlin geboren; schläft.', 'Der Mann, in Berlin geboren: schläft.',
    'Der Mann, in Berlin geschlafen, schläft.', 'Der Mann in Berlin geboren, schläft.',
    'Der Mann, in Berlin geboren schläft.', 'Der Mann, in Berlin geboren, schlafen.',
    'Der Mann, in Berlin geboren, schläft', 'Der in Berlin geboren Mann schläft.',
    'Der in Berlin geboren, Mann schläft.', 'Der Mann, den Hund gesehen, schläft.',
    'Der Mann, die Frau hilft, schläft.',
]
KEEP = [
    'Er ist in Berlin geboren.', 'Der in Berlin geborene Mann schläft.',
    'Der Mann, der in Berlin geboren ist, schläft.',
    'Der Mann, ein Lehrer, schläft.', 'Der Mann ist angekommen.',
    'Er ist verletzt Weltmeister geworden.', 'Er hat die Tür geschlossen.',
]
SENTENCES = [*INSERTS, *BAD, *KEEP]


def run(parse, ace, image):
    rows = parse(ace, image, SENTENCES, roots=SENTENCE_ROOTS, trees=True)
    for text, readings in zip(SENTENCES, rows):
        if bool(readings) != (text not in BAD):
            yield f'Unexpected acceptability: {text}'
        inserted = [r for r in readings if ' participle-insert ' in r]
        if any(' participle-insert_infl_rule ' in r and r not in inserted for r in readings):
            yield f'Uninflected form escaped into an unrelated construction: {text}'
        if bool(inserted) != (text in INSERTS):
            yield f'Check insertion: {text}'
        if text not in INSERTS:
            continue
        verb, role, noun = INSERTS[text]
        host = f'_{noun}_n_rel'
        if not any(linked(r, verb, role, host) for r in inserted):
            yield f'Missing nominal controller: {text}'
        for row in inserted:
            if linked(row, verb, role, host):
                eps = {p['name']: p for p in predicates(row)}
                if eps[verb]['LBL'] != eps[host]['LBL']:
                    yield f'Participle outside nominal restriction: {text}'
