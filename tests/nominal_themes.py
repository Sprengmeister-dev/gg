"""Nominal arguments, particle positions, case and tense alternations."""
from coord_root import SENTENCE_ROOTS
from questions import linked

# Predicate, V2 form, theme, participle. Preserve the lexical particle
# throughout separation, finite embedding and verbal clusters.
THEMES = [
    ('ab+spielen', 'spielt', 'den Film', 'abgespielt'),
    ('ab+warten', 'wartet', 'den Termin', 'abgewartet'),
    ('auf+zeigen', 'zeigt', 'das Problem', 'aufgezeigt'),
    ('beanstanden', 'beanstandet', 'den Fehler', 'beanstandet'),
    ('ein+wenden', 'wendet', 'etwas', 'eingewandt'),
    ('fest+setzen', 'setzt', 'den Termin', 'festgesetzt'),
    ('heraus+arbeiten', 'arbeitet', 'den Unterschied', 'herausgearbeitet'),
    ('hervor+heben', 'hebt', 'den Unterschied', 'hervorgehoben'),
    ('hinzu+fügen', 'fügt', 'ein Wort', 'hinzugefügt'),
    ('klar+stellen', 'stellt', 'den Fehler', 'klargestellt'),
    ('monieren', 'moniert', 'den Fehler', 'moniert'),
    ('nach+vollziehen', 'vollzieht', 'die Entscheidung', 'nachvollzogen'),
    ('um+setzen', 'setzt', 'den Plan', 'umgesetzt'),
]
EXPECTED = {}
for lemma, verb, obj, participle in THEMES:
    particle, _, stem = lemma.rpartition('+')
    for sentence in [' '.join(filter(bool, ['Sie', verb, obj, particle])) + '.',
                     f'Sie hat {obj} {participle}.',
                     f'Ich weiß, dass sie {obj} {particle}{verb}.']:
        EXPECTED[sentence] = '_' + lemma + '_v_n-a-haben_rel'
EXPECTED.update({
    'Sie wartet ab, ob er kommt.': '_ab+warten_v_n-h-haben_rel',
    'Der Film wurde abgespielt.': '_ab+spielen_v_n-a-haben_rel',
    'Der Plan wurde umgesetzt.': '_um+setzen_v_n-a-haben_rel',
    'Die Kosten wurden erstattet.': '_erstatten_v_n-a-d-haben_rel',
    'Die Frau überlebt.': '_überleben_v_n-haben_rel',
    'Die Frau hat überlebt.': '_überleben_v_n-haben_rel',
    'Sie überlebt den Unfall.': '_überleben_v_n-a-haben_rel',
    'Peter schreibt ihr einen Brief.': '_schreiben_v_n-a-d-haben_rel',
    'Der Mann geht der Frau voraus.': '_voraus+gehen_v_n-d-sein_rel',
    'Dem Treffen ging eine Sitzung voraus.': '_voraus+gehen_v_n-d-sein_rel',
    'Er ist der Frau vorausgegangen.': '_voraus+gehen_v_n-d-sein_rel',
    'Der Baum fiel um.': '_um+fallen_v_n-sein_rel',
    'Die Männer sitzen zusammen.': '_zusammen+sitzen_v_n-haben_rel',
    'Er täuscht den Mann.': '_täuschen_v_n-a-haben_rel',
    'Er spuckt.': '_spucken_v_n-haben_rel',
})
BAD = [
    'Der Baum fiel den Mann um.', 'Er setzt dem Plan um.', 'Er hat den Plan umgesetzen.',
    'Sie hat dem Film abgespielt.', 'Sie hat den Film geabspielt.',
    'Sie hat den Film ab gespielt.', 'Sie wartet dem Termin ab.',
    'Er hat die Entscheidung nachgevollzogen.', 'Er hat dem Fehler beanstandet.',
    'Sie moniert dem Fehler.', 'Sie ist den Unfall überlebt.', 'Sie hat dem Mann vorausgegangen.',
    'Er geht den Mann voraus.', 'Sie hat dem Unterschied hervorgehoben.',
    'Er schreibt ihr ihm einen Brief.', 'Er hat dem Brief übermittelt.',
]
SENTENCES = [*EXPECTED, *BAD]


def run(parse, ace, image):
    rows = parse(ace, image, SENTENCES, roots=SENTENCE_ROOTS, trees=True)
    for text, readings in zip(SENTENCES, rows):
        if text in BAD:
            if readings:
                yield f'Unlicensed verb form or case in {text}'
            continue
        pred = EXPECTED[text]
        if not any(pred in r for r in readings):
            yield f'Missing {pred} in {text}'
        elif pred == '_schreiben_v_n-a-d-haben_rel' and not any(
                linked(r, pred, 'ARG2', '_brief_n_rel') and
                linked(r, pred, 'ARG3', '_pron_n_ppro_rel') for r in readings):
            yield f'Lost message or recipient in {text}'
