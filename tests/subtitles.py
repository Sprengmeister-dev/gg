"""Internal title syntax and agreement of the external NP."""
from coord_root import SENTENCE_ROOTS
from questions import linked

MAIN = 'Er liest den Roman „Die Stadt – Der Garten“.'
GOOD = [MAIN, 'Er liest den Roman „Der Mann – die Frau“.',
        'Er liest den Roman „Der Mann – Seine Geschichte“.',
        'Er liest den Roman „Ungeklärte Verbrechen - Neue Ansätze für alte Fälle“.',
        'Der Film „Die Kinder – Die Frauen“ kommt.',
        'Der Film „Die Kinder – Frauen“ kommt.',
        'Er sieht den Film «Die Kinder – Die Frauen».',
        'Er sieht den Film "Die Kinder – Die Frauen".']
BAD = ['Er liest den Roman „Die Stadt – Den Garten“.',
       'Er liest den Roman „Der Stadt – Der Garten“.',
       'Er liest dem Roman „Die Stadt – Der Garten“.',
       'Er liest den Roman „Die Stadt – Der Garten».',
       'Er liest den Roman „Die Stadt – “.',
       'Der Film „Die Kinder – Die Frauen“ kommen.']
OTHER = ['Er liest den Roman „Die Stadt“.', 'Der Mann – der Vater von Peter – schläft.',
         'Der Mann liest die Zeitung.']
SENTENCES = GOOD + BAD + OTHER


def run(parse, ace, image):
    rows = parse(ace, image, SENTENCES, roots=SENTENCE_ROOTS, trees=True)
    for text, readings in zip(SENTENCES, rows):
        marked = [r for r in readings if 'subtitle_rel' in r]
        if text in GOOD:
            if not marked or any(' subtitled-work ' not in r for r in marked):
                yield f'Missing or unanchored subtitle: {text}'
            if text == MAIN and not any(
                    linked(r, 'title_rel', 'ARG1', '_roman_n_rel') and
                    linked(r, 'title_rel', 'ARG2', '_stadt_n_rel') and
                    linked(r, 'subtitle_rel', 'ARG1', '_stadt_n_rel') and
                    linked(r, 'subtitle_rel', 'ARG2', '_garten_n_rel') for r in marked):
                yield 'Broken relation between work, title and subtitle'
        elif text in BAD and readings:
            yield f'Unexpected reading: {text}'
        elif text in OTHER and (not readings or marked):
            yield f'Ordinary construction lost or misclassified: {text}'
