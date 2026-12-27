"""One pronounced article, two local agreement checks and two definite restrictors."""
import re

from coord_root import SENTENCE_ROOTS

GOOD = {
    'Er arbeitet im Garten und Haus.': ('_garten_n_rel', '_haus_n_rel'),
    'Er arbeitet im Haus und Garten.': ('_haus_n_rel', '_garten_n_rel'),
    'Er arbeitet im Garten und Hof.': ('_garten_n_rel', '_hof_n_rel'),
    'Er arbeitet im alten Haus und neuen Garten.': ('_haus_n_rel', '_garten_n_rel'),
    'Er arbeitet im Westen und Südwesten.': ('_westen_n_rel', '_südwesten_n_rel'),
    'Er kommt am Nachmittag und Abend.': ('_Nachmittag_n_rel', '_Abend_n_rel'),
    'Er geht ins Haus und Kino.': ('_haus_n_rel', '_kino_n_rel'),
    'Er geht ins Haus oder Kino.': ('_haus_n_rel', '_kino_n_rel'),
    'Er fährt zur Stadt und Schule.': ('_stadt_n_rel', '_schule_n_rel'),
    'Er fährt zur Arbeit und Schule.': ('_arbeit_n_rel', '_schule_n_rel'),
}
CONTROL = [
    'Er wohnt im Haus.', 'Er arbeitet im Garten.', 'Er geht ins Kino.',
    'Er arbeitet im Garten und in der Küche.', 'Er arbeitet im Garten und er schläft.',
    'Er kommt am Nachmittag und in der Nacht.', 'Er geht in den Garten und das Haus.',
    'Garten und Haus sind schön.', 'Er kommt mit dem Mann und der Frau.',
    'Er sitzt im alten Haus.', 'Er kommt am Nachmittag.',
]
BAD = ['Er kommt am Nachmittag und Nacht.', 'Er arbeitet im Garten und Küche.',
       'Er fährt zur Stadt und Dorf.', 'Er geht ins Haus und Garten.',
       'Er arbeitet im Garten und dem Hof.', 'Er arbeitet im Garten und den Häusern.',
       'Er arbeitet im alten Haus und neuer Küche.', 'Er arbeitet im altem Haus und Garten.',
       'Er arbeitet im Garten und altem Haus.', 'Er wohnt im Garten und.',
       'Er arbeitet im Gärten und Haus.', 'Er wohnt im Haus und Häuser.',
       'Er arbeitet im Garten und Haus arbeiten.']
SENTENCES = [*GOOD, *CONTROL, *BAD]


def linked_pair(line, left, right):
    def relation(name):
        return re.search(fr'"{name}"<[^>]*> LBL: (h\d+) ARG0: (x\d+)', line, re.I)

    a, b = relation(left), relation(right)
    group = relation('_(?:und|oder)_coord_rel')
    if not (a and b and group and len({a[2], b[2], group[2]}) == 3):
        return False
    if not re.search(fr'L-INDEX: {a[2]}\b[^>]*?R-INDEX: {b[2]}\b', line, re.I):
        return False
    if not re.search(fr'"_[^"]+_p_[^"]+"<[^>]*>[^>]*?ARG2: {group[2]}\b', line):
        return False
    for member in (a, b):
        q = re.search(fr'"_def_q_rel"<[^>]*> LBL: h\d+ ARG0: {member[2]} RSTR: (h\d+)', line)
        if not q or not re.search(fr'\b{q[1]} qeq {member[1]}\b', line):
            return False
    return True


def run(parse, ace, image):
    rows = parse(ace, image, SENTENCES, roots=SENTENCE_ROOTS, trees=True)
    for text, readings in zip(SENTENCES, rows):
        shared = [r for r in readings if 'shared-article-pair' in r]
        if text in GOOD:
            if not any(linked_pair(r, *GOOD[text]) for r in shared):
                yield f'{text} Missing definite pair or incorrect attachment.'
        elif text in CONTROL:
            if not readings or shared:
                yield f'{text} Missing control or spurious pair.'
        elif readings:
            yield f'{text} Unexpected reading.'
        for line in readings:
            if ('shared-article-pair' in line) != bool(re.search(r'shared-(?:dem|der|das)-prep', line)):
                yield f'{text} Unlicensed sharing.'
