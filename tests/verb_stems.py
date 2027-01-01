"""Simplex, particle, reflexive and selected an-PP frames."""
from coord_root import SENTENCE_ROOTS
from questions import linked

# Use overt masculine objects to make a competing dative visible.
GOOD = {}
WRONG = {}
for lemma, finite, participle, patient, noun in [
    ('filmen', 'filmt', 'gefilmt', 'Mann', 'mann'),
    ('schälen', 'schält', 'geschält', 'Apfel', 'apfel'),
    ('leimen', 'leimt', 'geleimt', 'Stuhl', 'stuhl'),
    ('blocken', 'blockt', 'geblockt', 'Ball', 'ball'),
    ('zuckern', 'zuckert', 'gezuckert', 'Kaffee', 'kaffee'),
    ('zünden', 'zündet', 'gezündet', 'Motor', 'motor'),
    ('schwänzen', 'schwänzt', 'geschwänzt', 'Unterricht', 'unterricht'),
    ('wischen', 'wischt', 'gewischt', 'Boden', 'boden'),
    ('schmieden', 'schmiedet', 'geschmiedet', 'Plan', 'plan'),
    ('blenden', 'blendet', 'geblendet', 'Mann', 'mann'),
    ('patentieren', 'patentiert', 'patentiert', 'Motor', 'motor'),
    ('verquirlen', 'verquirlt', 'verquirlt', 'Teig', 'teig'),
    ('dimensionieren', 'dimensioniert', 'dimensioniert', 'Motor', 'motor'),
    ('verätzen', 'verätzt', 'verätzt', 'Arm', 'arm-n'),
    ('verimpfen', 'verimpft', 'verimpft', 'Impfstoff', 'impfstoff'),
    ('durchkreuzen', 'durchkreuzt', 'durchkreuzt', 'Plan', 'plan'),
    ('schönen', 'schönt', 'geschönt', 'Bericht', 'bericht'),
    ('beschwören', 'beschwört', 'beschworen', 'Geist', 'geist'),
    ('bemalen', 'bemalt', 'bemalt', 'Stuhl', 'stuhl'),
    ('beschriften', 'beschriftet', 'beschriftet', 'Brief', 'brief'),
    ('verewigen', 'verewigt', 'verewigt', 'Mann', 'mann'),
    ('präsidieren', 'präsidiert', 'präsidiert', 'Verein', 'verein'),
]:
    pred = f'_{lemma}_v_n-a-haben_rel'
    for s in (f'Er {finite} den {patient}.', f'Den {patient} {finite} er.',
              f'Er hat den {patient} {participle}.', f'Der {patient} wird {participle}.'):
        GOOD[s] = pred, f'_{noun}_n_rel'
    WRONG[f'Er {finite} dem {patient}.'] = pred

PARTICLES = {
    'Er staut das Wasser auf.': 'auf+stauen', 'Er hat das Wasser aufgestaut.': 'auf+stauen',
    'Er ordnet den Brief ein.': 'ein+ordnen', 'Er hat den Brief eingeordnet.': 'ein+ordnen',
    'Er kann den Brief einordnen.': 'ein+ordnen',
    'Ich weiß, dass er den Brief einordnet.': 'ein+ordnen',
    'Er kommt hinein.': 'hinein+kommen', 'Er ist hineingekommen.': 'hinein+kommen',
    'Er setzt sich über die Regel hinweg.': 'hinweg+setzen',
    'Er hat sich über die Regel hinweggesetzt.': 'hinweg+setzen',
    'Er schottet das Haus ab.': 'ab+schotten', 'Er hat das Haus abgeschottet.': 'ab+schotten',
    'Er mauert den Keller aus.': 'aus+mauern', 'Er hat den Keller ausgemauert.': 'aus+mauern',
}
OTHER = {
    **{s: '_übersiedeln_v_n-sein_rel' for s in [
        'Peter übersiedelt nach Wien.', 'Peter übersiedelte nach Wien.',
        'Wir übersiedeln nach Wien.', 'Peter siedelt nach Wien über.',
        'Peter ist nach Wien übersiedelt.', 'Peter ist nach Wien übergesiedelt.',
        'Er will nach Wien übersiedeln.', 'Peter ist als Kind von Kiew nach Wien übersiedelt.',
        'Der nach Wien übersiedelte Mann schläft.',
    ]},
    'Die Frau präsidiert dem Verein.': '_präsidieren_v_n-d-haben_rel',
    'Die Frau hat dem Verein präsidiert.': '_präsidieren_v_n-d-haben_rel',
    **{s: '_knien_v_n_rel' for s in [
        'Ich knie.', 'Du kniest.', 'Sie knien.', 'Ihr kniet.', 'Sie kniete.', 'Wir knieten.',
        'Du knietest.', 'Ihr knietet.', 'Er muss knien.', 'Er versucht zu knien.',
    ]},
    'Er kniet vor der Frau.': '_knien_v_n_rel',
    'Er hat gekniet.': '_knien_v_n_rel', 'Er ist gekniet.': '_knien_v_n_rel',
    'Er hat den Weg geebnet.': '_ebnen_v_n-a-haben_rel',
    'Er ebnet dem Mann den Weg.': '_ebnen_v_n-a-d-haben_rel',
    'Er filmt.': '_filmen_v_n-haben_rel', 'Der Motor zündet.': '_zünden_v_n-haben_rel',
    'Der Wind säuselt.': '_säuseln_v_n-haben_rel', 'Der Wind zischt.': '_zischen_v_n-haben_rel',
    'Die Frau relaxt.': '_relaxen_v_n-haben_rel', 'Er masturbiert.': '_masturbieren_v_n-haben_rel',
    'Er lässt Vorsicht walten.': '_walten_v_n-haben_rel',
    'Das Kind regt sich.': '_regen_v_n-refl-haben_rel',
    'Die Arbeit rentiert sich.': '_rentieren_v_n-refl-haben_rel',
    'Er hat sich verschätzt.': '_verschätzen_v_n-refl-haben_rel',
    'Er zerrt an dem Seil.': '_zerren_v_n-an-haben_rel',
    'Er feilt an dem Plan.': '_feilen_v_n-an-haben_rel',
    'Gleichwohl kommt er.': '_gleichwohl_a_rel',
    'Er liest den Brief abschnittsweise.': '_abschnittsweise_a_rel',
    'Er hat den Brief abgefilmt.': '_ab+film',
    'Er hat den Motor angezündet.': '_an+zünd',
    'Er hat den Mann aufgeregt.': '_auf+reg',
}
BAD = [
    'Peter hat nach Wien übersiedelt.', 'Peter hat nach Wien übergesiedelt.',
    'Peter ist nach Wien geübersiedelt.', 'Peter übersiedeln nach Wien.',
    'Peter übersiedelt nach Wien über.',
    'Er knit.', 'Er hat geknit.', 'Er knite.',
    'Er hat den Mann gefilmtet.', 'Er hat den Brief geeinordnet.',
    'Er hat den Brief eineingeordnet.', 'Er einordnet den Brief.',
    'Er hat hineingekommen.', 'Er ist hineinhineingekommen.',
    'Er hat den Brief beschrifteen.', 'Die Männer beschrifteen den Brief.',
    'Er hat den Mann geverewigt.', 'Er hat den Verein gepräsidiert.',
    'Er verschätzt den Mann.', 'Er hat verschätzt.', 'Er regt den Mann.',
    'Er rentiert den Mann.', 'Er hat den Mann gefilmt', 'Der Mann werden gefilmt.',
]
SENTENCES = [*GOOD, *WRONG, *PARTICLES, *OTHER, *BAD]


def run(parse, ace, image):
    rows = parse(ace, image, SENTENCES, roots=SENTENCE_ROOTS, trees=True)
    for text, readings in zip(SENTENCES, rows):
        if text in GOOD:
            verb, obj = GOOD[text]
            if not any(linked(row, verb, 'ARG2', obj) for row in readings):
                yield f'{text} Missing {verb} or object {obj}.'
        elif text in WRONG:
            if any(WRONG[text] in row for row in readings):
                yield f'{text} Dative licensed as direct object.'
        elif text in BAD:
            if readings:
                yield f'{text} Unexpected reading.'
        else:
            pred = OTHER.get(text) or '_' + PARTICLES[text]
            if not any(pred in row for row in readings):
                yield f'{text} Missing {pred}.'
