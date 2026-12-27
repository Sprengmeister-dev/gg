"""Postnominal labels identify referents without changing their case."""
from coord_root import SENTENCE_ROOTS
from coord_series import predicates

HOSTS = {
    'Das Haus Nummer zwei ist alt.': '_haus_n_rel',
    'Er sieht das Haus Nummer zwei.': '_haus_n_rel',
    'Er steht vor dem Haus Nummer eins.': '_haus_n_rel',
    'Das Fenster des Hauses Nummer zwei ist offen.': '_haus_n_rel',
    'Der Spieler Nummer sieben kommt.': '_spieler_n_rel',
    'Sie sieht den Spieler Nummer sieben.': '_spieler_n_rel',
    'Sie hilft dem Spieler Nummer sieben.': '_spieler_n_rel',
    'Die alte Tür Nummer 1 ist offen.': '_tür_n_rel',
    'Das Haus Nr. 2 ist alt.': '_haus_n_rel',
}
OTHER = ['Nummer zwei ist klein.', 'Die Nummer zwei ist klein.', 'Kapitel zwei ist interessant.']
BAD = [
    'Das Haus Nummer ist alt.', 'Das Haus Nummer zweier ist alt.',
    'Das Haus Nummer zweiten ist alt.', 'Das Haus Nummer 1 sind alt.',
    'Die Häuser Nummer 1 ist alt.', 'Das Haus Kapitel zwei ist alt.',
    'Das Haus Haus zwei ist alt.', 'Die Frau Tür zwei kommt.',
    'Er sieht der Spieler Nummer zwei.', 'Er hilft den Spieler Nummer zwei.',
    'Er sieht den Spieler Nummer.', 'Das Haus Nummer zwei Nummer drei ist alt.',
    'Der Mann Nummer zwei schlafen.',
]
SENTENCES = [*HOSTS, *OTHER, *BAD]


def linked(row, noun):
    rels = list(predicates(row))
    links = [r for r in rels if r['name'] == 'serial_label_rel']
    if len(links) != 1:
        return False
    ref, label = links[0]['ARG1'], links[0]['ARG2']
    return (any(r['name'] == noun and r['ARG0'] == ref for r in rels)
            and any(r['name'] == '_nummer_n_rel' and r['ARG0'] == label for r in rels)
            and any(m['name'] == 'unspec_mod_rel' and m['ARG1'] == label
                    and any(c['name'] == 'card_rel' and c['ARG1'] == m['ARG2'] for c in rels)
                    for m in rels))


def run(parse, ace, image):
    rows = parse(ace, image, SENTENCES, roots=SENTENCE_ROOTS, trees=True)
    for text, readings in zip(SENTENCES, rows):
        if bool(readings) != (text not in BAD):
            yield f'{text} Unexpected acceptability.'
        elif text in HOSTS and not any(linked(r, HOSTS[text]) for r in readings):
            yield f'{text} Expected a numeral linked to the labelled noun.'
        elif text in OTHER and any('serial_label_rel' in r for r in readings):
            yield f'{text} Spurious secondary label.'
