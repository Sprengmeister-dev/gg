"""Path and reference participant in split and joined particle constructions."""
from coord_root import SENTENCE_ROOTS
from questions import linked

# Independently specified principal parts. The same particle combines with
# regular and strong stems, including an -ieren verb without ge-.
FORMS = {
    'laufen': ('läuft', 'gelaufen'), 'rennen': ('rennt', 'gerannt'),
    'springen': ('springt', 'gesprungen'), 'schwimmen': ('schwimmt', 'geschwommen'),
    'reiten': ('reitet', 'geritten'), 'rollen': ('rollt', 'gerollt'),
    'wandern': ('wandert', 'gewandert'), 'radeln': ('radelt', 'geradelt'),
    'eilen': ('eilt', 'geeilt'), 'schlendern': ('schlendert', 'geschlendert'),
    'spazieren': ('spaziert', 'spaziert'), 'fahren': ('fährt', 'gefahren'),
    'fliegen': ('fliegt', 'geflogen'), 'gehen': ('geht', 'gegangen'),
    'schleichen': ('schleicht', 'geschlichen'), 'reisen': ('reist', 'gereist'),
}
ROUTES = {
    'vorbei': 'laufen rennen springen schwimmen reiten rollen wandern radeln eilen schlendern spazieren',
    'entgegen': 'gehen laufen rennen fahren fliegen eilen springen reiten schwimmen',
    'hinterher': 'gehen rennen fahren fliegen eilen springen reiten schwimmen reisen',
    'nach': 'laufen rennen fahren fliegen eilen reiten reisen schwimmen',
    'herein': 'gehen laufen rennen fahren fliegen schleichen springen rollen',
    'hinaus': 'laufen rennen fahren fliegen schleichen springen rollen',
    'heraus': 'gehen laufen rennen fahren fliegen schleichen rollen',
    'hinein': 'laufen rennen fliegen schleichen springen rollen',
    'umher': 'laufen rennen fahren fliegen wandern reiten',
    'weiter': 'rennen wandern schwimmen reiten radeln',
    'weg': 'schwimmen reiten',
    'zurück': 'rennen schwimmen reiten wandern radeln',
}
TARGETS = {}
BAD = []
for particle, verbs in ROUTES.items():
    participant = particle in ('nach', 'hinterher', 'entgegen')
    phrase = 'dem Mann ' if participant else 'am Haus ' if particle == 'vorbei' else ''
    for verb in verbs.split():
        finite, participle = FORMS[verb]
        obj = 'd-' if participant else ''
        predicate = f'_{particle}+{verb}_v_n-{obj}sein_rel'
        for text, perf in ((f'Er {finite} {phrase}{particle}.', False),
                           (f'Er ist {phrase}{particle}{participle}.', True),
                           (f'Ich sehe, dass er {phrase}{particle}{finite}.', False)):
            TARGETS[text] = predicate, participant, perf
        BAD.append(f'Er hat {phrase}{particle}{participle}.')
        if participant:
            BAD.append(f'Er ist den Mann {particle}{participle}.')
        elif particle == 'vorbei':
            BAD.append(f'Er ist an mich {particle}{participle}.')
KEEP = ['Die Pause ist vorbei.', 'Die Zeit ist längst vorbei.',
        'Er ist an mir vorbeigegangen.', 'Er geht an den Tisch.',
        'Er ist an die Tür gelaufen.', 'Er hat das Auto gefahren.',
        'Ich will das Auto in die Garage gefahren haben.',
        'Er ist vor der Tür stehen geblieben.', 'Er ist am Haus vorbeigefahren.']
for stem in ('stehen', 'sitzen', 'liegen', 'hängen', 'stecken', 'bestehen'):
    subject = 'Das Gesetz' if stem == 'bestehen' else 'Er'
    for text, perfect in ((f'{subject} bleibt {stem}.', False),
                          (f'{subject} ist {stem} geblieben.', True),
                          (f'{subject} will {stem} bleiben.', False)):
        TARGETS[text] = f'_{stem}+bleiben_v_n-sein_rel', False, perfect
    BAD.append(f'{subject} hat {stem} geblieben.')
BAD.extend(['Er ist stehen geblieben worden.', 'Er ist laufen geblieben.',
            'Er ist liegen gegangen geblieben.'])
SENTENCES = [*TARGETS, *BAD, *KEEP]


def run(parse, ace, image):
    rows = parse(ace, image, SENTENCES, roots=SENTENCE_ROOTS, trees=True)
    for text, items in zip(SENTENCES, rows):
        if text in TARGETS:
            predicate, dat, perf = TARGETS[text]
            if not any(predicate in r and (not perf or ' sein-aux-gen ' in r)
                       and (not dat or linked(r, predicate, 'ARG2', '_mann_n_rel'))
                       for r in items):
                yield f'{text} Missing particle or participant {predicate}.'
        elif bool(items) != (text in KEEP):
            yield f'{text} Check auxiliary, case or independent construction.'
