"""Explicit time units license full hours, including the end of a day."""
import re

TIMES = [str(h) for h in range(25)] + [f'{h:02}' for h in range(10)]
VALID = {f'Er schläft bis {h} Uhr.': [h] for h in TIMES}
VALID.update({
    'Die Sitzung beginnt um 14 Uhr.': ['14'],
    'Das Spiel findet um 14 Uhr statt.': ['14'],
    'Er kommt am Montag um 10 Uhr.': ['10'],
    'Um 14 Uhr schläft er.': ['14'],
    'Er kommt um 24:00 Uhr.': ['24:00'],
    'Er kommt um 24.00 Uhr.': ['24.00'],
    'Er arbeitet von 12 bis 17 Uhr.': ['12', '17'],
    'Er arbeitet von 12.30 bis 17.30 Uhr.': ['12.30', '17.30'],
    'Er arbeitet von 12:30 bis 17:30 Uhr.': ['12:30', '17:30'],
    'Er kommt zwischen 10 und 12 Uhr.': ['10', '12'],
    'Er schläft von 10 Uhr bis 12 Uhr.': ['10', '12'],
})
CONTROLS = ['Er sieht 14 Kinder.', 'Die 14 Kinder schlafen.', 'Die Uhr ist kaputt.',
            'Er wartet 14 Stunden.', 'Er hat drei bis vier Kinder.']
INVALID = [f'Er kommt um {h} Uhr.' for h in ('25', '30', '012', '24:01', '24.05', '12:72')]
INVALID += ['Er kommt um 20 uhr.', 'Er arbeitet von 25 bis 17 Uhr.',
            'Er kommt zwischen 30 und 10 Uhr.', 'Er arbeitet von 12 bis 25 Uhr.',
            'Er arbeitet von 12 bis 17 uhr.']
COUNTS = {f'Er spricht von {n} bis 17 Uhr geöffneten Läden.': str(n) for n in (10, 25)}
VALID['Er spricht von 25 bis 17 Uhr geöffneten Geschäften.'] = ['17']
SENTENCES = [*VALID, *CONTROLS, *COUNTS, *INVALID]


def check(rows):
    for text, readings in zip(SENTENCES, rows):
        if text in INVALID:
            if readings:
                yield f'{text} Unexpected time or substitute reading.'
            continue
        if not readings:
            yield f'{text} Analysis missing.'
        if text in COUNTS:
            n = COUNTS[text]
            counted = False
            interval = False
            for reading in readings:
                count = re.search(fr'card_rel<[^>]*> LBL: h\d+ CARG: "{n}" ARG1: (x\d+) ', reading)
                if count and re.search(fr'"_laden-n_n_rel"<[^>]+> LBL: h\d+ ARG0: {count[1]} ', reading):
                    counted = True
                if re.search(fr'"clock_time_rel"<[^>]+> LBL: h\d+ CARG: "{n}"', reading):
                    interval = True
            if not counted or interval != (n == '10'):
                yield f'{text} Wrong count or missing range distinction.'
            continue
        for reading in readings:
            times = re.findall(r'"clock_time(?:_hour_minute)?_rel"<[^>]*> LBL: h\d+ CARG: "([^"]+)"', reading)
            if sorted(times) != sorted(VALID.get(text, [])):
                yield f'{text} Wrong time values {times}.'
                break
