"""A sentence-initial coordinator alone cannot turn a fragment into a sentence."""
SENTENCE_ROOTS = ('utterance-v-scnd', 'utterance-turn-seq', 'utterance-coord')
FRAGMENTS = [
    'Und ob Peter schläft.', 'Und dass er kommt.',
    'Und an Bord.', 'Und im Garten.', 'Und die Kinder.', 'Und müde.',
    'Und dort.', 'Und gestern.', 'Und heute in Berlin.', 'Und hinter dem Haus.',
    'Und mit dem Mann.', 'Und schwimmen.', 'Und dort zum ersten Mal an Bord.',
]
CLAUSES = [
    'Und geh jetzt!', 'Und lies das Buch!', 'Und gehen die Männer?', 'Aber schläft er?',
    'Und der Mann schläft.', 'Und die Kinder spielen im Garten.', 'Und schläft er?',
    'Und wann schläft er?', 'Aber er kam.', 'Oder die Kinder spielen.',
    'Die Kinder spielen und der Mann schläft.', 'Und dort stehen die Kinder.',
    'Peter trinkt Bier, Maria Wein und Hans Wasser.', 'Wann schläft er, und wo?',
    'Das ist gut.', 'Wer kommt?',
]
SENTENCES = FRAGMENTS + CLAUSES


def check(parse, ace, image):
    all_readings = parse(ace, image, SENTENCES)
    sentences = parse(ace, image, SENTENCES, roots=SENTENCE_ROOTS)
    for text, full, restricted in zip(SENTENCES, all_readings, sentences):
        if not full:
            yield f'{text} Lost the ordinary utterance reading.'
        if bool(restricted) != (text in CLAUSES):
            yield f'{text} Wrong classification in sentence-only mode.'
