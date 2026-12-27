"""Partitive supplements and integrated exemplification with a plural anchor."""
from coord_root import SENTENCE_ROOTS
from questions import linked

SUBJECTS = {
    'Drei Männer kamen, darunter ein Arzt.': 'inclusion-final',
    'Drei Männer kamen, darunter auch ein Arzt.': 'inclusion-final',
    'Drei Männer kamen, unter ihnen ein Arzt.': 'inclusion-final',
    'Die Männer, darunter ein Arzt, kamen.': 'inclusion-local',
    'Drei Männer, unter ihnen der Arzt, kamen.': 'inclusion-local',
}
# One constraint on the form of the member covers both case agreement
# and independent nominative, even for morphologically syncretic forms.
FORMS = ['ein Arzt', 'einen Arzt', 'einem Arzt', 'eines Arztes']
GRID = {frame.format(np): i in cases for frame, cases in [
    ('Drei Männer, darunter {}, kamen.', [0]),
    ('Drei Männer kamen, darunter {}.', [0]),
    ('Drei Männern, darunter {}, half er.', [0, 2]),
    ('Er half drei Männern, darunter {}.', [0, 2]),
    ('Er kennt drei Männer, darunter {}.', [0, 1]),
    ('Er half drei Männern, zum Beispiel {}.', [2]),
    ('Er half drei Männern, unter ihnen {}.', [0]),
] for i, np in enumerate(FORMS)}
# A PP headed by zum can have an ordinary noun Beispiel with a genitive
# dependent. This is independent of the "for example" particle.
GENITIVE_PP = 'Er half drei Männern, zum Beispiel eines Arztes.'
EXAMPLES = ['Viele Städte wie zum Beispiel Berlin sind groß.',
            'Viele Städte wie etwa Berlin und Hamburg sind groß.',
            'Er hilft vielen Kindern wie etwa dem Mädchen.']
ACCEPT = ['Drei Menschen starben, darunter zwei Kinder.',
          'Viele Menschen, darunter auch Kinder, sind gekommen.',
          'Viele Städte, etwa Berlin und Hamburg, sind groß.',
          'Viele Städte, zum Beispiel Berlin, sind groß.',
          'Viele Städte, wie etwa Berlin und Hamburg, sind groß.',
          'Die Männer, darunter der Arzt, schlafen.',
          'Die Kinder, vor allem die Mädchen, spielen hier.',
          'Er sieht viele Städte wie etwa Berlin.', 'Der Mann schläft darunter.']
BAD = ['Drei Männer, darunter ein Arzt kamen.', 'Drei Männer darunter ein Arzt, kamen.',
       'Drei Männer darunter ein Arzt kamen.', 'Drei Männer kamen darunter ein Arzt.',
       'Ein Mann kam, darunter ein Arzt.', 'Der Mann, darunter ein Arzt, kam.',
       'Drei Männer kam, darunter ein Arzt.', 'Drei Männer, darunter ein Arzt, kam.',
       'Drei Männer kamen, darunter, ein Arzt.', 'Drei Männer kamen, darunter.',
       'Drei Männer kamen, darunter mit dem Arzt.', 'Er half drei Männern darunter einem Arzt.',
       'Er hilft vielen Kindern wie etwa das Mädchen.',
       'Viele Städte, zum beispiel Berlin, sind groß.',
       'Viele Städte wie zum beispiel Berlin sind groß.']
SENTENCES = list(dict.fromkeys([*SUBJECTS, *GRID, *EXAMPLES, *ACCEPT, *BAD]))


def run(parse, ace, image):
    for text, rows in zip(SENTENCES, parse(ace, image, SENTENCES, roots=SENTENCE_ROOTS, trees=True)):
        if text == GENITIVE_PP:
            if any('member_of_rel' in r or ' inclusion-local ' in r for r in rows):
                yield f'{text} Genitive reanalysed as an example.'
            if not any(' n-mod-gen-np ' in r and ' beispiel-n ' in r for r in rows):
                yield f'{text} Lost independent PP.'
            continue
        good = GRID.get(text, text not in BAD)
        if bool(rows) != good:
            yield f'{text} Unexpected reading count {len(rows)}.'
        if good and (text in GRID or text in SUBJECTS):
            if not any(linked(r, 'member_of_rel', 'ARG1', '_arzt_n_rel') and
                       linked(r, 'member_of_rel', 'ARG2', '_mann_n_rel') for r in rows):
                yield f'{text} Lost group or member.'
        if text in SUBJECTS:
            if len(rows) != 1 or not any(' '+SUBJECTS[text]+' ' in r and
                    linked(r, '_kommen_v_n-sein_rel', 'ARG1', '_mann_n_rel') for r in rows):
                yield f'{text} Wrong subject, attachment or ambiguity.'
        if text in EXAMPLES and not any('_wie_p_example_rel' in r for r in rows):
            yield f'{text} Missing example relation.'
