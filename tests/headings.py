"""Test attachment, the destination or source argument and its case."""
from questions import linked

DIRECTION = {
    'Er geht in Richtung Bahnhof.': ('in-direction-label', '_bahnhof_n_rel'),
    'Er geht in Richtung des Bahnhofs.': ('in-direction-gen', '_bahnhof_n_rel'),
    'Er geht in Richtung Berlin.': ('in-direction-name', 'named_rel'),
    'Er geht Richtung Berlin.': ('direction-name', 'named_rel'),
    'Er geht Richtung Bahnhof.': ('direction-label', '_bahnhof_n_rel'),
}
SOURCE = {
    'Er schläft laut Polizei.': '_polizei_n_rel',
    'Laut Polizei schläft er.': '_polizei_n_rel',
    'Laut der Polizei schläft er.': '_polizei_n_rel',
    'Laut einem Bericht schläft er.': '_bericht_n_rel',
    'Laut eines Berichts schläft er.': '_bericht_n_rel',
    'Laut Bericht schläft er.': '_bericht_n_rel',
    'Laut Studie schläft er.': '_studie_n_rel',
    'Er schläft laut dem Arzt.': '_arzt_n_rel',
    'Er schläft laut des Arztes.': '_arzt_n_rel',
}
INVALID = [f'Er fährt in Richtung {np}.' for np in
           ('Mann', 'Buch', 'Peter', 'dem Bahnhof', 'den Bahnhof', 'das Haus', 'ein Hund')] + [
    'Er fährt in richtung Berlin.', 'Er fährt Richtung berlin.', 'Er fährt richtung Berlin.',
    'Er fährt in Richtung.', 'Er fährt Richtung.', 'Er fährt in Richtung, Berlin.',
    'Er fährt in Richtung Berlin', 'Er fährt Richtung dem Bahnhof.',
    'Er schläft laut den Arzt.', 'Er schläft laut Hund.', 'Er schläft laut Buch.',
]
CONTROL = ['Die Farbe ist in.', 'Er singt laut.', 'Er kennt die Richtung.',
           'Er geht in diese Richtung.', 'Er geht in der falschen Richtung.']
SENTENCES = [*DIRECTION, *SOURCE, *INVALID, *CONTROL]


def check(rows):
    for text, readings in zip(SENTENCES, rows):
        if text in INVALID:
            if readings:
                yield f'{text} Unexpected destination or source.'
            continue
        if not readings:
            yield f'{text} No reading.'
        for row in readings:
            if text in DIRECTION:
                lexeme, target = DIRECTION[text]
                if not (lexeme + ' ' in row and '"_in_a_rel"' not in row
                        and linked(row, '_richtung_p_dir_rel', 'ARG1', '_gehen_v_n-sein_rel')
                        and linked(row, '_richtung_p_dir_rel', 'ARG2', target)):
                    yield f'{text} Incorrect direction.'
            elif text in SOURCE:
                if not (linked(row, '_laut_p_rel', 'ARG1', '_schlafen_v_n-haben_rel')
                        and linked(row, '_laut_p_rel', 'ARG2', SOURCE[text])):
                    yield f'{text} Incorrect source.'
            elif '"_laut_p_rel"' in row or '"_richtung_p_dir_rel"' in row:
                yield f'{text} Spurious preposition.'
