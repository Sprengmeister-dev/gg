"""Local PP selection, obligatory expansion, case and transferred roles."""
from questions import linked

READINGS = {}


def prep(rel, examples):
    for text, noun in examples.items():
        READINGS[text] = (f'_{rel}_rel', 'ARG2', f'_{noun}_n_rel')


prep('auf_p_loc', {
    'Er steht auf sicherem Boden.': 'boden',
    'Er steht auf deutschem Boden.': 'boden',
    'Er arbeitet auf internationaler Bühne.': 'bühne',
})
prep('auf_p_level', {'Er spielt auf hohem Niveau.': 'niveau'})
prep('auf_p_means', {'Er kommt auf direktem Weg.': 'weg-n'})
prep('auf_p_horizon', {'Er kommt auf lange Sicht.': 'sicht'})
prep('auf_p_manner', {'Er arbeitet auf einfache Weise.': 'weise'})
prep('aus_p_perspective', {
    'Er berichtet aus deutscher Sicht.': 'sicht',
    'Er spricht aus Sicht der Frau.': 'sicht',
    'Er spricht aus veränderter Perspektive.': 'perspektive',
    'Er spricht aus anderem Blickwinkel.': 'blickwinkel',
})
prep('aus_p_cause', {
    'Er kam aus noch ungeklärter Ursache.': 'ursache',
    'Er kam aus gutem Grund.': 'grund', 'Er kam aus aktuellem Anlass.': 'anlass',
})
prep('aus_p_motive', {'Er kommt aus Protest.': 'protest'})
prep('von_p_origin', {'Er kommt von deutschem Boden.': 'boden'})
prep('von_p_manual', {'Er schreibt von Hand.': 'hand'})
prep('an_p_rank', {'Er steht an erster Stelle.': 'stelle'})
prep('in_p_respect', {
    'Er arbeitet in eigener Sache.': 'sache',
    'Er kommt in letzter Instanz.': 'instanz',
})
prep('in_p_manner', {
    'Er arbeitet in Eigenregie.': 'eigenregie',
    'Er arbeitet in gleicher Weise.': 'weise',
})
prep('in_p_time', {'Er kommt in Kürze.': 'kürze'})
prep('in_p_habitat', {'Er lebt in freier Wildbahn.': 'wildbahn'})
prep('auf_p_liberty', {'Er lebt auf freiem Fuß.': 'fuß', 'Er ist auf freiem Fuß.': 'fuß'})
prep('in_p_circumstance', {
    'Er spielt in Unterzahl.': 'unterzahl', 'Er spielt in Überzahl.': 'überzahl',
})
prep('an_p_aboard', {'Er kommt an Bord.': 'bord', 'Er ist an Bord.': 'bord'})
prep('bei_p_awareness', {'Er ist bei Bewusstsein.': 'bewusstsein'})
prep('von_p_evaluation', {
    'Das ist von großer Bedeutung.': 'bedeutung', 'Das ist von Bedeutung.': 'bedeutung',
    'Das ist von erheblichem Wert.': 'wert', 'Das ist von Vorteil.': 'vorteil',
    'Das ist von Nachteil.': 'nachteil', 'Das ist von Gewicht.': 'gewicht',
})
prep('in_p_state', {'Er ist in Rente.': 'rente', 'Er ist in Sicht.': 'sicht',
                    'Er ist in Zugzwang.': 'zugzwang'})
prep('auf_p_request', {'Er kommt auf Vorschlag der Frau.': 'vorschlag',
                       'Er kommt auf Initiative des Mannes.': 'initiative'})

prep('wegen_p', {
    'Er kommt wegen Mordes.': 'mord',
    'Er kommt wegen schweren Diebstahls.': 'diebstahl',
    'Er kommt wegen gefährlicher Körperverletzung.': 'körperverletzung',
    'Er kommt wegen fahrlässiger Tötung.': 'tötung',
    'Er kommt wegen Beleidigung.': 'beleidigung',
    'Sie kommt wegen Verstoßes gegen das Gesetz.': 'verstoß',
})
for subject, role, entries in [
    ('gehen_v_n-retirement-sein', 'ARG2', [('Er geht in Rente.', 'rente'),
                                            ('Er ist in Rente gegangen.', 'rente')]),
    ('nehmen_v_n-a-undertake-haben', 'ARG3', [('Wir nehmen das in Angriff.', 'angriff'),
                                               ('Er hat die Sache in Angriff genommen.', 'angriff')]),
    ('stellen_v_n-a-evidence-haben', 'ARG3', [('Er stellt das unter Beweis.', 'beweis'),
                                               ('Das wurde unter Beweis gestellt.', 'beweis')]),
    ('geraten_v_n-constraint-sein', 'ARG2', [('Er gerät in Zugzwang.', 'zugzwang')]),
    ('bringen_v_n-a-constraint-haben', 'ARG3', [('Er bringt den Mann in Zugzwang.', 'zugzwang')]),
    ('kommen_v_n-motion-sein', 'ARG2', [('Er kommt in Fahrt.', 'fahrt'), ('Er kommt in Gang.', 'gang')]),
    ('setzen_v_n-a-motion-haben', 'ARG3', [('Der Motor wird in Gang gesetzt.', 'gang'),
                                           ('Sie setzt den Motor in Gang.', 'gang')]),
    ('bringen_v_n-a-association-haben', 'ARG3', [
        ('Man bringt den Mann mit der Tat in Verbindung.', 'verbindung'),
        ('Er wurde mit der Tat in Verbindung gebracht.', 'verbindung'),
        ('Er hat sie damit in Verbindung gebracht.', 'verbindung'),
        ('Er glaubt, dass sie die Dinge in Zusammenhang bringt.', 'zusammenhang'),
        ('Er bringt das mit dem Mann in Zusammenhang.', 'zusammenhang')]),
    ('setzen_v_n-contact-refl-haben', 'ARG2', [
        ('Ich setze mich mit dem Arzt in Verbindung.', 'verbindung'),
        ('Du setzt dich mit dem Arzt in Verbindung.', 'verbindung'),
        ('Wir setzen uns mit dem Arzt in Verbindung.', 'verbindung'),
        ('Ihr setzt euch mit dem Arzt in Verbindung.', 'verbindung'),
        ('Ihr habt euch mit dem Arzt in Verbindung gesetzt.', 'verbindung'),
        ('Ihr müsst euch mit dem Arzt in Verbindung setzen.', 'verbindung'),
        ('Setzt ihr euch mit dem Arzt in Verbindung?', 'verbindung'),
        ('Er glaubt, dass sie sich mit dem Arzt in Verbindung setzt.', 'verbindung'),
        ('Er hat sich damit in Verbindung gesetzt.', 'verbindung')]),
    ('setzen_v_n-a-contact-haben', 'ARG3', [
        ('Sie setzt mich mit ihm in Verbindung.', 'verbindung'),
        ('Wir setzen euch mit dem Arzt in Verbindung.', 'verbindung'),
        ('Ihr setzt uns mit dem Arzt in Verbindung.', 'verbindung'),
        ('Ich setze dich mit dem Arzt in Verbindung.', 'verbindung'),
        ('Er hat den Mann mit dem Arzt in Verbindung gesetzt.', 'verbindung')]),
    ('stehen_v_n-relational-haben', 'ARG2', [
        ('Er steht in Verbindung mit der Frau.', 'verbindung'),
        ('Er steht in engem Zusammenhang mit der Tat.', 'zusammenhang'),
        ('Er steht in Widerspruch zu dem Gesetz.', 'widerspruch'),
        ('Er steht in Einklang mit dem Gesetz.', 'einklang')]),
]:
    for sentence, name in entries:
        READINGS[sentence] = (f'_{subject}_rel', role, f'_{name}_n_rel')

VALID = [
    'Ihr seht euch.', 'Wir sehen euch.', 'Wir unterhalten euch.', 'Ihr unterhaltet uns.',
    'Ihr schämt euch.', 'Wir schämen uns.', 'Ihr müsst euch schämen.',
    'Er weiß, dass ihr euch schämt.', 'Ihr habt euch geschämt.',
    'Er arbeitet in Kombination mit der Frau.', 'Er arbeitet in Abstimmung mit der Frau.',
    'Er arbeitet in Verbindung mit der Frau.', 'Er setzt den Wagen in Gang.',
    'Er ist mir dumm gekommen.', 'Mir ist eine Idee gekommen.', 'Mir kommen Zweifel.',
    'Dem Mann sind die Tränen gekommen.', 'Er ist aus dem Haus gekommen.',
    'Er ist hinter das Geheimnis gekommen.', 'Er kommt auf ausdrücklichen Vorschlag der Frau.',
    'Der Vorschlag ist gut.', 'Die Vorschläge sind gut.', 'Er sieht einen guten Vorschlag.',
    'Er kommt zu Fuß.', 'Er kommt zu Fuss.', 'Er lebt auf der Bühne.',
    'Er steht auf dem Boden.', 'Er kommt wegen des Mordes.',
]
INVALID = [
    'Wir schämen euch.', 'Ihr schämt uns.',
    'Er setzt sich mit dem Arzt in Zusammenhang.', 'Er setzt ihn mit ihr in Zusammenhang.',
    'Er setzt mir in Verbindung.', 'Er setzt in Verbindung.', 'Er trinkt das in Verbindung.',
    'Er stellt die Tat in Verbindung.',
    'Er hat dem Mann gekommen.', 'Er hat hinter das Geheimnis gekommen.',
    'Er stellt das in Angriff.', 'Er geht in Angriff.', 'Er sieht in Rente.',
    'Er läuft unter Beweis.', 'Er nimmt unter Beweis.', 'Er steht in engen Zusammenhang.',
    'Er kommt wegen gefährlichen Körperverletzung.',
    'Er steht auf Boden.', 'Er steht auf sicheren Boden.', 'Er steht auf deutscher Boden.',
    'Er kommt aus Perspektive.', 'Er kommt aus Sicht.', 'Er kommt von Boden.',
    'Er steht an Stelle.', 'Er kommt auf Initiative.', 'Er arbeitet in Sache.',
    'Er lebt in Wildbahn.', 'Er lebt in guter Wildbahn.', 'Er ist auf freien Fuß.',
    'Er kommt zu kleinen Fuß.', 'Das ist von großen Bedeutung.',
    'Er kommt aus deutscher Perspektiven.', 'Er kommt aus deutscher Blickwinkel.',
    'Er steht auf sicherem Haus.', 'Er sieht Boden.',
    'Er steht an erster Fundstelle.', 'Er spricht in eigener Chefsache.',
]
SENTENCES = [*READINGS, *VALID, *INVALID]
assert len(SENTENCES) == len(set(SENTENCES))


def check(rows):
    for text, readings in zip(SENTENCES, rows):
        if bool(readings) != (text not in INVALID):
            yield f'{text} Unexpected acceptability.'
        if text in READINGS and any('haben-t ' in r and '-support-v ' in r for r in readings):
            yield f'{text} Unexpected independent result state.'
        if text in READINGS and 'contact-refl' in READINGS[text][0]:
            if any('contact-transitive-support-v ' in r for r in readings):
                yield f'{text} Free object duplicates locally bound reflexive.'
        if text in READINGS and not any(linked(r, *READINGS[text]) for r in readings):
            yield f'{text} Missing selected complement.'
