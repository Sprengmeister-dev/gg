"""Distinguish dative recipients, accusative themes and controlled subjects."""
from coord_root import SENTENCE_ROOTS
from questions import linked

FRAMES = {
    'Er rät dem Mann zu einer Pause.': '_raten_v_n-d-zu-haben_rel',
    'Sie rät ihm zum Rücktritt.': '_raten_v_n-d-zu-haben_rel',
    'Dem Mann rät er zu einer Pause.': '_raten_v_n-d-zu-haben_rel',
    'Zu einer Pause rät er dem Mann.': '_raten_v_n-d-zu-haben_rel',
    'Er hat dem Mann zu einer Pause geraten.': '_raten_v_n-d-zu-haben_rel',
    'Ich rate dir, zu gehen.': '_raten_v_n-d-h-haben_rel',
    'Er rät ihr zu gehen.': '_raten_v_n-d-h-haben_rel',
    'Er hat ihm geraten, die Frau zu fragen.': '_raten_v_n-d-h-haben_rel',
    'Er rät ihm, den Hund zu kaufen.': '_raten_v_n-d-h-haben_rel',
    'Er berichtet dem Mann von der Reise.': '_berichten_v_n-d-von-haben_rel',
    'Er erzählt dem Mann von der Reise.': '_erzählen_v_n-d-von-haben_rel',
    'Er informiert den Mann über die Lage.': '_informieren_v_n-a-über-haben_rel',
    'Der Mann wird über die Lage informiert.': '_informieren_v_n-a-über-haben_rel',
    'Er dankt dem Mann für die Hilfe.': '_danken_v_n-d-für-haben_rel',
    'Er dankt ihm die Hilfe.': '_danken_v_n-a-d-haben_rel',
    'Er dankt es ihm.': '_danken_v_n-a-d-haben_rel',
    'Er dankt der Frau die Hilfe.': '_danken_v_n-a-d-haben_rel',
    'Er dankt die Hilfe mit einem Geschenk.': '_danken_v_n-a-mit-haben_rel',
    'Er dankt die Hilfe durch ein Geschenk.': '_danken_v_n-a-durch-haben_rel',
}
VALID = [
    'Er dankt Peter die Hilfe.', 'Er dankt den Kindern die Hilfe.',
    'Er dankt der Schule die Hilfe.', 'Er dankt dem Mann für das Geld.',
    'Er dankt ihr.', 'Er dankt dem Mann.', 'Dem Mann wird gedankt.',
    'Er hat dem Mann für die Hilfe gedankt.', 'Er dankt ihr sein Leben.',
    'Er dankt ihr die Hilfe mit einem Geschenk.', 'Er hat ihm die Hilfe gedankt.',
    'Er hilft dem Mann bei der Arbeit.', 'Er hilft ihm bei der Arbeit.',
    'Sie rät ihm von der Reise ab.', 'Sie rät ihm davon ab.',
    'Er informiert sich über die Lage.', 'Er informiert über die Lage.',
    'Er verhilft dem Mann zum Sieg.', 'Er klopft ihm auf die Schulter.',
    'Er geht ihm auf die Nerven.', 'Er dient dem Mann mit der Antwort.',
    'Er empfiehlt dem Mann, zu gehen.', 'Er rät die Antwort.',
]
BAD = [
    'Er dankt ihn für die Arbeit.', 'Er dankt ihn für die Unterstützung.',
    'Er dankt den Mann für das Geld.', 'Er dankt sie.', 'Er dankt ihn.', 'Er dankt den Mann.',
    'Er dankt ihn für die Hilfe.', 'Er dankt den Mann für die Hilfe.',
    'Er hilft den Mann bei der Arbeit.', 'Er hilft ihn bei der Arbeit.',
    'Ich rate dich, zu gehen.', 'Er rät ihn, einen Arzt zu fragen.',
    'Sie rät ihn von der Reise ab.', 'Er informiert ihm über die Lage.',
    'Er informiert dem Mann über die Lage.', 'Er verhilft den Mann zum Sieg.',
    'Er klopft ihn auf die Schulter.', 'Er klopft den Mann auf die Schulter.',
    'Er geht ihn auf die Nerven.', 'Er dient den Mann mit der Antwort.',
    'Er empfiehlt den Mann, zu gehen.',
]
# A guessed object or a story about a person can have an independent PP.
EXCLUDE = {
    'Er rät den Mann zu einer Pause.': '_raten_v_n-d-zu-haben_rel',
    'Er rät ihn zu einer Pause.': '_raten_v_n-d-zu-haben_rel',
    'Er berichtet den Mann von der Reise.': '_berichten_v_n-d-von-haben_rel',
    'Er erzählt den Mann von der Reise.': '_erzählen_v_n-d-von-haben_rel',
}
SENTENCES = [*FRAMES, *VALID, *BAD, *EXCLUDE]


def run(parse, ace, image):
    rows = parse(ace, image, SENTENCES, roots=SENTENCE_ROOTS, trees=True)
    for text, items in zip(SENTENCES, rows):
        if text in EXCLUDE:
            if any(EXCLUDE[text] in line for line in items):
                yield f'{text} Accusative recipient.'
            continue
        if bool(items) != (text not in BAD):
            yield f'{text} Unexpected acceptability.'
        if text in FRAMES and not any(FRAMES[text] in line for line in items):
            yield f'{text} Missing {FRAMES[text]}.'
        if text == 'Ich rate dir, zu gehen.' and not any(
                linked(r, FRAMES[text], 'ARG2', '_pron_n_rel')
                and linked(r, '_gehen_v_n-sein_rel', 'ARG1', '_pron_n_rel') for r in items):
            yield f'{text} Dative addressee did not control the infinitive.'
        if text == 'Er rät dem Mann zu einer Pause.' and not any(
                linked(r, FRAMES[text], 'ARG2', '_mann_n_rel')
                and linked(r, FRAMES[text], 'ARG3', '_pause_n_rel') for r in items):
            yield f'{text} Advice roles lost.'
        if text == 'Er dankt der Frau die Hilfe.' and not any(
                linked(r, FRAMES[text], 'ARG3', '_frau_n_rel')
                and linked(r, FRAMES[text], 'ARG2', '_hilfe_n_rel') for r in items):
            yield f'{text} Recipient and theme lost.'
