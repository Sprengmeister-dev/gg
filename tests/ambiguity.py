"""Ambiguity budgets are conditional on the target derivation and its roles."""
from coord_series import predicates, validate

EDGE = {
    f'Ich glaube, dass Karl für die große und {subject} glaubt, dass {other} für die kleine {noun} eintritt.': limit
    for subject, other, noun, limit in [
        ('Maria', 'Heinz', 'Lösung', 7), ('Peter', 'Heinz', 'Lösung', 7),
        ('Anna', 'Heinz', 'Lösung', 7), ('Maria', 'Peter', 'Lösung', 7),
        ('Maria', 'Heinz', 'Partei', 7), ('Paul', 'Hans', 'Lösung', 7),
        ('sie', 'er', 'Lösung', 13), ('sie', 'er', 'Partei', 13),
        ('sie', 'Heinz', 'Lösung', 13), ('Maria', 'er', 'Lösung', 7),
    ]
}
PRONOUN_EDGE = next(s for s in EDGE if 'und sie glaubt, dass er' in s and 'Lösung' in s)
DISJUNCTIVE_EDGE = PRONOUN_EDGE.replace(' und ', ' oder ')
EDGE[DISJUNCTIVE_EDGE] = 13
EDGE[PRONOUN_EDGE.replace('große', 'grosse')] = 13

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
# A dative source can accompany selected content. A temporal or
# spatial frame and negation alone cannot license another free clause.
SOURCE = [
    'Er glaubt ihr immer, dass sie kommt.',
    'Er glaubt ihr sehr, dass sie kommt.',
    'Er glaubt ihr in Berlin, dass sie kommt.',
    'Er glaubt ihr wirklich, dass sie kommt.',
    'Er glaubt ihr nicht, dass sie kommt.',
    'Ich glaube, dass er ihr glaubt, dass sie kommt.',
    'Ich glaube, dass er ihr heute glaubt, dass sie kommt.',
    'Ich glaube, dass er ihr nicht glaubt, dass sie kommt.',
]
RESULT = [
    'Er glaubt ihr dermaßen, dass er ihr alles gibt.',
    'Er glaubt die Geschichte so sehr, dass er ihr alles gibt.',
    'Er glaubt ihr heute so sehr, dass er ihr alles gibt.',
    'Er glaubt ihr so wenig, dass er ihr nicht hilft.',
    'Er hat ihr so sehr geglaubt, dass er ihr alles gab.',
    'Ich glaube, dass er ihr so sehr glaubt, dass er ihr alles gibt.',
    'Ich glaube, dass er so sehr der Frau glaubt, dass er ihr alles gibt.',
]
POSITIVE.update({
    'Ich glaube sie.': 'glauben-tr-var',
    'Ich glaube, dass er die Nachricht und sie glaubt.': 'glauben-tr-var',
    'Ich glaube ihr.': 'glauben-tr-dat-var',
    'Er tritt ein.': 'eintreten-i-v-2770',
    'Er glaubt ihr, sodass er ihr hilft.': 'sodass-subord',
    'Er glaubt ihr, so dass er ihr hilft.': 'so-dass',
})
NEGATIVE = [
    'Ich glaube, dass er sie glaubt, dass sie kommt.',
    'Ich glaube, dass er sie in Berlin glaubt, dass sie kommt.',
    'Ich glaube, dass er in Berlin sie glaubt, dass sie kommt.',
    'Ich glaube, dass er sie heute glaubt, dass sie kommt.',
    'Er glaubt sie in Berlin, dass sie kommt.',
    'Ich glaube den Mann.', 'Den Mann glaube ich.', 'Ich glaube die Frau.',
    'Ich glaube die Geschichte und Maria.', 'Ich glaube Maria und die Geschichte.',
    'Ich glaube ihm den Mann.', 'Ich glaube den Mann für Maria.',
    'Ich glaubte den Mann auf das Schiff.', 'Peter aus Berlin Buch ist alt.',
    'Ich glaube die Geschichte und er den Mann.',
    'Peter glaubt die Geschichte, Maria den Bericht und Karl den Mann.',
    'Ich glaube dass er kommt.', 'Ich glaube ihm dass er kommt.',
]
SENTENCES = [*EDGE, *RAISING, *LOCAL, *POSITIVE, *SOURCE, *RESULT, *NEGATIVE]


def subject_alternative(row):
    """Only [Karl für die große] oder [sie] can license a new singular subject."""
    eps = list(predicates(row))
    def referent(name, token):
        start = DISJUNCTIVE_EDGE.index(token)
        # ACE may include the closing comma in the token's span.
        return next((e for e in eps if e['name'] == name and e['span'].startswith(f'{start}:')), {})
    karl = referent('named_rel', 'Karl')
    she = referent('_pron_n_ppro_rel', 'sie')
    group = referent('_oder_coord_rel', 'oder')
    belief = referent('_glauben_v_n-h-haben_rel', 'glaubt')
    pp = referent('_für_p_rel', 'für')
    if (karl and she and group and belief and pp
            and pp.get('ARG1') == group.get('L-INDEX') == karl['ARG0']
            and group.get('R-INDEX') == she['ARG0'] and group['ARG0'] == belief.get('ARG1')):
        return next((e['name'] for e in eps if e['name'].startswith('_ein+treten')), None)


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
            # Preserve the old budget for all earlier structures. The
            # newly licensed nominal subject admits each embedded lexical
            # reading at most once. A bare adjective cannot replace Karl.
            extra = []
            if s == DISJUNCTIVE_EDGE:
                extra = [sense for r in rs if (sense := subject_alternative(r))]
                if ('_ein+treten_v_n-für-sein_rel' not in extra or len(extra) != len(set(extra))
                        or not set(extra) <= {'_ein+treten_v_n-für-sein_rel',
                                             '_ein+treten-join_v_n-sein_rel',
                                             '_ein+treten-occur_v_n-sein_rel'}):
                    yield f'{s} Unexpected subject alternatives: {extra}'
            if len(hits) != 1 or len(rs) - len(extra) > EDGE[s]:
                yield f'{s} {len(hits)} shared edges among {len(rs)} readings'
            for r in hits:
                for error in validate(s, 'coord-verbal-edge', 2, r):
                    yield f'{s} {error}'
                eps = list(predicates(r))
                for pronoun, verb in [('sie', '_glauben_v_'), ('er', '_ein+treten_v_')]:
                    if pronoun not in s.split():
                        continue
                    start = s.index(' ' + pronoun + ' ') + 1
                    span = f'{start}:{start + len(pronoun)}'
                    ref, = [e['ARG0'] for e in eps if e['span'] == span and e['name'] == '_pron_n_ppro_rel']
                    if not any(e['name'].startswith(verb) and e.get('ARG1') == ref for e in eps):
                        yield f'{s} Wrong subject for {verb}'
            if any(
                    ' glauben-tr-var ' in r or ' np-to-det ' in r or ' dass-mod ' in r for r in rs):
                yield f'{s} Spurious nominal, genitive or purpose reading'
        if s in SOURCE and any(' glauben-source-clause ' not in r or ' dass-mod ' in r for r in rs):
            yield f'{s} Unexpected free dass or lost dative source'
        if s in RESULT and not any(' dass-mod ' in r for r in rs):
            yield f'{s} Lost result clause'
        if s == 'Er tritt ein.' and not any(' eintreten-i-v-2774 ' in r for r in rs):
            yield f'{s} Lost literal entry'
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
