"""Test path extent, named courses, affected objects and postpositions separately."""
from coord_root import SENTENCE_ROOTS
from questions import linked


VERBS = {
    'laufen': ('läuft', 'gelaufen'), 'rennen': ('rennt', 'gerannt'),
    'fliegen': ('fliegt', 'geflogen'), 'gehen': ('geht', 'gegangen'),
    'rollen': ('rollt', 'gerollt'), 'schwimmen': ('schwimmt', 'geschwommen'),
    'wandern': ('wandert', 'gewandert'),
}
DISTANCE = {}
BAD = []
for lemma, (third, part) in VERBS.items():
    for measure, unit in [('einen Kilometer', 'kilometer'), ('drei Meter', 'meter')]:
        for text in (f'Er {third} {measure}.', f'Er ist {measure} {part}.',
                     f'{measure[0].upper()}{measure[1:]} {third} er.'):
            # Laufen also admits a race course as an argument, including
            # promotion in the eventive passive. Check that frame below.
            DISTANCE[text] = ('_laufen_v_n-a_rel' if lemma == 'laufen' else
                              f'_{lemma}_v_n-sein_rel'), f'_{unit}_n_rel'
    BAD.extend([f'Er ist ein Kilometer {part}.', f'Er ist drei Metern {part}.'])
for verb in ('lacht', 'schläft', 'träumt', 'wartet'):
    BAD.extend([f'Er {verb} einen Kilometer.', f'Er {verb} drei Meter.'])
for verb in ('läuft', 'wandert', 'geht'):
    BAD.extend(f'Er {verb} {np}.' for np in ('das Buch', 'den Mann', 'das Haus', 'den Hund'))
# A length can be a nominal predicate of a previously mentioned
# road. Such a reading never describes movement of the subject.
IDENTITY = ['Er ist drei Kilometer ruhig.', 'Er ist drei Meter in Berlin.']
for modal in ('kann', 'will', 'muss'):
    BAD.append(f'Er {modal} drei Meter schlafen.')
    DISTANCE[f'Er {modal} drei Meter springen.'] = '_springen_v_n-sein_rel', '_meter_n_rel'
BAD.extend(['Er ist drei Meter Lehrer.', 'Es regnet drei Meter.',
            'Er wird drei Meter schlafen.', 'Er hat drei Meter geschlafen.', 'Er läuft zwei Euro.', 'Er ist drei Kilo gelaufen.',
            'Er ist drei Euro gelaufen.', 'Er wandert einen Rekord.',
            'Er schläft eine Bestzeit.', 'Er läuft drei Liter.',
            'Er läuft die Hoffnung.', 'Er läuft eine Million Euro.',
            'Er ist das Buch gelaufen.', 'Er ist die Tür gelaufen.',
            'Er ist einen Apfel gelaufen.', 'Er hat den Weg gegangen.',
            'Er hat nach Berlin gewandert.', 'Er schläft vorbei.', 'Er liest vorbei.',
            'Er geht an den Tisch vorbei.', 'Er geht an den Mann vorbei.',
            'Er ist an mich vorbeigegangen.', 'Der Ball hat in den Garten gerollt.'])
COURSES = {
    'Er geht eine Bestzeit.': ('_gehen_v_n-a-sein_rel', '_bestzeit_n_rel'),
    'Er läuft einen Rekord.': ('_laufen_v_n-a_rel', '_rekord_n_rel'),
    'Er ist die Strecke gelaufen.': ('_laufen_v_n-a_rel', '_strecke_n_rel'),
    'Er hat die Strecke gelaufen.': ('_laufen_v_n-a_rel', '_strecke_n_rel'),
    'Er ist den Marathon gelaufen.': ('_laufen_v_n-a_rel', '_marathon_n_rel'),
    'Er ist den langen Weg gegangen.': ('_gehen_v_n-a-sein_rel', '_weg-n_n_rel'),
    'Er ist eine lange Strecke gewandert.': ('_wandern_v_n-a-sein_rel', '_strecke_n_rel'),
    'Er ist eine Runde gelaufen.': ('_laufen_v_n-a_rel', '_runde-route_n_rel'),
    'Er hat den Ball gerollt.': ('_rollen_v_n-a-haben_rel', '_ball_n_rel'),
}
WAYPOINTS = ['An der Tür vorbei geht die Frau.',
             'Sie ist an der Tür vorbei ins Haus gegangen.']
KEEP = ['Er ist zwei Kilometer weit gelaufen.', 'Er läuft zwei Kilometer schnell.',
        'Er ist eine Stunde gelaufen.', 'Er hat die Schuhe kaputt gelaufen.',
        'Er hat sich warm gelaufen.', 'Die Strecke wird gelaufen.',
        'Er ist an mir vorbeigegangen.', 'Die Zeit geht vorbei.',
        'Er geht vorbei.', 'Er ist vorbeigegangen.', 'Er will am Haus vorbeigehen.',
        'Die Zeit ist vorbei.', 'Er geht an den Tisch.', 'Der Ball ist in den Garten gerollt.']
# A pronominal course ("den Weg ... ihn") can combine with a goal.
# The dative idiom selects a PP instead. The noun remains available
# with a different, literal predicate of physical contact.
KEEP.extend([
    'Er geht den Weg.', 'Er geht ihn.', 'Er geht ihn auf den Berg.',
    'Er geht den Weg auf den Berg.', 'Er geht ihn in die Stadt.',
    'Er geht den Weg in die Stadt.', 'Er läuft den Marathon in die Stadt.',
    'Er geht ihm auf die Nerven.', 'Sie geht mir auf die Nerven.',
    'Das geht mir auf die Nerven.', 'Sie drückt auf den Nerv.',
])
BAD.extend([
    'Er geht ihn auf die Nerven.', 'Er geht den Mann auf die Nerven.',
    'Er geht ihn auf das Gemüt.', 'Er läuft ihn auf die Nerven.',
    'Er geht ihn auf die Psyche.',
])
SENTENCES = [*IDENTITY, *DISTANCE, *COURSES, *WAYPOINTS, *BAD, *KEEP]


def run(parse, ace, image):
    rows = parse(ace, image, SENTENCES, roots=SENTENCE_ROOTS, trees=True)
    for text, items in zip(SENTENCES, rows):
        if text in IDENTITY:
            if any('distance_rel' in r or ' sein-kopula-np ' not in r for r in items):
                yield f'{text} A nominal length was read as a movement.'
            continue
        if bool(items) != (text not in BAD):
            yield f'{text} Unexpected acceptance or rejection.'
            continue
        if text in DISTANCE:
            if any('distance_rel' in r and not linked(r, 'distance_rel', 'ARG1', DISTANCE[text][0])
                   for r in items):
                yield f'{text} Wrong attachment of the measured distance.'
            verb, unit = DISTANCE[text]
            if verb == '_laufen_v_n-a_rel':
                if not any(linked(r, verb, 'ARG2', unit) for r in items):
                    yield f'{text} Missing measured course.'
            elif not any(linked(r, 'distance_rel', 'ARG1', verb) and
                         linked(r, 'distance_rel', 'ARG2', unit) for r in items):
                yield f'{text} Missing distance relation.'
        if text in COURSES:
            verb, course = COURSES[text]
            if not any(linked(r, verb, 'ARG2', course) for r in items):
                yield f'{text} Missing argument of {verb}.'
        if text in WAYPOINTS and not any(linked(r, '_an-vorbei_p_rel', 'ARG1', '_gehen_v_n-sein_rel')
                                         and linked(r, '_an-vorbei_p_rel', 'ARG2', '_an_p_loc_rel')
                                         for r in items):
            yield f'{text} Missing circumposition.'
