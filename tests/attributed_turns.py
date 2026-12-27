"""Independent speaker turns and overt verbs of reply."""
import re

TURNS = {
    'Peter: „Er schläft.“': ('named_rel', 'prop'),
    'Peter: „Schläfst du?“': ('named_rel', 'ques'),
    'Die Frau: „Er schläft.“': ('_frau_n_rel', 'prop'),
    'Die Polizei: „Er schläft.“': ('_polizei_n_rel', 'prop'),
    '„Er schläft“, so Peter.': ('named_rel', 'prop'),
    '„Er schläft“, so die Polizei.': ('_polizei_n_rel', 'prop'),
    '„Er schläft“, so der Mann.': ('_mann_n_rel', 'prop'),
}
for op, cl in ('»«', '«»', '""', '“”'):
    TURNS[f'Peter: {op}Er schläft.{cl}'] = ('named_rel', 'prop')
    TURNS[f'{op}Er schläft{cl}, so Peter.'] = ('named_rel', 'prop')
RESULTS = ['Er antwortet so laut, dass alle ihn hören.',
           'Er antwortet ihr so laut, dass alle ihn hören.']
REPLIES = ['Er antwortet: „Er schläft.“', 'Er antwortet mir: „Er schläft.“',
           'Er antwortet, dass er kommt.', 'Er antwortet ihr, dass er kommt.']
CONTROLS = ['Er antwortet.', 'Er antwortet der Frau.', 'Peter sagt: „Er schläft.“',
            '„Er schläft“, sagt Peter.']
INVALID = [
    'Peter „Ich komme.“', 'Maria „Er kommt.“', 'Peter „Er schläft“.', 'Peter: „ich komme.“', 'Peter: „Ich komme“', 'Peter: „Ich komme.«',
    'Peter: „Ich kommen.“', 'Peter: „Ich komme.“.', 'Peter: „Wenn er kommt.“',
    'Dem Mann: „Er schläft.“', 'Den Mann: „Er schläft.“', 'Der Tisch: „Er schläft.“',
    '„Ich komme“, so dem Arzt.', '„Ich komme“, so der Tisch.', '„Ich komme“ so der Arzt.',
    '„Ich komme.“, so der Arzt.', '„Ich komme“, so der Arzt', '„ich komme“, so der Arzt.',
    '„Ich kommen“, so der Arzt.', '„Ich komme«, so der Arzt.',
    'Er antwortet die Frau: „Er schläft.“', 'Er antwortet, dass er kommt',
]
SENTENCES = [*TURNS, *REPLIES, *RESULTS, *CONTROLS, *INVALID]


def turn(text, line):
    pred, sf = TURNS[text]
    source = re.search(fr'"?{pred}"?<[^>]+> LBL: h\d+ (?:CARG: "Peter" )?ARG0: (x\d+)', line)
    body = re.search(fr'"_schlafen_v_n-haben_rel"<[^>]+> LBL: (h\d+) [^>]*?SF: {sf} ', line)
    return (source and body and line.count('udef_communicat_rel') == 1
            and re.search(fr'udef_communicat_rel"<[^>]+> LBL: h\d+ ARG1: {source[1]} '
                          fr'ARG0: e\d+ ARG2: {body[1]} ', line))


def check(rows):
    for text, readings in zip(SENTENCES, rows):
        if text in INVALID:
            if readings:
                yield f'{text} Unexpected report.'
        elif not readings:
            yield f'{text} No reading.'
        elif text in TURNS:
            if len(readings) != 1 or not turn(text, readings[0]):
                yield f'{text} Check source, content and force.'
        elif text in RESULTS:
            if not any(' dass-mod ' in line for line in readings):
                yield f'{text} Missing degree result.'
        elif text in REPLIES:
            dat = ' mir' in text or ' ihr' in text
            pred = '_antworten_v_n-h-d-haben_rel' if dat else '_antworten_v_n-h-haben_rel'
            if not all(pred in line and 'udef_communicat_rel' not in line for line in readings):
                yield f'{text} Wrong frame for reply.'
        elif any('speaker-before-quote ' in r or 'speaker-after-quote ' in r for r in readings):
            yield f'{text} Unexpected implicit speaker.'
