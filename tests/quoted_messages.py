"""The quotation saturates a real message argument, including its force."""
import re
from coord_root import SENTENCE_ROOTS

TARGETS = {
    '„Wo schläft er?“, wurde gefragt.': ('schlafen', 'fragen', 'ques'),
    '„Wo schläft er?“, wurde in einer Aussendung gefragt.': ('schlafen', 'fragen', 'ques'),
    '„Wo schläft er?“, wurde er gefragt.': ('schlafen', 'fragen', 'ques'),
    '„Er schläft“, teilt er mit.': ('schlafen', r'mit\+teilen', 'prop'),
    '„Er schläft“, gibt er bekannt.': ('schlafen', r'bekannt\+geben', 'prop'),
    '„Er schläft“, hat er gesagt.': ('schlafen', 'sagen', 'prop'),
    '„Er schläft“, hat sie erklärt.': ('schlafen', 'erklären', 'prop'),
    '„Er schläft“, schilderte er.': ('schlafen', 'schildern', 'prop'),
    '„Er schläft“, fügt er hinzu.': ('schlafen', r'hinzu\+fügen', 'prop'),
    '„Er schläft“, kündigt sie an.': ('schlafen', r'an\+kündigen', 'prop'),
    '„Wo schläft er?“, hat sie gefragt.': ('schlafen', 'fragen', 'ques'),
    '„Er schläft“, sagt Peter.': ('schlafen', 'sagen', 'prop'),
    '„Er schläft!“, sagt er.': ('schlafen', 'sagen', 'prop'),
    '„Er schläft“, sagte er mir.': ('schlafen', 'sagen', 'prop'),
    '„Er schläft“, schreibt Peter.': ('schlafen', 'schreiben', 'prop'),
    '„Er schläft“, denkt die Frau.': ('schlafen', 'denken', 'prop'),
    '„Er schläft“, meint der Mann.': ('schlafen', 'meinen', 'prop'),
    '„Wo schläft er?“, fragt die Frau.': ('schlafen', 'fragen', 'ques'),
    '„Schläft er?“, fragt Peter.': ('schlafen', 'fragen', 'ques'),
    '„Geh!“, sagt die Frau.': ('gehen', 'sagen', 'comm'),
    '„Komm!“, ruft Peter.': ('kommen', 'rufen', 'comm'),
}
for form, rest, lemma in [
    ('gibt', ' zu', 'zu+geben'), ('gesteht', ' ein', 'ein+gestehen'),
    ('richtet', ' aus', 'aus+richten'), ('rechnet', ' vor', 'vor+rechnen'),
    ('gibt', ' vor', 'vor+geben'), ('stellt', ' heraus', 'heraus+stellen'),
    ('bemerkt', '', 'bemerken'), ('verdeutlicht', '', 'verdeutlichen'),
    ('verrät', '', 'verraten'), ('verrät', ' mir', 'verraten'),
    ('erwidert', '', 'erwidern'), ('beteuert', '', 'beteuern'),
    ('bekundet', '', 'bekunden'), ('führt', ' aus', 'aus+führen'),
    ('fasst', ' zusammen', 'zusammen+fassen'), ('streicht', ' heraus', 'heraus+streichen'),
]:
    for text in (f'Er {form}{rest}: „Er schläft.“', f'„Er schläft“, {form} er{rest}.'):
        TARGETS[text] = ('schlafen', re.escape(lemma), 'prop')

for op, cl in ('»«', '«»', '""', '“”'):
    TARGETS[f'{op}Er schläft{cl}, sagt Peter.'] = ('schlafen', 'sagen', 'prop')
    TARGETS[f'{op}Wer schläft?{cl}, fragt Peter.'] = ('schlafen', 'fragen', 'ques')

GOOD = ['Er gibt zu, dass er schläft.', 'Er hat zugegeben, dass er schläft.',
        'Er gibt zu, er schläft.', 'Er verrät mir, dass er schläft.',
        'Er verrät mir, wo er schläft.', 'Er erwidert, dass er schläft.',
        'Er bemerkt den Mann.', 'Er führt den Hund aus.', 'Er fasst den Text zusammen.',
        '„Er schläft“, hat er zugegeben.', '„Er schläft“, hat er eingestanden.',
        '„Er schläft“, hat er so laut gesagt, dass alle ihn hören.',
        '„Er schläft“, sagte er so laut, dass alle ihn hörten.',
        '„Er schläft“, sagte er, damit alle ihn hören.',
        '„Er schläft“, sagte er, weil er müde ist.',
        '„Er schläft“, hat er bekanntgegeben.', '„Er schläft“, hatte er ihr erklärt.',
        '„Er schläft“, soll er gesagt haben.', '„Er schläft“, wurde gesagt.',
        '„Er schläft und sie liest“, sagt die Frau.', '„Es folgen drei Beiträge“, sagt die Frau.',
        '„Er schläft“, antwortete sie ihm.', '„Schläft er?“, fragte sie ihn.',
        '„Er schläft“, sagte Peter, der Mann aus Berlin.', '„Er schläft“, sagte sie gestern.',
        '„Geh!“, schreit er.', 'Sie ruft: „Geh!“', 'Er schreit: „Komm!“']
BAD = ['„Er schläft“, gibt er zu, dass sie kommt.', '„Er schläft“, erwidert er, dass sie kommt.',
       'Er gibt zu: „Er schlafen.“', 'Er gibt zu: „er schläft.“',
       '„Er schläft“ gesteht er ein.', '„Peter kommt“, schläft er.',
       '„Er schläft“, hat er behauptet, dass er kommt.',
       '„Er schläft“, teilte er mit, dass er kommt.', '„Er schläft“, sagt Peter, dass er kommt.',
       '„Er schläft“, hat er es gesagt.', '„Er schläft“, wollte er hören.',
       '„Er schläft“, hat er gesehen.', '„Er schläft“, hat er gegessen.',
       '„Geh!“, hat er gedacht.', '„Er schläft“, haben sie gesagt mit.',
       '„Er schläft“, teilt er.', '„Er schläft“, hat er gesagt, dass er kommt.',
       '„Er schläft“, sieht der Mann.', '„Er schläft“, vermeidet Peter.',
       '„Er schläft“, isst Peter.', '„Schläft er?“, weiß Peter.',
       '„Geh!“, glaubt der Mann.', '„Er schläft.“, sagt die Frau.',
       '„Er schläft“ sagt die Frau.', '„er schläft“, sagt die Frau.',
       '„Er schlafen“, sagt die Frau.', '„Er schläft“, sagen die Frau.',
       '„Schläft er“, fragt sie.', '„Er schläft“; sagt die Frau.',
       '„Er schläft“, sagt die Frau', '„Er schläft», sagt die Frau.',
       '„Weil er schläft“, sagt die Frau.', '„Er schläft“, sagt dem Mann.']
BAD.extend(['„Wo schläft er?“, wurden gefragt.', '„Wo schläft er?“, wurde ihn gefragt.',
            '„Wo schläft er?“ wurde gefragt.'])
SENTENCES = [*TARGETS, *GOOD, *BAD]


def linked_message(line, message, report, force):
    body = re.search(fr'"_{message}_v_[^"]+"<[^>]*> LBL: (h\d+)', line)
    verb = re.search(fr'"_{report}_v_[^"]+"<[^>]*>(.*?)(?=  \[ | > HCONS:)', line)
    return (body and verb and re.search(fr'ARG[23]: {body[1]}\b', verb[1]) and
            re.search(fr'SF: (pol-)?{force}\b', line) and
            'implicit_coord_rel' not in line and 'unspec_pron_rel' not in line)


def run(parse, ace, image):
    rows = parse(ace, image, SENTENCES, roots=SENTENCE_ROOTS, trees=True)
    for text, readings in zip(SENTENCES, rows):
        if text in BAD:
            if readings:
                yield f'Unexpected quotation or coordination: {text}'
        elif not readings:
            yield f'Missing quotation: {text}'
        elif text.endswith(('wurde gefragt.', 'wurde in einer Aussendung gefragt.')) and not all(
                ' unpers-passiv-lrule ' in r and ' fragen-int-i ' in r for r in readings):
            yield f'{text} Expected an impersonal passive without an addressee.'
        elif text in TARGETS and not all(linked_message(r, *TARGETS[text]) for r in readings):
            yield f'Unlinked or incorrectly typed quotation: {text}'
