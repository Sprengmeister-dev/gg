"""Measure phrases in attributive and predicative APs, including case conflicts."""
import re

from coord_root import SENTENCE_ROOTS

# (property, unit, measured referent, numerical value)
CASES = {
    'Ein 60 Jahre alter Mann schläft.': ('alt', 'jahr', 'mann', '60'),
    'Der 60 Jahre alte Mann schläft.': ('alt', 'jahr', 'mann', '60'),
    'Er kennt den 60 Jahre alten Mann.': ('alt', 'jahr', 'mann', '60'),
    'Er hilft dem 60 Jahre alten Mann.': ('alt', 'jahr', 'mann', '60'),
    'Der 20 Sekunden alte Hund schläft.': ('alt', 'sekunde', 'hund', '20'),
    'Ein drei Stunden altes Kind schläft.': ('alt', 'stunde', 'kind', '3'),
    'Der Mann ist 60 Jahre alt.': ('alt', 'jahr', 'mann', '60'),
    'Ein zwei Monate altes Kind schläft.': ('alt', 'monat', 'kind', '2'),
    'Das zwei Wochen alte Kind weint.': ('alt', 'woche', 'kind', '2'),
    'Das fünf Tage alte Kind schläft.': ('alt', 'tag', 'kind', '5'),
    'Der zwei Meter große Mann schläft.': ('groß', 'meter', 'mann', '2'),
    'Die 3 Meter lange Brücke steht.': ('lang', 'meter', 'brücke', '3'),
    'Die 3 Meter breite Brücke steht.': ('breit', 'meter', 'brücke', '3'),
    'Die 3 Meter hohe Brücke steht.': ('hoch', 'meter', 'brücke', '3'),
    'Die 3 Meter tiefe Grube ist leer.': ('tief', 'meter', 'grube', '3'),
    'Die Brücke ist 3 Meter lang.': ('lang', 'meter', 'brücke', '3'),
    'Die 3 Kilometer lange Straße ist leer.': ('lang', 'kilometer', 'straße', '3'),
    'Eine 20 Zentimeter lange Straße ist kurz.': ('lang', 'zentimeter', 'straße', '20'),
    'Die drei Minuten lange Pause ist vorbei.': ('lang', 'minute', 'pause', '3'),
    'Der Mann ist 70 Kilo schwer.': ('schwer', 'kilo', 'mann', '70'),
    'Der 70 Kilo schwere Mann schläft.': ('schwer', 'kilo', 'mann', '70'),
    'Ein 30 Gramm schweres Stück liegt dort.': ('schwer', 'gramm', 'stück', '30'),
    'Der Wagen ist zwei Tonnen schwer.': ('schwer', 'tonne', 'wagen', '2'),
}
LIMITS = {
    'Die mehr als drei Meter breite Brücke steht.': ('_mehr+als_a_rel', 'meter', '3'),
    'Die weniger als drei Meter breite Brücke steht.': ('_weniger+als_a_rel', 'meter', '3'),
    'Die bis zu 20 Meter hohe Brücke steht.': ('_bis+zu_a_bound_rel', 'meter', '20'),
    'Die über 20 Meter hohe Brücke steht.': ('_über_a_bound_rel', 'meter', '20'),
    'Ein mehr als zwei Jahre altes Kind schläft.': ('_mehr+als_a_rel', 'jahr', '2'),
    'Ein über zwei Jahre altes Kind schläft.': ('_über_a_bound_rel', 'jahr', '2'),
    'Ein bis zu zwei Jahre altes Kind schläft.': ('_bis+zu_a_bound_rel', 'jahr', '2'),
}
OTHER = [
    'Ein ein Jahr altes Kind schläft.', 'Ein Jahr alt ist das Kind.',
    'Er ist ein Jahr alt.', 'Er ist drei Jahre älter.', 'Er ist drei Zentimeter größer.',
    'Ein zwei Jahre älteres Kind schläft.', 'Er ist hundert Kilogramm schwer.',
]
FREE = ['Er ist zwei Tage müde.', 'Zwei Meter sind viel.', 'Er ist seit 20 Jahren krank.',
        'Ein sehr alter Mann schläft.', 'Er ist zu müde.', 'Das Haus ist zu hoch.',
        'Er läuft zu schnell.', 'Er ist zu alt.', 'Er ist seit 1990 müde.',
        'Im Jahr 60 starb der Mann.', 'Er sieht über die Mauer.', 'Er springt über drei Mauern.']
NEG = [
    'Mehr als über 20 Männer schlafen.', 'Über mehr als 20 Männer schlafen.',
    'Bis zu mehr als 20 Männer schlafen.', 'Über bis zu 20 Männer schlafen.',
    'Bis zu fünf Kindern schlafen.', 'Er hilft bis zu fünf Kinder.',
    'Der Mann ist 60 Meter alt.', 'Ein 60 Meter alter Mann schläft.',
    'Ein 60 Jahre alt Mann schläft.', 'Ein 60 alter Mann schläft.',
    'Ein 60 Jahre alten Mann schläft.', 'Ein 60 Tage breiter Mann schläft.',
    'Ein 60 Kilo alter Mann schläft.', 'Ein 60 Jahre schwerer Mann schläft.',
    'Ein 60 Meter müder Mann schläft.', 'Er ist zwei Meter müde.',
    'Die Brücke ist 3 Meter grün.', 'Die Brücke ist 5 Grad hoch.',
    'Ein 20 Bücher alter Mann schläft.', 'Ein 20 Liter langer Weg ist kurz.',
    'Ein 20 Monate breiter Tisch ist teuer.', 'Ein 20 Jahre, alter Mann schläft.',
]
SENTENCES = [*CASES, *LIMITS, *OTHER, *FREE, *NEG]


def linked(row, prop, unit, noun, number):
    # Follow ARG1 and ARG2 in a single MRS, checking both labels.
    degree = re.search(r'"measure_degree_rel"<[^>]+> LBL: (h\d+) ARG1: (e\d+) .*?ARG2: (x\d+) ', row)
    if not degree:
        return False
    label, state, quantity = degree.groups()
    obj = re.search(fr'"_{noun}_n_rel"<[^>]+> LBL: h\d+ ARG0: (x\d+) ', row)
    amount = re.search(fr'"_{unit}_n_rel"<[^>]+> LBL: (h\d+) ARG0: {quantity} ', row)
    return (amount and obj and obj[1] != quantity
            and re.search(fr'"_{prop}_a_rel"<[^>]+> LBL: {label} ARG1: {obj[1]} .*?ARG0: {state} ', row)
            and re.search(fr'card_rel<[^>]+> LBL: {amount[1]} CARG: "{number}" ARG1: {quantity} ', row))


def bounded(row, pred, unit, number):
    scope = re.search(fr'"{re.escape(pred)}"<[^>]+> LBL: (h\d+) ARG1: (h\d+) ', row)
    card = re.search(fr'card_rel<[^>]+> LBL: (h\d+) CARG: "{number}" ARG1: (x\d+) ', row)
    return (scope and card and f'{scope[2]} qeq {card[1]} ' in row
            and re.search(fr'"_{unit}_n_rel"<[^>]+> LBL: {scope[1]} ARG0: {card[2]} ', row)
            and re.search(fr'"measure_degree_rel"<[^>]+> .*?ARG2: {card[2]} ', row))


def check(rows):
    for text, readings in zip(SENTENCES, rows):
        if bool(readings) != (text not in NEG):
            yield f'{text} Unexpected classification.'
            continue
        if any(re.search(r'--(EXTENT-DIM|UNIT-DIM|CONTENT-MEASURE):', r) for r in readings):
            yield f'{text} Grammatical information leaked into the MRS.'
        measured = [r for r in readings if 'measure_degree_rel' in r]
        if text in LIMITS and not any(bounded(r, *LIMITS[text]) for r in measured):
            yield f'{text} The bound must scope over the measured number.'
        if text in CASES and not any(linked(r, *CASES[text]) for r in measured):
            yield f'{text} Object, property, unit or quantity not linked.'
        if text in OTHER and not measured or text in FREE and measured:
            yield f'{text} Unexpected distribution of degrees.'
        if text in CASES and any('yofc_rel' in r or '_sein_v_id-sein_rel' in r for r in readings):
            yield f'{text} Unexpected year or identity predication.'


def run(parse, ace, image):
    return check(parse(ace, image, SENTENCES, roots=SENTENCE_ROOTS))
