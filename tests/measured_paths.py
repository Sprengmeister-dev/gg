"""Keep event, dimension and amount connected, even across a verbal bracket."""
import re

from coord_root import SENTENCE_ROOTS

GOOD = {
    'Er fliegt 40 Kilometer weit.': ('fliegen', 'weit', 'kilometer'),
    'Die Drohne fliegt bis zu 40 Kilometer weit.': ('fliegen', 'weit', 'kilometer'),
    'Zwei Kilometer weit fliegt er.': ('fliegen', 'weit', 'kilometer'),
    'Er ist zehn Kilometer weit geflogen.': ('fliegen', 'weit', 'kilometer'),
    'Er ist vier Kilometer weit gelaufen.': ('laufen', 'weit', 'kilometer'),
    'Er springt zwei Meter hoch.': ('springen', 'hoch', 'meter'),
    'Er wird zwei Meter hoch springen.': ('springen', 'hoch', 'meter'),
    'Er kann zwei Meter weit springen.': ('springen', 'weit', 'meter'),
    'Er taucht drei Meter tief.': ('tauchen', 'tief', 'meter'),
    'Er fiel drei Meter tief.': ('fallen', 'tief', 'meter'),
    'Er ist drei Meter tief gefallen.': ('fallen', 'tief', 'meter'),
    'Er wirft den Ball zehn Meter weit.': ('werfen', 'weit', 'meter'),
    'Der Ball wurde zehn Meter weit geworfen.': ('werfen', 'weit', 'meter'),
    'Das Dorf liegt 500 Meter hoch.': ('liegen', 'hoch', 'meter'),
    'Das Bild hängt zwei Meter hoch.': ('hängen', 'hoch', 'meter'),
}
BAD = [
    'Heute ist müde.', 'Heute sind müde.', 'Heute ist bisher müde.',
    'Heute ist mehr als drei Männer müde.',
    'Er fliegt ein Kilometer weit.', 'Er springt zwei Metern weit.',
    'Er springt zwei Kilo hoch.', 'Er schläft zwei Kilometer weit.',
    'Er hat zwei Kilometer weit geschlafen.', 'Er wird zwei Kilometer weit schlafen.',
    'Er lacht drei Meter weit.', 'Er träumt zwei Kilometer weit.',
    'Er wirft dem Ball zehn Meter weit.', 'Das Dorf liegt 500 Meter weit.',
    'Das Bild hängt zwei Meter weit.', 'Die Preise steigen 20 Meter weit.',
    'Heute ist bisher mehr als drei Männer müde.', 'Heute sind dort drei Männern müde.',
    'Er ist heute den Mann bekannt.',
]
UNCHANGED = [
    'Die nächste ist morgen.', 'Die erste ist heute.', 'Heute ist die erste.',
    'Die Wahl ist heute.', 'Heute ist die Wahl.', 'Heute ist Weihnachten.',
    'Heute ist einer müde.', 'Heute ist der Mann extrem müde.',
    'Der Preis des Hauses ist hoch.', 'Die Länge der drei Meter ist bekannt.',
    'Er kennt den Vater der zwei Kinder.', 'Er wirft den Ball des Mannes weit.',
    'Er wirft drei Bälle weit.', 'Er läuft zwei Kilometer schnell.',
    'Die Preise steigen.', 'Er ist zwei Meter hoch.', 'Er schläft zwei Stunden lang.',
    'Heute ist der Mann müde.', 'Der Mann ist heute sehr müde.',
]
MIDDLE = {
    'Insgesamt sind bisher mehr als 500 Menschen betroffen.': ('bisher', 'betroffen'),
    'Heute sind bisher mehr als drei Männer müde.': ('bisher', 'müde'),
    'Heute sind dort mehr als drei Männer müde.': ('dort', 'müde'),
    'Das Haus ist heute mehr als 1000 Euro wert.': ('heute', 'wert'),
    'Er ist heute dem Mann bekannt.': ('heute', 'bekannt'),
}
SENTENCES = [*GOOD, *MIDDLE, *UNCHANGED, *BAD]


def arguments(row, predicate):
    for rel in re.finditer(r'"([^"]+)"<[^>]+> (.*?)(?=\]  \[|\] >)', row.split(' HCONS:')[0]):
        if rel[1].startswith(predicate):
            yield dict(re.findall(r'\b(ARG[0123]|LBL): ([hex]\d+)\b', rel[2]))


def linked(row, verb, dimension, unit):
    return any(d.get('ARG1') == v['ARG0'] and m['ARG1'] == d['ARG0']
               and m['LBL'] == d['LBL'] and m['ARG2'] == u['ARG0']
               for v in arguments(row, f'_{verb}_v_')
               for d in arguments(row, f'_{dimension}_a_')
               for m in arguments(row, 'measure_degree_rel')
               for u in arguments(row, f'_{unit}_n_'))


def attached(row, adverb, prop):
    return any(a.get('ARG1') == p['ARG0']
               for a in arguments(row, f'_{adverb}_a_') for p in arguments(row, f'_{prop}_a_'))


def run(parse, ace, image):
    for text, rows in zip(SENTENCES, parse(ace, image, SENTENCES, roots=SENTENCE_ROOTS)):
        if text in BAD:
            if rows:
                yield f'{text} Unexpected analysis'
        elif not rows:
            yield f'{text} No sentence'
        elif text in GOOD:
            if not any(linked(r, *GOOD[text]) for r in rows):
                yield f'{text} Missing path relation'
            if text.startswith(('Er ist ', 'Er kann ', 'Er wird ')) and len(rows) != 1:
                yield f'{text} Redundant bracket attachment'
        elif text in MIDDLE:
            if not any(attached(r, *MIDDLE[text]) for r in rows):
                yield f'{text} Missing adverb relation'
        elif 'müde' in text and len(rows) != 1:
            yield f'{text} Redundant AP attachment'
