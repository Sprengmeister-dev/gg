"""Bound measure readings must select an appropriate dimension and content."""
from coord_root import SENTENCE_ROOTS
from questions import linked


LINKS = {
    'Er erhält 500 Euro Preisgeld.': ('monetary-content', 'euro_n_currency', 'preisgeld'),
    'Fünf Euro Preisgeld reicht.': ('monetary-content', 'euro_n_currency', 'preisgeld'),
    'Fünf Euro Preisgeld reichen.': ('monetary-content-subject', 'euro_n_currency', 'preisgeld'),
    'Er hat eine Menge Wasser.': ('indefinite-quantity-mass', 'menge_n', 'wasser'),
    'Er arbeitet mit einer Menge kaltem Wasser.': ('indefinite-quantity-mass', 'menge_n', 'wasser'),
    'Eine Menge Kinder spielen.': ('indefinite-quantity-count', 'menge_n', 'kind'),
    'Eine Menge Kinder spielt.': ('indefinite-quantity-subject', 'menge_n', 'kind'),
    'Ein Stück Arbeit bleibt.': ('abstract-portion', 'stück_n', 'arbeit'),
    'Zwei Meter Höhe reicht.': ('spatial-content', 'meter_n', 'höhe'),
    'Zwei Meter Höhe reichen.': ('spatial-content-subject', 'meter_n', 'höhe'),
    'Er hat drei Jahre Online-Dienst.': ('duration-nbar', 'jahr_n', 'dienst'),
    'Er hat drei Jahre Kunden-Dienst.': ('duration-nbar', 'jahr_n', 'dienst'),
    'Er hat 20 Jahre Garantie.': ('duration-nbar', 'jahr_n', 'garantie'),
}
VALID = {
    'Er erhält 500 Euro Betriebsrente.': 'monetary-content',
    'Er zahlt zwei Euro Steuern.': 'monetary-content',
    'Er zahlt fünf Euro Gebühren.': 'monetary-content',
    'Er hat 20 Euro Verluste.': 'monetary-content',
    'Er bekommt fünf Dollar Preisgeld.': 'monetary-content',
    'Er bekommt zwei Millionen Euro Preisgeld.': 'monetary-content',
    'Er hat fünf Jahre Parteimitgliedschaft.': 'duration-nbar',
    'Er fliegt in 500 Metern Höhe.': 'spatial-content',
    'Sie hat fünf Meter roten Stoff.': 'spatial-content',
    'Er hat fünf Meter roten Stoff.': 'spatial-content',
    'Er hat zwei Meter Seil.': 'spatial-content',
    'Er hat zwei Meter Garn.': 'spatial-content',
    'Er hat zwei Meter Schlauch.': 'spatial-content',
    'Er hat zwei Meter Tuch.': 'spatial-content',
    'Sie hat fünf Meter Stoff.': 'spatial-content',
    'Er hat zwei Meter Kabel.': 'spatial-content',
    'Er hat drei Meter Schnur.': 'spatial-content',
    'Sie hat zehn Meter Draht.': 'spatial-content',
    'Er hat ein Stück Freiheit.': 'abstract-portion',
    'Er hat jede Menge Bücher.': 'indefinite-quantity-count',
}
# The lexical head, including inside a compound, must license the measure.
BOUND_HEADS = {
    'Sie hat fünf Meter roten Stoff.': 'stoff-n-length-material',
    'Sie hat fünf Meter Stoff.': 'stoff-n-length-material',
    'Er hat zwei Meter Kabel.': 'kabel-n-length-material',
    'Er hat drei Jahre Online-Dienst.': 'dienst-n-time-measure',
    'Er hat drei Jahre Kunden-Dienst.': 'dienst-n-time-measure',
    'Er erhält 500 Euro Betriebsrente.': 'rente-n-money-measure',
}
INVALID = [
    'Er hat drei Jahre Online-Archiv.', 'Er zahlt fünf Euro Online-Archiv.',
    'Er zahlt fünf Euro Online-Buch.', 'Er zahlt fünf Euro Online-Dienst.',
    'Er hat drei Jahre Online-Bank.', 'Er hat drei Jahre Online-Buch.',
    'Er hat fünf Meter rotes Buch.', 'Er hat fünf Meter roten Wein.',
    # Use unambiguous nominative Er. With Sie an accusative object
    # can be fronted and roter Stoff can supply the subject.
    'Er hat fünf Euro roten Stoff.', 'Er hat fünf Meter roter Stoff.',
    'Er hat fünf Meter rotem Stoff.', 'Er hat fünf Meter Stoffe.',
    'Er bekommt fünf Meter Preisgeld.', 'Er bekommt fünf Prozent Preisgeld.',
    'Er bekommt fünf Euro Wasser.', 'Er hat fünf Euro Buch.', 'Er hat zehn Jahre Höhe.',
    'Er sieht einen Euro Höhe.', 'Er hat zehn Meter Buch.', 'Er hat fünf Euro Arbeit.',
    'Er sieht ein Stück Kind.', 'Er hat eine Menge Haus.', 'Er sieht eine Menge Kind.',
    'Eine Menge Wasser sind da.', 'Er arbeitet mit einer Menge kaltes Wasser.',
    'Er kommt mit einer Menge Kinder.', 'Er sieht eine Menge den Mann.',
]
# Independent genitive parses are outside the scope of this construction.
OTHER = ['Er hat eine Menge fünf Bücher.', 'Er sieht eine Menge fünf Kinder.',
         'Er hat eine Menge der Kinder.', 'Er hat eine Menge Berlin.']
# Bare plurals must not borrow a lexical sense that still needs a measure.
ORDINARY = [
    'Der Mann nimmt keine Rücksicht auf Verluste.', 'Er macht Gewinne.',
    'Er macht Verluste.', 'Er zahlt Steuern.', 'Er zahlt hohe Steuern.',
    'Er zahlt Gebühren.', 'Sie zahlen Zinsen.', 'Er hat Jahre gewartet.',
    'Er verliert Punkte.', 'Die Kinder schlafen.',
]
# Do not require a pragmatically unlikely reading, but if present
# its nominative material must be the subject of haben.
FRONTED = 'Sie hat fünf Meter roter Stoff.'
SENTENCES = [*LINKS, *VALID, *INVALID, *OTHER, *ORDINARY, FRONTED]


def run(parse, ace, image):
    rows = parse(ace, image, SENTENCES, roots=SENTENCE_ROOTS, trees=True)
    for text, readings in zip(SENTENCES, rows):
        if text in BOUND_HEADS:
            for row in readings:
                rules = (' duration-nbar ', ' monetary-content ', ' spatial-content ')
                if any(rule in row for rule in rules) and f' {BOUND_HEADS[text]} ' not in row:
                    yield f'Ordinary head acquired a measure reading in {text}'
        if text == FRONTED:
            for row in readings:
                if not (linked(row, '_haben_v_n-a-haben_rel', 'ARG1', '_stoff_n_rel')
                        and linked(row, '_haben_v_n-a-haben_rel', 'ARG2', '_pron_n_ppro_rel')):
                    yield f'Incorrect case assignment in {text}'
        elif text in INVALID:
            if readings:
                yield f'Unexpected measure: {text}'
        elif text in ORDINARY:
            if not readings:
                yield f'Missing ordinary plural: {text}'
            if any('-measured-p-g ' in row for row in readings):
                yield f'Unlicensed measurement without a unit: {text}'
        elif text in OTHER:
            if any(' indefinite-quantity-' in row for row in readings):
                yield f'Duplicate or unlicensed quantity: {text}'
        elif text in VALID:
            if not any(f' {VALID[text]} ' in row for row in readings):
                yield f'Missing {VALID[text]}: {text}'
        else:
            rule, unit, content = LINKS[text]
            if not any(f' {rule} ' in row
                       and linked(row, 'unspec_mod_rel', 'ARG1', f'_{content}_n_rel')
                       and linked(row, 'unspec_mod_rel', 'ARG2', f'_{unit}_rel')
                       for row in readings):
                yield f'Missing {rule} or incorrect semantic roles: {text}'
