"""Calendar compounds inherit inflection from the right-hand head."""
import re
from coord_root import SENTENCE_ROOTS
from pnc import quantified
from questions import linked

DAYS = 'Montag Dienstag Mittwoch Donnerstag Freitag Samstag Sonntag Sonnabend'.split()
PARTS = 'morgen vormittag mittag nachmittag abend nacht'.split()
GRID = {}
BAD = [
    'Die Freitagabend ist schön.', 'Das Freitagabend ist schön.',
    'Er arbeitet seit letztem Dienstagnacht.', 'Er arbeitet seit Dienstagabends.',
    'Er kommt in Freitagabend.', 'Er kommt am frühen Dienstagnacht.',
    'Er kommt am Freitagabenden.', 'Er kommt Freitagabende.', 'Er kommt mittwochmorgen.',
    'Er schläft bis Haus.', 'Er kommt zu Jahresbeginns.',
]
for day in DAYS:
    for part in PARTS:
        word = day + part
        pred = '_' + (word if word == 'Sonntagmorgen' else word.lower()) + '_n_rel'
        gender = 'f' if part == 'nacht' else 'm'
        GRID[f'Er kommt {word}.'] = ('unspec_temp_rel', '_kommen_v_n-sein_rel', pred, gender)
        GRID[f'Er arbeitet seit {word}.'] = ('_seit_p_rel', '_arbeiten_v_n-haben_rel', pred, gender)
        GRID[f'Er arbeitet bis {word}.'] = ('_bis_p_rel', '_arbeiten_v_n-haben_rel', pred, gender)
        wrong = 'Der' if gender == 'f' else 'Das'
        BAD.append(f'{wrong} {word} ist schön.')

BOUNDARIES = {
    'seit': 'Jahresanfang Jahresbeginn Jahresende Jahreswechsel Wochenanfang Wochenbeginn '
            'Monatsanfang Monatsende Saisonbeginn Saisonende Spielbeginn Kriegsbeginn Kriegsende',
    'zu': 'Jahresanfang Jahresbeginn Jahresende Wochenanfang Wochenbeginn Monatsanfang '
          'Monatsende Saisonbeginn Saisonende Spielbeginn Kriegsbeginn Kriegsende',
    'vor': 'Jahresbeginn Jahresende Jahreswechsel Saisonbeginn Saisonende Spielbeginn Kriegsbeginn Kriegsende',
    'bis': 'Jahreswechsel Saisonbeginn Saisonende Spielbeginn Kriegsbeginn Kriegsende',
    'gegen': 'Saisonende Kriegsende',
}
for prep, nouns in BOUNDARIES.items():
    for word in nouns.split():
        label = 'temp' if prep in ('bis', 'gegen') else 'time'
        GRID[f'Er arbeitet {prep} {word}.'] = (
            f'_{prep}_p_{label}_rel', '_arbeiten_v_n-haben_rel', f'_{word.lower()}_n_rel', None)

KEEP = [
    'Der Freitagabend ist schön.', 'Die Freitagabende sind schön.', 'Freitagabende sind schön.',
    'Das Ende des Freitagabends ist schön.', 'Er kommt am Dienstagmittag.',
    'Er kommt am frühen Dienstagmorgen.', 'Er arbeitet bis zum frühen Dienstagmorgen.',
    'Er kommt jeden Freitagabend.', 'Er arbeitet seit letztem Freitagabend.',
    'Er arbeitet seit letzter Dienstagnacht.', 'Er kommt in der frühen Dienstagnacht.',
    'Er kommt nächste Dienstagnacht.', 'Dienstagmittag kommt er.', 'Er liest Freitagabend ein Buch.',
    'Die Jahreswechsel sind schön.', 'Er arbeitet vor dem Jahreswechsel.',
    'Er kommt Sonntagmorgen.', 'Er arbeitet von Freitagabend bis Samstagmittag.',
    'Er arbeitet seit letztem Montag.', 'Er kommt zum Jahresende.', 'Er kommt vor Beginn des Jahres.',
    'Er arbeitet an den Freitagabenden.', 'Er kommt heute Abend.', 'Er kommt am Abend.',
]
SENTENCES = list(dict.fromkeys([*GRID, *KEEP, *BAD]))


def correct(row, rel, event, noun, gender):
    if not (quantified(row, noun) and linked(row, rel, 'ARG1', event)
            and linked(row, rel, 'ARG2', noun)):
        return False
    if gender is None:
        return True
    nominal = re.search(re.escape(noun) + r'"<[^>]*> LBL: h\d+ ARG0: (x\d+)\b', row)
    return nominal and re.search(r'\b' + nominal[1] + r' \[ x PERS: 3 NUM: sg GEND: ' + gender, row)


def run(parse, ace, image):
    output = parse(ace, image, SENTENCES, roots=SENTENCE_ROOTS, trees=True)
    for text, rows in zip(SENTENCES, output):
        if bool(rows) != (text not in BAD):
            yield f'{text} Unexpected acceptability'
        elif text in GRID and (len(rows) != 1 or not correct(rows[0], *GRID[text])):
            yield f'{text} Expected one linked temporal reading, got {len(rows)} readings'
        elif text in KEEP and any('empty-noun-modifier-rule' in row for row in rows):
            yield f'{text} Detached attributive adjective'
