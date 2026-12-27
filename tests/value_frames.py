"""Separate price, applicability, addressee, stakes and expletive infinitive frames."""
from coord_root import SENTENCE_ROOTS
from questions import linked

APPLICABILITY = [
    'Die Regel gilt.', 'Die Regeln gelten.', 'Das gilt für alle.',
    'Die Fahrkarte gilt zwei Monate.', 'Die Regeln gelten als richtig.',
]
VALUE = ['Diese Münze gilt einen Euro.', 'Diese Münze gilt zwei Euro.', 'Diese Münze gilt nichts.',
         'Diese Münze gilt einen Pfennig.', 'Die Münze gilt keinen Penny.', 'Das Geld gilt einen Cent.',
         'Er gilt etwas.', 'Er gilt wenig.', 'Was gilt die Münze?']
STAKES = ['Es gilt einen Versuch.', 'Es gilt sein Leben.', 'Es gilt die Ehre.']
INFINITIVE = [
    'Es gilt, schnell zu handeln.', 'Es galt, das Problem zu lösen.',
    'Jetzt gilt es, den Schaden zu begrenzen.', 'Es gilt zu handeln.',
    'Das gilt es zu prüfen.', 'Es gilt, ihm zu helfen.', 'Ihm gilt es zu helfen.',
    'Es gilt, eine Lösung zu finden.', 'Es gilt, die Regeln einzuhalten.',
    'Die Regeln gilt es einzuhalten.', 'Das Problem gilt es schnell zu lösen.',
    'Die Gesetze gilt es zu beachten.',
]
OTHER = ['Der Dank gilt der Frau.', 'Die Hilfe gilt den Kindern.', 'Er gilt sehr viel.',
         'Er gilt mehr.', 'Das Geld gilt immer weniger.', 'Ich lasse den Einwand gelten.']
BAD = ['Die Regeln gilt.', 'Die Regeln gilt nicht.', 'Die Regeln gilt der Mann.',
       'Er gilt den Plan.', 'Er gilt das Problem.', 'Er gilt die Frau.', 'Er gilt den Mann.',
       'Die Münze gilt den Baum.', 'Die Münze gilt niemanden.', 'Wen gilt die Münze?',
       'Es gilt, ihn zu helfen.', 'Es gelten, eine Lösung zu finden.', 'Es gilt den Mann schlafen.',
       'Es gilt, den Mann zu schlafen.', 'Es gilt, der Frau zu sehen.', 'Es gilt, zu regnen.',
       'Er gilt, das Problem zu lösen.', 'Er gilt den Plan zu prüfen.']
SENTENCES = [*APPLICABILITY, *VALUE, *STAKES, *INFINITIVE, *OTHER, *BAD]


def run(parse, ace, image):
    rows = parse(ace, image, SENTENCES, roots=SENTENCE_ROOTS, trees=True)
    for text, readings in zip(SENTENCES, rows):
        if text in BAD:
            if readings:
                yield f'Unexpected gelten frame in {text}'
        elif not readings:
            yield f'Missing gelten frame in {text}'
        elif text in VALUE and not any('_gelten_v_n-a-haben_rel' in r for r in readings):
            yield f'Missing valuation in {text}'
        elif text in STAKES and not any('_gelten_v_a-expl-haben_rel' in r for r in readings):
            yield f'Missing impersonal object in {text}'
        elif text in INFINITIVE and not any('_gelten_v_modal-expl_rel' in r for r in readings):
            yield f'Missing modal reading in {text}'
        elif text in APPLICABILITY and any('gelten-v-3892 ' in r for r in readings):
            yield f'Unexpected price in {text}'
        if text == 'Das gilt es zu prüfen.' and len(readings) != 1:
            yield 'Duplicate coherent derivation for gelten'
        if text == 'Es galt, das Problem zu lösen.' and not any(
                linked(r, '_lösen_v_n-a-haben_rel', 'ARG2', '_problem_n_rel') for r in readings):
            yield 'Missing embedded patient in the directive'
