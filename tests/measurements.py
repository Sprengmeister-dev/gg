"""A physical unit supplies a measure, not a duration or a dative judge."""
import re

DEGREE = {
    'Es war weniger als 20 Grad warm.': 'warm',
    'Das Wasser ist mehr als 25 Grad Celsius warm.': 'warm',
    'Es ist 22 Grad warm.': 'warm',
    'Es war mehr als 20 Grad warm.': 'warm',
    'Es wird 22 Grad warm.': 'warm',
    'Es ist 20 Grad kalt.': 'kalt',
    'Das Wasser ist 20 Grad warm.': 'warm',
    'Das Wasser wird 20 Grad warm.': 'warm',
    'Das Wasser ist 20 Grad Celsius warm.': 'warm',
    'Das Wasser ist 20 Grad heiß.': 'heiß',
}
MEASURES = {
    'Das Thermometer zeigt 27 Grad.': '_grad_n_rel',
    'Das Thermometer zeigt 27 Grad Celsius.': '_grad+celsius_n_rel',
    'Er misst 20 Grad Fahrenheit.': '_grad+fahrenheit_n_rel',
    'Er hat 20 Grad gemessen.': '_grad_n_rel',
    'Die Temperatur liegt bei 20 Grad.': '_grad_n_rel',
    'Die Temperatur liegt zwischen 20 und 25 Grad.': '_grad_n_rel',
    'Die Temperaturen steigen auf 20 Grad.': '_grad_n_rel',
    'Er hat 20 Kilo gekauft.': '_kilo_n_rel',
    'Er misst 20 Gramm.': '_gramm_n_rel',
    'Er misst 20,5 Grad.': '_grad_n_rel',
    'Der Winkel beträgt 90 Grad.': '_grad_n_rel',
    '20 Grad sind warm.': '_grad_n_rel',
    'Es sind 20 Grad möglich.': '_grad_n_rel',
}
OTHER = ['Er arbeitet mehr als drei Männer.', 'Er arbeitet weniger als der Mann.',
         'Er läuft schneller als der Mann.', 'Er zahlt mehr als 20 Euro.',
         'Drei Meter sind weniger als vier Meter.', 'Er schläft 20 Tage.', 'Er schläft 20 Minuten.', 'Das Wasser ist kalt.',
         'Es ist mir zu kalt.', 'Er sieht den Grad der Gefahr.', 'Peter hilft Celsius.']
INVALID = [
    'Es ist 20 Grad müde.', 'Es ist 12 Grad grün.', 'Er ist 20 Grad alt.',
    'Das Wasser ist 20 Kilo warm.', 'Das Wasser ist 20 Grad müde.',
    'Das Wasser ist 20 Grad nass.', 'Er schläft 20 Grad.', 'Er schläft 20 Gramm.',
    'Er schläft 20 Kilo.', 'Er kauft 20 Grad Bücher.', 'Das Wasser ist 20 Geld warm.',
    'Das Wasser ist 20 Grad, warm.', 'Es ist 20 Grad 30 Grad warm.', 'Er misst Grad.',
]
SENTENCES = [*DEGREE, *MEASURES, *OTHER, *INVALID]


def measured(row, adjective):
    link = re.search(r'"measure_degree_rel"<[^>]+> LBL: (h\d+) ARG1: (e\d+) .*?ARG2: (x\d+) ', row)
    if not link:
        return False
    label, event, quantity = link.groups()
    return (re.search(fr'"_{adjective}_a[^"]*"<[^>]+> LBL: {label} [^\]]*?ARG0: {event} ', row)
            and re.search(fr'"_grad[^"]*_n_rel"<[^>]+> LBL: h\d+ ARG0: {quantity} ', row)
            and re.search(fr'card_rel<[^>]+> LBL: h\d+ CARG: "\d+" ARG1: {quantity} ', row))


def check(rows):
    for text, readings in zip(SENTENCES, rows):
        if text in INVALID:
            if readings:
                yield f'{text} Unexpected quantity analysis.'
            continue
        if not readings:
            yield f'{text} Missing analysis.'
        for row in readings:
            if text == 'Er zahlt mehr als 20 Euro.' and ' more-subject ' in row:
                yield f'{text} Currency interpreted as paying subject.'
            if text in DEGREE and not measured(row, DEGREE[text]):
                yield f'{text} Expected property, degree and cardinal linked in the MRS.'
                break
            if text in MEASURES and MEASURES[text] not in row:
                yield f'{text} Missing unit {MEASURES[text]}.'
                break
            if text not in OTHER and any(x in row for x in ('unspec_temp_rel', 'clock_time', '--TEMPERATURE:')):
                yield f'{text} Spurious time or leaked feature.'
                break
