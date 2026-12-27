"""Case, role assignment and the bounds of selected predication."""
from coord_root import SENTENCE_ROOTS
from questions import linked

PROPERTIES = {
    'Der Mann bezeichnet die Frau als klug.': ('_bezeichnen_v_n-a-als-haben_rel', 'ARG3', '_frau_n_rel'),
    'Der Mann bewertet die Frau als klug.': ('_bewerten_v_n-a-als-haben_rel', 'ARG3', '_frau_n_rel'),
    'Der Mann empfindet die Frau als klug.': ('_empfinden_v_n-a-als-haben_rel', 'ARG3', '_frau_n_rel'),
    'Der Mann sieht die Frau als klug.': ('_sehen_v_n-a-als-haben_rel', 'ARG3', '_frau_n_rel'),
    'Der Mann sieht die Frau als klug an.': ('_an+sehen_v_n-a-als-haben_rel', 'ARG3', '_frau_n_rel'),
    'Der Mann hält die Frau für klug.': ('_halten_v_n-a-für-haben_rel', 'ARG3', '_frau_n_rel'),
    'Die Frau wurde als klug bezeichnet.': ('_bezeichnen_v_n-a-als-haben_rel', 'ARG3', '_frau_n_rel'),
    'Der Mann gilt als klug.': ('_gelten_v_n-als-haben_rel', 'ARG2', '_mann_n_rel'),
    'Der Mann erwies sich als klug.': ('_erweisen_v_n-als-refl-haben_rel', 'ARG2', '_mann_n_rel'),
    'Der Mann betrachtet die Frau als klug.': ('_betrachten_v_n-a-als-haben_rel', 'ARG3', '_frau_n_rel'),
    'Die Frau betrachtet den Mann als klug.': ('_betrachten_v_n-a-als-haben_rel', 'ARG3', '_mann_n_rel'),
}
ACCEPT = ['Er bezeichnet ihn als einen guten Freund.', 'Er wird als ein guter Freund betrachtet.',
          'Er sieht ihn als einen guten Freund an.', 'Er dient als ein guter Freund.',
          'Er gilt als Deutscher.', 'Er gilt als Verwandter.', 'Er gilt als der Beste.',
          'Er gilt als guter Freund.', 'Er gilt als ein guter Freund.',
          'Er erwies sich als guter Freund.', 'Er gilt als klug.', 'Er gilt als sehr klug.',
          'Er hat als sicher gegolten.', 'Er hat sich als sicher erwiesen.',
          'Er betrachtet ihn als einen guten Freund.', 'Er betrachtet ihn als guten Freund.',
          'Als sicher gilt der Sieg.', 'Ich glaube, dass er als sicher gilt.',
          'Er läuft schneller als der Mann.', 'Er arbeitet als Arzt.', 'Er ist größer als der Mann.',
          'Er handelt mit Aktien.', 'Er hat schnell gehandelt.', 'Er handelt Aktien.',
          'Er hat sich eine Strafe eingehandelt.', 'Er kommt um zwei.', 'Er kommt zwei Uhr.',
          'Es ist zwei Uhr.', 'Er spielt um zwei Fußball.', 'Er sieht zwei Kinder.',
          'Er fühlt sich selbst.', 'Er fühlt sich von dem Mann bedroht.']
REJECT = ['Er wird als einen guten Freund betrachtet.', 'Er bezeichnet ihn als ein guter Freund.',
          'Er sieht ihn als ein guter Freund.', 'Er hält ihn für ein guter Mann.',
          'Er findet sie für klug.', 'Er bezeichnet ihn für klug.', 'Er hält ihn als klug.',
          'Er gilt als guten Freund.', 'Er gilt als einen guten Freund.',
          'Er gilt als guten.', 'Er gilt als.', 'Er schläft als klug.', 'Er ist als sicher.',
          'Er erweist mich als klug.', 'Er betrachtet den Mann als ein Freund.',
          'Er handelt sich um den Plan.', 'Die Männer handeln sich um den Plan.',
          'Er hat sich um den Plan gehandelt.', 'Er sieht zwei Fußball.',
          'Er fühlt sich geschlafen.', 'Er fühlt sich gegangen.', 'Ich fühle mir bedroht.']
SELECTED = {
    'Er gilt als müde.': 'gelten-als-property',
    'Er erwies sich als müde.': 'erweisen-als-property',
    'Er beschwert sich über das Wetter.': 'beschweren-refl-ueber-pp',
    'Er hat sich über den Fall ausgeschwiegen.': 'ausschweigen-refl-ueber-pp',
    'Er schweigt sich aus.': 'ausschweigen-refl',
    'Er hat sich in die Gruppe eingereiht.': 'einreihen-refl-in-pp',
    'Er stößt sich an dem Verhalten.': 'stoßen-refl-an-pp',
    'Er äußert sich über den Plan.': 'äußern-refl-ueber-pp',
    'Die Geschichten ranken sich um den Mann.': 'ranken-refl-um-pp',
    'Es handelt sich um einen Mann.': 'handeln_um-var',
    'Bei ihm handelt es sich um einen Mann.': 'handeln_um-var',
}
SENTENCES = [*PROPERTIES, *ACCEPT, *REJECT, *SELECTED]


def run(parse, ace, image):
    rows = parse(ace, image, SENTENCES, roots=SENTENCE_ROOTS, trees=True)
    if len(rows) != len(SENTENCES):
        raise ValueError('Incomplete selected predication run')
    for text, rs in zip(SENTENCES, rows):
        if text in REJECT:
            if rs:
                yield f'{text} Unexpected reading.'
        elif not rs:
            yield f'{text} No reading.'
        elif text in PROPERTIES:
            pred, slot, subject = PROPERTIES[text]
            if not all(linked(r, pred, slot, '_klug_a_rel') and
                       linked(r, '_klug_a_rel', 'ARG1', subject) for r in rs):
                yield f'{text} Wrong controller or property.'
        elif text in SELECTED:
            if not any(f' {SELECTED[text]} ' in r for r in rs):
                yield f'{text} Missing selected complement.'
            if SELECTED[text].endswith('-property') and any('empty-noun-modifier-rule' in r for r in rs):
                yield f'{text} Lower-case bare nominal predicate.'
            if SELECTED[text] == 'handeln_um-var' and len(rs) != 1:
                yield f'{text} Competing trade reading.'
