"""Require a duration linked to the event and the accusative NP."""
import re

ROOTS = ('utterance-v-scnd', 'utterance-turn-seq', 'utterance-coord')
GOOD = {
    'Er schläft zwei Stunden lang.': 'stunde',
    'Er schläft eine Stunde lang.': 'stunde',
    'Zwei Stunden lang schläft er.': 'stunde',
    'Eine Stunde lang schläft er.': 'stunde',
    'Ein Jahr lang schläft er.': 'jahr',
    'Eine Minute lang schlief er.': 'minute',
    'Zwei Sekunden lang schlief er.': 'sekunde',
    'Einen Monat lang schläft er.': 'monat',
    'Er arbeitet mehr als 45 Jahre lang.': 'jahr',
    'Den ganzen Tag lang arbeitet er.': 'tag',
}
OTHER = [
    'Zwei Meter lang ist der Tisch.', 'Er schläft zwei Stunden länger.',
    'Er schläft eine Stunde länger.', 'Er schläft lange.', 'Der 20 Meter lange Tisch ist schwer.',
]
BAD = [
    'Zwei Meter lang schläft er.', 'Zwei Bücher lang schläft er.', 'Einem Monat lang schläft er.',
    'Zwei Monaten lang schläft er.', 'Zwei Monate, lang schläft er.', 'Zwei Jahre lange schläft er.',
    'Zwei Jahre lang schlafen er.', 'Zwei Jahre lang, schläft er.',
]
SENTENCES = [*GOOD, *OTHER, *BAD]


def linked(row, unit):
    match = re.search(r'"_lang_p_temp_rel"<[^>]+> LBL: (h\d+) ARG1: (e\d+) .*?ARG2: (x\d+) ', row)
    if not match:
        return False
    label, event, amount = match.groups()
    return (re.search(fr'"_{unit}_n_rel"<[^>]+> LBL: h\d+ ARG0: {amount} ', row) and
            re.search(fr'"_(?:schlafen|arbeiten)_v_[^"]+"<[^>]+> LBL: {label} ARG1: x\d+ (?:\[ [^\]]+\] )?ARG0: {event} ', row))


def run(parse, ace, image):
    for text, rows in zip(SENTENCES, parse(ace, image, SENTENCES, roots=ROOTS)):
        if text in GOOD:
            if len(rows) != 1 or not linked(rows[0], GOOD[text]):
                yield f'{text} Expected one duration reading, got {len(rows)} readings'
        elif text in OTHER:
            if not rows or any('_lang_p_temp_rel' in r for r in rows):
                yield f'{text} Expected an independent adjective or adverb'
        elif rows:
            yield f'{text} Unexpected reading'
