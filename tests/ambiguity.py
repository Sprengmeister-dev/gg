"""Ambiguity budgets are conditional on the target derivation and its roles."""
from coord_series import predicates, validate

EDGE = {
    f'Ich glaube, dass Karl für die große und {subject} glaubt, dass {other} für die kleine {noun} eintritt.': limit
    for subject, other, noun, limit in [
        ('Maria', 'Heinz', 'Lösung', 7), ('Peter', 'Heinz', 'Lösung', 7),
        ('Anna', 'Heinz', 'Lösung', 7), ('Maria', 'Peter', 'Lösung', 7),
        ('Maria', 'Heinz', 'Partei', 7), ('Paul', 'Hans', 'Lösung', 7),
        ('sie', 'er', 'Lösung', 85),
    ]
}
# If the object is human, its role in the proposition must be recovered.
RAISING = {
    'Ich glaubte den Mann tot.': '_tot_a_rel',
    'Ich glaubte den Mann krank.': '_krank_a_rel',
    'Ich glaubte den Mann in Berlin.': '_in_p_rel',
    'Ich glaubte den Mann auf dem Schiff.': '_auf_p_rel',
    'Ich glaubte den Mann bei der Frau.': '_bei_p_rel',
    'Ich glaube, dass er den Mann in Berlin glaubte.': '_in_p_rel',
}
LOCAL = [
    'Ich glaube, dass er kommt.', 'Peter glaubt, dass er kommt.',
    'Ich frage, ob er kommt.', 'Glaubst du, dass er kommt?',
    'Er fragt mich, ob ich komme.', 'Wen glaubst du, dass der Mann sieht?',
    'Ich glaube ihm, dass er kommt.', 'Ich glaube es, dass er kommt.',
]
POSITIVE = {
    'Ich glaube Maria.': 'glauben-tr-dat-var',
    'Ich glaube Maria und Peter.': 'glauben-tr-dat-var',
    'Ich glaube Peter oder Maria.': 'glauben-tr-dat-var',
    'Ich glaube der Frau und dem Mann.': 'glauben-tr-dat-var',
    'Ich glaube die Geschichte und den Bericht.': 'glauben-tr-var',
    'Die Geschichte glaube ich.': 'glauben-tr-var',
    'Ich glaube ihm die Geschichte.': 'glauben-ditr',
    'Ich glaube dem Kind das Märchen.': 'glauben-ditr',
    'Ich habe ihm die Geschichte geglaubt.': 'glauben-ditr',
    'Ich glaube an den Mann.': 'glauben-an-v-3951',
    'Sie glaubt den Mann zu kennen.': 'glauben-control-babel',
    'Ich glaube es.': 'glauben-tr-var',
    'Ich glaube, dass Karl die Geschichte glaubt.': 'glauben-tr-var',
    'Ich glaube, dass er glaubt, dass sie kommt.': 'h-comp-extraposed',
    'Ich habe geglaubt, dass er kommt.': 'h-comp-extraposed',
    'Er hat gesagt, dass sie kommt.': 'h-comp-extraposed',
    'Er ist so müde, dass er schläft.': 'dass-mod',
    'Er hat so laut gerufen, dass alle ihn hören.': 'dass-mod',
    'Er glaubt ihr so sehr, dass er ihr alles gibt.': 'dass-mod',
    'Peter glaubt die Geschichte, Maria den Bericht und Karl die Nachricht.': 'series-v2',
    'Peters Buch ist alt.': 'np-to-det',
    'Marias Buch ist alt.': 'np-to-det',
    'Peter aus Berlin kommt.': 'h-isect',
    'Ich sehe Peter und Maria.': 'coord',
    'Peter und die Geschichte sind schön.': 'coord',
    'Der Fall tritt ein.': 'eintreten-i-v-2770',
    'Heinz tritt ein.': 'eintreten-i-v-2774',
    'Karl und Maria treten ein.': 'eintreten-i-v-2774',
    'Karl tritt für die große Lösung ein.': 'eintreten-fuer-i',
}
NEGATIVE = [
    'Ich glaube den Mann.', 'Den Mann glaube ich.', 'Ich glaube die Frau.',
    'Ich glaube die Geschichte und Maria.', 'Ich glaube Maria und die Geschichte.',
    'Ich glaube ihm den Mann.', 'Ich glaube den Mann für Maria.',
    'Ich glaubte den Mann auf das Schiff.', 'Peter aus Berlin Buch ist alt.',
    'Ich glaube die Geschichte und er den Mann.',
    'Peter glaubt die Geschichte, Maria den Bericht und Karl den Mann.',
    'Ich glaube dass er kommt.', 'Ich glaube ihm dass er kommt.',
]
SENTENCES = [*EDGE, *RAISING, *LOCAL, *POSITIVE, *NEGATIVE]


def check(rows):
    for s, rs in zip(SENTENCES, rows):
        if s in NEGATIVE:
            if rs:
                yield f'{s} Unexpected readings: {len(rs)}'
            continue
        if not rs:
            yield f'{s} Lost coverage'
            continue
        if s in EDGE:
            hits = [r for r in rs if ' coord-verbal-edge ' in r]
            if len(hits) != 1 or len(rs) > EDGE[s]:
                yield f'{s} {len(hits)} shared edges among {len(rs)} readings'
            for r in hits:
                for error in validate(s, 'coord-verbal-edge', 2, r):
                    yield f'{s} {error}'
            if s.startswith('Ich glaube, dass Karl') and ' und sie ' not in s and any(
                    ' glauben-tr-var ' in r or ' np-to-det ' in r or ' dass-mod ' in r for r in rs):
                yield f'{s} Spurious nominal, genitive or purpose reading'
        if s in LOCAL:
            if len(rs) != 1 or ' h-comp-extraposed ' in rs[0] or ' dass-mod ' in rs[0]:
                yield f'{s} Expected one directly selected complement'
            if ' ihm,' in s and ' glauben-source-clause ' not in rs[0]:
                yield f'{s} Missing source'
            if ' es,' in s and ' glauben-correlate ' not in rs[0]:
                yield f'{s} Missing correlate'
        if s in RAISING:
            eps = list(predicates(rs[0]))
            p = next((e for e in eps if e['name'] == RAISING[s]), {})
            beliefs = [e for e in eps if e['name'] == '_glauben_v_n-h-haben_rel']
            n = next((e for e in eps if e['name'] == '_mann_n_rel'), {})
            if (len(rs) != 1 or not (p and n) or p.get('ARG1') != n.get('ARG0')
                    or not any(f"{v.get('ARG2')} qeq {p.get('LBL')}" in rs[0] for v in beliefs)):
                yield f'{s} Check predication and scope'
        if s in POSITIVE and not any(f' {POSITIVE[s]} ' in r for r in rs):
            yield f'{s} Missing {POSITIVE[s]}'
        if POSITIVE.get(s) == 'glauben-tr-dat-var' and any(' glauben-tr-var ' in r for r in rs):
            yield f'{s} Person as a claim'
        if s in ('Heinz tritt ein.', 'Karl und Maria treten ein.', 'Karl tritt für die große Lösung ein.'):
            if any(' eintreten-i-v-2770 ' in r for r in rs):
                yield f'{s} Person as an occurrence'
