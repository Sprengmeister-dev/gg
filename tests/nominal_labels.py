"""Cited content and team designations have different heads and dependents."""
from coord_root import SENTENCE_ROOTS
from questions import linked

LABELS = {
    'Das Thema Bildung ist wichtig.': ('thema', 'bildung'),
    'Er kennt das Thema Musik.': ('thema', 'musik'),
    'Die Frage zum Thema Schule ist gut.': ('thema', 'schule'),
    'Der Schwerpunkt Bildung ist wichtig.': ('schwerpunkt', 'bildung'),
    'Wir arbeiten im Bereich Bildung.': ('bereich', 'bildung'),
    'Er arbeitet im Ressort Wirtschaft.': ('ressort', 'wirtschaft'),
    'Er kennt den Begriff Freiheit.': ('begriff', 'freiheit'),
    'Die Bedeutung des Themas Musik ist groß.': ('thema', 'musik'),
    'Das Thema Kinder ist wichtig.': ('thema', 'kind'),
}
CLUBS = ['Zweitligist Hansa Rostock spielt.', 'Bundesligist Borussia Dortmund spielt.',
         'Bundesligist Eintracht Frankfurt spielt.', 'Bundesligist Bayer Leverkusen spielt.',
         'Zweitligist Schalke 04 spielt.', 'Zweitligist Dynamo Dresden spielt.',
         'Er kennt Bundesligist Borussia Dortmund.', 'Er spielt bei Zweitligist Hansa Rostock.',
         'Bundesligist Borussia Dortmund kennt er.', 'Er spielt für Zweitligist Hansa Rostock.']
CONTROL = ['Hansa Rostock spielt.', 'Er kennt Professor Müller.', 'Das Thema Berlin ist wichtig.',
           'Der Zweitligist Hansa Rostock spielt.', 'Er arbeitet im Bereich der Bildung.',
           'Er kennt den Erstligisten Borussia Dortmund.', 'Die Feuerwehr Dresden hilft.']
BAD = ['Das Thema Kinder sind wichtig.', 'Das Thema Bildung sind wichtig.',
       'Das Thema die Bildung ist wichtig.', 'Das Thema Mannes ist wichtig.',
       'Das Thema schlafen ist wichtig.', 'Das Thema Bildung Bildung ist wichtig.',
       'Das Haus Bildung ist wichtig.', 'Der Mann Bildung schläft.', 'Die Frau Arbeit schläft.',
       'Das Buch Musik ist wichtig.', 'Bundesligist Peter spielt.', 'Bundesligist Berlin spielt.',
       'Bundesligist Müller spielt.', 'Bundesligist Siemens spielt.', 'Bundesligist Peter Müller spielt.',
       'Bundesligist Hansa Rostock spielen.', 'Bundesligist spielt.', 'Bundesligist Borussia Dortmund spielen.',
       'Er kennt Bundesligist Peter.', 'Er kennt Bundesligist Siemens.']
SENTENCES = [*LABELS, *CLUBS, *CONTROL, *BAD]


def run(parse, ace, image):
    rows = parse(ace, image, SENTENCES, roots=SENTENCE_ROOTS, trees=True)
    if len(rows) != len(SENTENCES):
        raise ValueError('Incomplete label probe')
    for sentence, readings in zip(SENTENCES, rows):
        if bool(readings) != (sentence not in BAD):
            yield f'{sentence} Unexpected reading count {len(readings)}.'
        if sentence in LABELS:
            head, label = LABELS[sentence]
            if not any(linked(r, 'topic_label_rel', 'ARG1', f'_{head}_n_rel') and
                       linked(r, 'topic_label_rel', 'ARG2', f'_{label}_n_rel') for r in readings):
                yield f'{sentence} Missing link between head and label.'
        if sentence in CLUBS and any(' league-name ' not in r for r in readings):
            yield f'{sentence} Uncontrolled name reading.'
