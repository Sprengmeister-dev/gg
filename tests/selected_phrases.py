"""Case and selection of bare PP heads, with direct predicate-argument checks."""
from coord_root import SENTENCE_ROOTS
from questions import linked

ROLES = {
    'Er fährt in Fahrtrichtung München.': ('_richtung_p_dir_rel', 'ARG2', 'named_rel'),
    'Er fährt auf Höhe des Bahnhofs.': ('_auf+höhe_p_loc_rel', 'ARG2', '_bahnhof_n_rel'),
    'Er fährt auf Höhe von München.': ('_auf+höhe_p_loc_rel', 'ARG2', 'named_rel'),
    'Er geht an Land.': ('_an_p_land_rel', 'ARG2', '_land_n_rel'),
    'Er ist an Land.': ('_an_p_land_rel', 'ARG2', '_land_n_rel'),
    'Er springt von Bord.': ('_von_p_bord_rel', 'ARG2', '_bord_n_rel'),
    'Das Auto ist außer Kontrolle geraten.': (
        '_geraten_v_n-loss-control-sein_rel', 'ARG2', '_kontrolle_n_rel'),
    'Er bringt den Mann zu Fall.': ('_bringen_v_n-a-fall-haben_rel', 'ARG2', '_mann_n_rel'),
    'Er hat den Mann zu Fall gebracht.': ('_bringen_v_n-a-fall-haben_rel', 'ARG3', '_fall_n_rel'),
    'Er setzt die Frau in Szene.': ('_setzen_v_n-a-scene-haben_rel', 'ARG2', '_frau_n_rel'),
    'Er hat die Frau in Szene gesetzt.': ('_setzen_v_n-a-scene-haben_rel', 'ARG3', '_szene_n_rel'),
    'Er setzt sich in Szene.': ('_setzen_v_n-scene-refl-haben_rel', 'ARG2', '_szene_n_rel'),
    'Er hat das zu Protokoll gegeben.': (
        '_geben_v_n-a-record-haben_rel', 'ARG3', '_protokoll_n_rel'),
    'Er gibt zu Protokoll, dass die Frau schläft.': (
        '_geben_v_n-record-s-haben_rel', 'ARG2', '_protokoll_n_rel'),
}
KEEP = [
    'Er fährt in Fahrtrichtung der Schule.', 'Er fährt in Fahrtrichtung Innenstadt.',
    'In Fahrtrichtung Berlin steht ein Auto.', 'Er fährt auf Höhe Berlin.',
    'Auf Höhe der Brücke steht ein Mann.', 'Er fährt auf Höhe der Schule.',
    'Ein Unfall auf Höhe der Schule passiert.', 'Er lebt an Land.', 'Das Schiff fährt an Land.',
    'Er wohnt auf dem Land.', 'Er ist von Bord gegangen.', 'Er kommt von Bord.',
    'Das Auto gerät außer Kontrolle.', 'Das Auto geriet außer Kontrolle.',
    'Das Auto ist außer Kontrolle.', 'Die Lage ist unter Kontrolle.', 'Er gerät in Gefahr.',
    'Das Kind gerät in Not.', 'Das Kind geriet in Not.', 'Das Kind ist in Not geraten.',
    'Das Kind ist in Not.', 'Sie hilft den Menschen in Not.', 'Er bringt ihn in Not.',
    'Der Mann wird zu Fall gebracht.', 'Er brachte den Mann zu Fall.',
    'Sie setzt ihn in Szene.', 'Ich setze mich in Szene.', 'Sie hat sich in Szene gesetzt.',
    'Die Frau wird in Szene gesetzt.', 'Er gibt das zu Protokoll.', 'Er gab das zu Protokoll.',
    'Der Mann gab zu Protokoll, dass er müde ist.', 'Er hat zu Protokoll gegeben, dass er schläft.',
    'Er liest das Protokoll.', 'Er sieht die Szene.', 'Er sieht das Land.',
    'Die Antwort ist geraten.', 'Das ist nur geraten.', 'Er hat die Zahl geraten.',
    'Die geratene Antwort ist falsch.', 'Die Antwort wird geraten.', 'Das Wort wurde geraten.',
]
BAD = [
    'Er fährt in Fahrtrichtung den Wald.', 'Er fährt in Fahrtrichtung das Haus.',
    'Er fährt in Fahrtrichtung Kind.', 'Er fährt in fahrtrichtung Berlin.',
    'Er fährt in Fahrtrichtung berlin.', 'Er fährt auf Höhe dem Haus.',
    'Er fährt auf Höhe die Stadt.', 'Er fährt auf höhe der Stadt.',
    'Er fährt auf Höhe Von Berlin.', 'Er fährt auf Höhe von drei Euro.',
    'Er geht an Tisch.', 'Er geht von Tisch.', 'Er gerät außer Tisch.',
    'Er bringt zu Fall.', 'Er bringt dem Mann zu Fall.', 'Er sieht ihn zu Fall.',
    'Er setzt den Mann zu Fall.', 'Er bringt den Mann zu Szene.',
    'Er setzt in Szene.', 'Er setzt ihm in Szene.', 'Ich setze sich in Szene.',
    'Er nimmt ihn in Szene.', 'Er setzt ihn in Buch.', 'Er gibt zu Protokoll.',
    'Er gibt dem Mann zu Protokoll.', 'Er gibt zu Protokoll dass er schläft.', 'Er gibt es zu Fall.',
]
SENTENCES = [*ROLES, *KEEP, *BAD]


def run(parse, ace, image):
    rows = parse(ace, image, SENTENCES, roots=SENTENCE_ROOTS, trees=True)
    for text, items in zip(SENTENCES, rows):
        if bool(items) != (text not in BAD):
            yield f'{text} Unexpected acceptability.'
        if text in ROLES and not any(linked(r, *ROLES[text]) for r in items):
            yield f'{text} Missing role {ROLES[text]}.'
        if text in ROLES and any(' participle-secondary-predication-lrule ' in r for r in items):
            yield f'{text} Spurious depictive with a light verb or a homograph.'
