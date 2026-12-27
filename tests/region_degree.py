"""PP region, cardinal scope and approximation of a fractional NP."""
from coord_root import SENTENCE_ROOTS

TARGETS = {
    'Die Frau lebt mitten in Berlin.': ('mitten-region', '_in_p_loc_rel'),
    'Mitten in der Nacht wacht er auf.': ('mitten-region', '_in_p_loc_rel'),
    'Die Frau lebt mitten im Wald.': ('mitten-region', '_in_p_loc_rel'),
    'Er kommt mitten am Tag.': ('mitten-region', '_an_p_loc_rel'),
    'Die Kinder spielen mitten auf der Straße.': ('mitten-region', '_auf_p_loc_rel'),
    'Er steht mitten unter den Gästen.': ('mitten-region', '_unter_p_loc_rel'),
    'Das Haus liegt mitten zwischen den Bäumen.': ('mitten-region', '_zwischen_p_rel'),
    'Mitten durch den Wald läuft ein Mann.': ('mitten-region', '_durch_p_rel'),
    'Er geht mitten durchs Haus.': ('mitten-region', '_durch_p_rel'),
    'Die Frau sitzt direkt neben ihm.': ('direkt-region', '_neben_p_loc_rel'),
    'Direkt hinter dem Haus steht ein Baum.': ('direkt-region', '_hinter_p_loc_rel'),
    'Er wartet unmittelbar vor der Tür.': ('unmittelbar-region', '_vor_p_loc_rel'),
    'Er geht direkt in die Schule.': ('direkt-region', '_in_p_dir_rel'),
    'Das Haus liegt weit hinter der Stadt.': ('weit-region', '_hinter_p_loc_rel'),
    'Er zahlt knapp zehn Euro.': ('knapp-cardinal', '_knapp_a_bound_rel'),
    'Er spricht von jeweils drei Kindern.': ('jeweils-cardinal', '_jeweils_a_distrib_rel'),
    'Jeweils drei Kinder kommen.': ('jeweils-cardinal', '_jeweils_a_distrib_rel'),
    'Allein Peter kommt.': ('allein-np-focus', '_allein_a_scop_rel'),
    'Er spricht mit etwa der Hälfte der Frauen.': ('etwa-fraction',),
    'Er spricht von knapp einem Drittel.': ('knapp-fraction',),
    'Gut die Hälfte der Kinder schläft.': ('gut-fraction',),
    'Ungefähr ein Drittel der Frauen kommt.': ('ungefähr-fraction',),
    'Fast ein Viertel der Männer fehlt.': ('fast-fraction',),
    'Knapp ein Fünftel fehlt.': ('knapp-fraction',),
    'Etwa ein Zehntel der Menschen schläft.': ('etwa-fraction',),
}
CONTROLS = [
    'Die erste Hälfte endet.', 'Die zweite Hälfte des Spiels beginnt.',
    'Das dritte Viertel beginnt.', 'Das erste Drittel endet.',
    'Er lebt in einem schönen Viertel.', 'Die Zeit ist knapp.',
    'Er arbeitet knapp eine Stunde.', 'Es ist etwa zehn Uhr.',
]
BAD = [
    'Er kommt mitten der Nacht.', 'Er sieht mitten Peter.', 'Mitten der Mann schläft.',
    'Er schläft mitten mit der Frau.', 'Mitten wegen der Frau schläft er.',
    'Das Haus liegt mitten wegen des Wetters.', 'Er spricht mitten mit Peter.',
    'Er steht mitten beim Baum.', 'Er steht mitten hinter dem Haus.',
    'Er zahlt knapp Euro.', 'Jeweils zwei Kinder kommt.',
    'Er spricht mit knapp dem Lehrer.', 'Er spricht mit ungefähr dem Mann.',
    'Knapp der Mann schläft.', 'Er spricht von jeweils dem Mann.',
]
SENTENCES = [*TARGETS, *CONTROLS, *BAD]


def run(parse, ace, image):
    rows = parse(ace, image, SENTENCES, roots=SENTENCE_ROOTS, trees=True)
    for text, items in zip(SENTENCES, rows):
        if text in BAD:
            if items:
                yield f'{text} Unlicensed modifier.'
        elif not any(all(key in row for key in TARGETS.get(text, ())) for row in items):
            yield f'{text} Missing construction or predicate.'
