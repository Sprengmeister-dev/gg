"""Mass/count selection is local to the conjunct, case is shared."""
from bare_pairs import paired
from questions import linked
from coord_root import SENTENCE_ROOTS

LINKS = {
    'Er kauft Wasser und Äpfel.': ('wasser', 'apfel', '_kaufen_v_n-a-haben_rel', 'ARG2'),
    'Er kauft Äpfel und Wasser.': ('apfel', 'wasser', '_kaufen_v_n-a-haben_rel', 'ARG2'),
    'Er sieht Bienen und Honig.': ('biene', 'honig', '_sehen_v_n-a-haben_rel', 'ARG2'),
    'Er sieht Blut und Knochen.': ('blut', 'knochen', '_sehen_v_n-a-haben_rel', 'ARG2'),
}
# The first NP is not necessarily the subject in V2 clauses.
ARGUMENTS = {
    'Peter trinkt Bier oder Wein.': ('_trinken_v_n-a-haben_rel', 'ARG2'),
    'Bier oder Wein trinkt Peter.': ('_trinken_v_n-a-haben_rel', 'ARG2'),
    'Peter oder Maria trinkt Bier.': ('_trinken_v_n-a-haben_rel', 'ARG1'),
    'Ein Mann oder eine Frau isst Brot.': ('_essen_v_n-a-haben_rel', 'ARG1'),
    'Peter isst Brot oder Käse.': ('_essen_v_n-a-haben_rel', 'ARG2'),
    'Brot oder Käse isst Peter.': ('_essen_v_n-a-haben_rel', 'ARG2'),
}
POSITIVE = [
    'Bier oder Wein ist teuer.', 'Bier oder Wein schmeckt gut.',
    'Das Bier oder der Wein wird von Peter getrunken.', 'Bier und Wein werden getrunken.',
    'Die Mannschaft trinkt Wasser.', 'Der Motor trinkt viel Benzin.',
    'Peter und das Bier sind hier.', 'Er trinkt roten oder weißen.',
    'Er trinkt den roten oder den weißen.', 'Karl oder sie glaubt, dass Heinz kommt.',
    'Die große oder die kleine glaubt, dass er kommt.',
    'Er spricht mit Kindern und Jugendlichen.', 'Er spricht mit Freunden und Verwandten.',
    'Er spricht mit Kindern und Erwachsenen.', 'Er sieht Kinder und Jugendliche.',
    'Er kauft Brot und Äpfel.', 'Er kauft Bier und Brötchen.',
    'Er hat Wasser und ein Buch.', 'Er braucht den Hammer und Holz.',
    'Er braucht Holz und den Hammer.', 'Das Brot und die Äpfel sind teuer.',
    'Er kauft mehr Wasser und mehr Äpfel.', 'Er braucht weniger Mehl und mehr Eier.',
    'Er braucht zwei Liter Wasser und drei Äpfel.', 'Er arbeitet mit Wasser und einem Hammer.',
    'Er arbeitet mit einem Hammer und Wasser.', 'Er kommt mit Wasser und Kindern.',
    'Er wünscht sich Glück und eine Reise.', 'Er denkt an Geld und seine Kinder.',
    'Er zahlt mit Bargeld oder Karte.', 'Er bezahlt mit Bargeld und einer Karte.',
]
NEGATIVE = [
    'Er braucht Wasser und dem Hammer.', 'Er braucht dem Hammer und Wasser.',
    'Er arbeitet mit Wasser und einen Hammer.', 'Er arbeitet mit einen Hammer und Wasser.',
    'Er kommt mit Wasser und Kinder.', 'Er kauft mehr Apfel.', 'Er kauft zwei Liter Äpfel.',
    'Er liest Wasser und Buch.', 'Er hilft den Kindern und den Mann.',
]
SENTENCES = list(LINKS) + list(ARGUMENTS) + POSITIVE + NEGATIVE


def run(parse, ace, image):
    rows = parse(ace, image, SENTENCES, roots=SENTENCE_ROOTS, trees=True)
    for text, items in zip(SENTENCES, rows):
        if bool(items) != (text not in NEGATIVE):
            yield f'{text} Wrong mass/count distribution or case.'
        if text in ARGUMENTS:
            verb, slot = ARGUMENTS[text]
            if not items or not all(linked(r, verb, slot, '_oder_coord_rel') for r in items):
                yield f'{text} Wrong role for the disjunction.'
        if text in LINKS and not any(paired(r, *LINKS[text]) for r in items):
            yield f'{text} Missing quantified indices or plural group argument.'
