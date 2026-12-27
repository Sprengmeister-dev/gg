"""An accusative differential measures a temporal displacement, not the matrix event."""
from coord_root import SENTENCE_ROOTS
from questions import linked

ADVERBS = {
    'später': '_spät_a_rel', 'früher': '_früher_a_rel', 'vorher': '_vorher_a_rel',
    'zuvor': '_zuvor_a_rel', 'nachher': '_nachher_a_rel', 'davor': '_vor_p_rel',
    'danach': '_nach_p_rel',
}
MEASURES = {
    **{f'Zwei Stunden {word} kommt er.': (pred, '_stunde_n_rel', None)
       for word, pred in ADVERBS.items()},
    'Einen Tag zuvor kam er.': ('_zuvor_a_rel', '_tag_n_rel', None),
    'Wenige Tage später kommt er.': ('_spät_a_rel', '_tag_n_rel', None),
    'Genau drei Jahre später kam er.': ('_spät_a_rel', '_jahr_n_rel', None),
    'Eine halbe Stunde später kam er.': ('_spät_a_rel', '_stunde_n_rel', None),
    'Schon zwei Tage später kam er.': ('_spät_a_rel', '_tag_n_rel', None),
    'Er kam zwei Stunden zuvor.': ('_zuvor_a_rel', '_stunde_n_rel', None),
    'Eine Stunde vor dem Spiel kommt er.': ('_vor_p_loc_rel', '_stunde_n_rel', '_spiel_n_rel'),
    'Zwei Tage nach der Wahl kommt er.': ('_nach_p_rel', '_tag_n_rel', '_wahl_n_rel'),
    'Drei Tage vor der Wahl kommt er.': ('_vor_p_loc_rel', '_tag_n_rel', '_wahl_n_rel'),
    'Zwei Minuten vor Mitternacht kommt er.': ('_vor_p_time_rel', '_minute_n_rel', '_mitternacht_n_rel'),
}
BAD = ['Drei Stunden spät kommt er.', 'Drei Jahren zuvor kam er.', 'Ein Tag zuvor kam er.',
       'Zwei Meter später kommt er.', 'Zwei Bücher später kommt er.', 'Zwei Häuser zuvor kam er.',
       'Zwei Tage nach den Wahl kommt er.', 'Einem Tag zuvor kam er.']
CONTROL = ['Er kam später.', 'Er schläft zwei Stunden.', 'Drei Tage lang schläft er.',
           'Er kommt vor dem Spiel.', 'Er fährt zwei Tage nach Berlin.', 'Er kommt nach der Wahl.']
SENTENCES = [*MEASURES, *BAD, *CONTROL]


def run(parse, ace, image):
    rows = parse(ace, image, SENTENCES, roots=SENTENCE_ROOTS, trees=True)
    for text, readings in zip(SENTENCES, rows):
        offsets = [r for r in readings if ' distance-' in r]
        if text in BAD:
            if readings:
                yield f'Unexpected analysis for {text}'
        elif not readings:
            yield f'Missing analysis for {text}'
        elif text in CONTROL:
            if offsets:
                yield f'Spurious temporal offset in {text}'
        else:
            pred, unit, anchor = MEASURES[text]
            if not offsets:
                yield f'Missing temporal offset in {text}'
            for r in offsets:
                if not (r.count('measure_rel') == 1 and linked(r, 'measure_rel', 'ARG1', pred)
                        and linked(r, 'measure_rel', 'ARG2', unit)
                        and linked(r, pred, 'ARG1', '_kommen_v_n-sein_rel')
                        and (not anchor or linked(r, pred, 'ARG2', anchor))):
                    yield f'Incorrect measurement in {text}'
                    break
