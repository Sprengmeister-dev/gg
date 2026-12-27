"""Check the selected complement, the experiencer and both object indices."""
from coord_root import SENTENCE_ROOTS
from questions import linked

COMMUNICATION = {
    'erklären': 'erklärt', 'erzählen': 'erzählt', 'erläutern': 'erläutert',
    'berichten': 'berichtet', 'zeigen': 'zeigt', 'beschreiben': 'beschreibt',
    'verraten': 'verrät', 'schildern': 'schildert', 'schreiben': 'schreibt',
    'verdeutlichen': 'verdeutlicht',
}
RESPONSIVE = dict(COMMUNICATION, erfahren='erfährt', verstehen='versteht',
                  ermitteln='ermittelt', entscheiden='entscheidet')
QUESTIONS = {}
FORBIDDEN = {}
for verb, form in RESPONSIVE.items():
    for dat in (False, True) if verb in COMMUNICATION else (False,):
        ind = ' dem Mann' if dat else ''
        pred = f'_{verb}_v_n-h{"-d" if dat else ""}-haben_rel'
        for clause in ('warum das so ist', 'wo die Frau wohnt', 'wann der Zug kommt'):
            QUESTIONS[f'Er {form}{ind}, {clause}.'] = (pred, dat)
        FORBIDDEN[f'Er {form}{ind}, warum ist das so.'] = f'{verb}-content-question'
        if dat:
            FORBIDDEN[f'Er {form} den Mann, warum das so ist.'] = f'{verb}-content-question-dat'

DATIVES = {
    'backen': ('bäckt', 'gebacken', 'einen Kuchen', 'kuchen'),
    'kochen': ('kocht', 'gekocht', 'eine Suppe', 'suppe'),
    'stellen': ('stellt', 'gestellt', 'den Wecker', 'wecker'),
    'bauen': ('baut', 'gebaut', 'ein Haus', 'haus'),
    'basteln': ('bastelt', 'gebastelt', 'ein Geschenk', 'geschenk'),
    'bestellen': ('bestellt', 'bestellt', 'ein Bier', 'bier'),
    'waschen': ('wäscht', 'gewaschen', 'die Hände', 'hand'),
    'putzen': ('putzt', 'geputzt', 'die Schuhe', 'schuh'),
    'schneiden': ('schneidet', 'geschnitten', 'die Haare', 'haar'),
}
OBJECTS = {}
for verb, (form, part, obj, noun) in DATIVES.items():
    pred = f'_{verb}_v_n-a-d-haben_rel'
    for recip in ('dem Mann', 'sich'):
        for text in (f'Er {form} {recip} {obj}.', f'Er hat {recip} {obj} {part}.',
                     f'Ich weiß, dass er {recip} {obj} {form}.'):
            OBJECTS[text] = (pred, f'_{noun}_n_rel', recip)
    for recip in ('den Mann', 'ihn', 'ihm dem Mann'):
        FORBIDDEN[f'Er {form} {recip} {obj}.'] = f'{verb}-affected-dative'
    FORBIDDEN[f'Er {form} dem Mann.'] = f'{verb}-affected-dative'

FEEL = ['Er fühlt sich gut.', 'Sie fühlt sich müde.', 'Wir fühlen uns sicher.',
        'Ich fühle mich gut.', 'Er hat sich sehr müde gefühlt.',
        'Ich weiß, dass er sich gut fühlt.', 'Er fühlt sich bedroht.']
for t in ('Er fühlt mich gut.', 'Ich fühle mir sicher.', 'Er fühlt sich.',
          'Wir fühlen sich gut.', 'Er fühlt ihm müde.', 'Er fühlt sich müden.'):
    FORBIDDEN[t] = 'fuehlen-refl-state'
CONTROLS = ['Er kocht eine Suppe.', 'Er backt einen Kuchen.', 'Er schneidet das Brot.',
            'Er stellt den Wecker.', 'Er fühlt den Schmerz.', 'Er erklärt das Problem.',
            'Sie erklärt, dass das so ist.', 'Er sagt, ob sie kommt.']
SENTENCES = [*QUESTIONS, *OBJECTS, *FEEL, *CONTROLS, *FORBIDDEN]


def run(parse, ace, image):
    rows = parse(ace, image, SENTENCES, roots=SENTENCE_ROOTS, trees=True)
    if len(rows) != len(SENTENCES):
        raise ValueError('Incomplete valency run')
    for text, rs in zip(SENTENCES, rows):
        if text in FORBIDDEN:
            if any(' '+FORBIDDEN[text] in r for r in rs):
                yield f'{text} Illicit frame.'
        elif text in QUESTIONS:
            pred, dat = QUESTIONS[text]
            if not any(f'"{pred}"' in r and 'content-question' in r and
                       (not dat or linked(r, pred, 'ARG2', '_mann_n_rel')) for r in rs):
                yield f'{text} Missing embedded question or wrong recipient.'
        elif text in OBJECTS:
            pred, noun, rec = OBJECTS[text]
            if not any(linked(r, pred, 'ARG2', noun) and
                       (rec == 'sich' or linked(r, pred, 'ARG3', '_mann_n_rel')) for r in rs):
                yield f'{text} Wrong theme or dative.'
        elif text in FEEL:
            if not any(' fuehlen-refl-state ' in r or ' fuehlen-refl-passive ' in r for r in rs):
                yield f'{text} No reflexive state.'
        elif not rs:
            yield f'{text} Missing control.'
