"""Bare arguments, selected prepositions, modifier scope and Herz inflection."""
from coord_root import SENTENCE_ROOTS
from pnc import quantified
from questions import linked

FREE = {
    'Er sucht Asyl.': 'asyl', 'Er leistet Hilfestellung.': 'hilfestellung',
    'Er hat gute Laune.': 'laune', 'Er isst Nahrung.': 'nahrung',
    'Er verlangt Zugang.': 'zugang', 'Er hat Zugriff.': 'zugriff',
    'Er bekommt Zulauf.': 'zulauf', 'Er bekommt Zuwachs.': 'zuwachs',
    'Er zahlt mit Bargeld.': 'bargeld', 'Er zeigt Unverständnis.': 'unverständnis',
    'Er leistet Schadenersatz.': 'schadenersatz', 'Er macht Stimmung.': 'stimmung',
    'Er betreibt Missbrauch.': 'missbrauch', 'Es herrscht Stillstand.': 'stillstand',
    'Er fordert Zugang zu den Daten.': 'zugang', 'Es droht Gefahr.': 'gefahr',
    'Er hat schlechte Stimmung.': 'stimmung', 'Er sucht Unterkunft.': 'unterkunft',
}
PP = {
    'Er ist in Gefahr.': ('in_p_state', 'gefahr', None),
    'Er ist in Lebensgefahr.': ('in_p_state', 'lebensgefahr', None),
    'Er ist außer Gefahr.': ('außer_p_state', 'gefahr', None),
    'Das Kind ist in großer Gefahr.': ('in_p_state', 'gefahr', 'groß'),
    'Er schwebt in Gefahr.': ('in_p_condition', 'gefahr', None),
    'Er ist in Stimmung.': ('in_p_state', 'stimmung', None),
    'Er ist in guter Stimmung.': ('in_p_state', 'stimmung', 'gut'),
    'Er ist in sehr guter Stimmung.': ('in_p_state', 'stimmung', 'gut'),
    'Er war in schlechter Stimmung.': ('in_p_state', 'stimmung', 'schlecht'),
    'Er arbeitet in guter Stimmung.': ('in_p_condition', 'stimmung', 'gut'),
    'Er gerät in schlechte Stimmung.': ('geraten_v_n-in-sein', 'stimmung', 'schlecht'),
    'Er gerät in große Gefahr.': ('geraten_v_n-danger-sein', 'gefahr', 'groß'),
    'Er klagt über Missbrauch.': ('klagen_v_n-über-haben', 'missbrauch', None),
    'Er spricht über schweren Missbrauch.': ('sprechen_v_n-über-haben', 'missbrauch', 'schwer'),
}
HEART = [
    'Das Herz schlägt.', 'Die Herzen schlagen.', 'Er hilft dem Herzen.', 'Er hilft dem Herz.',
    'Die Farbe des Herzens ist rot.', 'Die Farbe des Herzes ist rot.', 'Er sieht die Herzen.',
    'Die Herzen der Kinder schlagen.', 'Er hat ein großes Herz.', 'Das Herz des Mannes schlägt.',
    'Er wohnt im Herzen der Stadt.', 'Die Stadt liegt im Herzen Europas.',
]
KEEP = [
    'Er trinkt roten und sie weißen.', 'Er trinkt roten und sie trinkt weißen.',
    'Er wohnt in der großen.', 'Er spricht über die kleinen.', 'Er spricht über drei.',
    'Er spricht über schwere Fälle.', 'Er hat die Stimmung beschrieben.',
    'Er bringt das Kind in Gefahr.', 'Er spricht über den Missbrauch.',
    'Er fehlt wegen Missbrauchs.', 'Er fehlt wegen schweren Missbrauchs.',
    'Er kauft Kleidung.', 'Er ist in guter Laune.', 'Er gerät in Lebensgefahr.',
]
BAD = [
    'Er ist in großem Gefahr.', 'Er ist in große Gefahr.', 'Er arbeitet in gute Stimmung.',
    'Er ist in gutem Stimmung.', 'Er ist in guten Stimmung.', 'Er gerät in großer Gefahr.',
    'Er spricht über schwere Missbrauch.', 'Er spricht über schwerem Missbrauch.',
    'Er spricht über schweren Missbrauchs.', 'Der Herz schlägt.', 'Die Herz schlägt.',
    'Das Herzen schlägt.', 'Die Herzen schlägt.', 'Die Herz schlagen.',
    'Er kennt das Herzen.', 'Er sieht den Herz.', 'Er sieht das herz.',
]
SENTENCES = [*FREE, *PP, *HEART, *KEEP, *BAD]


def connected(row, relation, noun, adjective):
    target = f'_{noun}_n_rel'
    return (quantified(row, target) and linked(row, f'_{relation}_rel', 'ARG2', target)
            and (not adjective or linked(row, f'_{adjective}_a_rel', 'ARG1', target))
            and 'empty-noun-modifier-rule' not in row)


def run(parse, ace, image):
    output = parse(ace, image, SENTENCES, roots=SENTENCE_ROOTS, trees=True)
    for text, rows in zip(SENTENCES, output):
        if text in BAD:
            if rows:
                yield f'{text} Unexpected complete sentence'
        elif not rows:
            yield f'{text} No sentence analysis'
        elif text in FREE and not any(quantified(r, f'_{FREE[text]}_n_rel') for r in rows):
            yield f'{text} Missing bare quantification'
        elif text in PP and (len(rows) != 1 or not connected(rows[0], *PP[text])):
            yield f'{text} Expected one connected reading'
        elif text in HEART and not any('"_herz_n_rel"' in r for r in rows):
            yield f'{text} Missing Herz'
