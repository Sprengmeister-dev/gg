"""Contrast Swiss spelling and strong verbs in complete ACE derivations."""
import re

TARGET = 'Ich weiß nicht, worüber sie sich unterhalten haben.'
PAIRS = {
    TARGET: 3,
    'Ich weiß es nicht.': 1,
    'Weiß er das?': 1,
    'Er weiß, dass sie isst.': 3,
    'Die Straße ist groß.': 1,
    'Die Großstadt ist groß.': 1,
    'Die Wasserstraße ist lang.': 1,
    'Das ist Süßwasser.': 3,
    'Er verließ das Haus.': 1,
    'Er besaß das Haus.': 1,
    'Die Maße sind groß.': 1,
}
POSITIVE = {
    'Die Masse ist gross.': '_masse_n_rel',
    'Die Masse sind gross.': '_maß_n_rel',
    'Die Grossstadt ist gross.': '_großstadt_n_rel',
    'Sie unterhält sich über das Buch.': 'unterhalten_ueber-var',
    'Er unterhielt sich über das Buch.': 'unterhalten_ueber-var',
    'Sie haben sich über das Buch unterhalten.': 'unterhalten_ueber-var',
    'Er behielt das Buch.': 'behalt',
    'Er behält das Buch.': 'behalt',
    'Ich habe das Buch behalten.': 'behalt',
    'Er hat das Buch bekommen.': 'bekomm',
    'Er hat das Buch erhalten.': 'erhalt',
    'Er hat den Mann beraten.': 'berat',
    'Er hat das Haus verlassen.': 'verlass',
    'Er hat das Buch gehalten.': 'gehalten',
    'Das Eis ist geschmolzen.': 'schmelz',
    'Das Haus ist zerfallen.': 'zerfall',
    'Das Haus ist verfallen.': 'verfall',
}
NEGATIVE = [
    TARGET.replace('unterhalten', 'unterhaltet'),
    TARGET.replace('unterhalten', 'untergehalten'),
    'Ich weiss nicht, worüber sie sich unterhaltet haben.',
    'Ich weiss nicht worüber sie sich unterhalten haben.',
    'ich weiss nicht, worüber sie sich unterhalten haben.',
    'Ich Weiss nicht, worüber sie sich unterhalten haben.',
    'Ich weiss nicht, worüber sie sich Unterhalten haben.',
    'Sie unterhaltet sich über das Buch.',
    'Er hat das Buch behaltet.',
    'Er hat das Buch begehalten.',
    'Er hat das Buch bekommt.',
    'Er hat das Buch begekommen.',
    'Er hat das Haus verlasst.',
    'Er hat das Haus vergelassen.',
    'Das Eis hat geschmolzen.',
]
COUNTS = {
    'Der Mann muss schlafen.': 1,
    'Ich glaube, dass er morgen kommt.': 1,
    'Der Mann ist hässlich.': 1,
    'Der Mann ist häßlich.': 1,
    'Der Mann ist bewusstlos.': 1,
    'Er kommt aus Russland.': 2,
    'Er kommt aus Rußland.': 2,
    'Der Abschlussbericht ist lang.': 1,
    'Das ist ein bisschen viel.': 2,
}
SENTENCES = list(dict.fromkeys([*PAIRS, *(s.replace('ß', 'ss') for s in PAIRS),
                                *POSITIVE, *NEGATIVE, *COUNTS]))


def meanings(rows):
    # The second s changes character positions only. Keep multiplicities.
    return sorted(re.sub(r'<-?\d+:-?\d+>', '', row.split(' ; ', 1)[0]) for row in rows)


def check(rows):
    results = dict(zip(SENTENCES, rows))
    for text in ('Er kommt aus Russland.', 'Er kommt aus Rußland.'):
        for reading in ('kommen-aus-v-4675 ', 'kommen-var '):
            if not any(reading in row and 'aus-prd ' not in row for row in results[text]):
                yield f'{text} Missing selected or modifying PP.'
    for text, count in PAIRS.items():
        alt = text.replace('ß', 'ss')
        if len(results[text]) != count or meanings(results[text]) != meanings(results[alt]):
            yield f'{text} / {alt} Expected {count} matching MRSs.'
    for text in (TARGET, TARGET.replace('ß', 'ss')):
        if any('haben-t ' in row or 'parg_d_rel' in row for row in results[text]):
            yield f'{text} Spurious reflexive object state.'
        if sum('unterhalten-v-6898 ' in row and 'haben-aux-gen ' in row
               for row in results[text]) != 2:
            yield f'{text} Expected both transitive perfect derivations.'
        required = ('wissen-int ', 'worueber-pav-mod ', 'sich-refl ', 'unterhalten_ueber-var ',
                    'perfective-non-fin-lrule ', '_unterhalten_v_n-refl-über-haben_rel')
        if not any(all(tag in row for tag in required) for row in results[text]):
            yield f'{text} Missing reflexive topic reading.'
    for text, key in POSITIVE.items():
        if not any(key in row for row in results[text]):
            yield f'{text} Missing {key}.'
    for text, count in {**COUNTS, **dict.fromkeys(NEGATIVE, 0)}.items():
        if len(results[text]) != count:
            yield f'{text} Expected {count} readings, got {len(results[text])}.'
