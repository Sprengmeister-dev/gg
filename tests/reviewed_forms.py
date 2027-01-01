"""Guard lexeme, agreement and semantic heads in the reviewed paradigms."""
from coord_root import SENTENCE_ROOTS
from proper_names import named_arguments

GOOD = {
    'Sie macht den Schaden wieder gut.': ('_wiedergut+machen_v_n-a-haben_rel', ' wiedergut-sp_-vc '),
    'Sie hat den Schaden wiedergutgemacht.': ('_wiedergut+machen_v_n-a-haben_rel', ' wiedergut_part_infl_rule '),
    'Sie versucht, den Schaden wiedergutzumachen.': ('_wiedergut+machen_v_n-a-haben_rel',),
    'Sie kann den Fehler wiedergutmachen.': ('_wiedergut+machen_v_n-a-haben_rel',),
    'Er muss ran.': ('_ran+müssen_v_n-haben_rel',),
    'Sie mussten ran.': ('_ran+müssen_v_n-haben_rel',),
    'Er hat rangemusst.': ('_ran+müssen_v_n-haben_rel',),
    'Ich weiß, dass er ranmuss.': ('_ran+müssen_v_n-haben_rel',),
    'Er segnet das Kind.': ('_segnen_v_n-a-haben_rel',),
    'Er segnete die Kinder.': ('_segnen_v_n-a-haben_rel',),
    'Er hat das Kind gesegnet.': ('_segnen_v_n-a-haben_rel',),
    'Er kommt segnend.': ('_segnen_v_n-haben_rel',),
    'Altwerden ist schön.': ('_altwerden_n_rel',),
    'Das Älterwerden ist schön.': ('_älterwerden_n_rel',),
    'Er hilft dem Kind.': ('_kind_n_rel',),
    'Er hilft Martin Kimber.': (' given-bound-family ', ' family-kimber-component '),
    'Er kennt Tobias Basse.': (' given-bound-family ', ' family-basse-component '),
    'Peter Braune schläft.': (' given-bound-family ', ' family-braune-component '),
    'Peter Tag kommt.': (' given-bound-family ', ' family-tag-component '),
    'Abwehr-Star Peter Müller kommt.': (' compound-title-name-rule ', '_star_n_rel'),
    'Er lebt in Schwanden.': (' fixed-schwanden ',),
    'Fortuna gewinnt.': (' fixed-fortuna ',),
    'Gemini ist gut.': (' fixed-gemini ',),
    'Die Autobahn GmbH ist groß.': (' fixed-autobahn-gmbh ',),
    'Škoda Auto wächst.': (' fixed-škoda-auto ',),
    'Der Beobachter schläft.': ('_beobachter_n_rel',),
    'Die Beobachter schlafen.': ('_beobachter_n_rel',),
    'Er hilft den Beobachtern.': ('_beobachter_n_rel',),
    'Er sieht den Eckball.': ('_eckball_n_rel',),
    'Die Eckbälle sind gut.': ('_eckball_n_rel',),
    'Die Pumpe ist neu.': ('_pumpe_n_rel',),
    'Die Pumpen sind neu.': ('_pumpe_n_rel',),
    'Die Wärmepumpe ist neu.': ('_pumpe_n_rel', 'compound_rel'),
    'Die Heizungspumpe ist neu.': ('_heizung_n_rel', '_pumpe_n_rel', 'compound_rel'),
    'Die Werkstatt ist neu.': ('_werkstatt_n_rel',),
    'Die Werkstätten sind neu.': ('_werkstätte_n_rel',),
    'Keramikwerkstätten sind teuer.': ('_keramik_n_rel', '_werkstätte_n_rel', 'compound_rel'),
    'Schiausrüstungen sind teuer.': ('_ski_n_rel', '_ausrüstung_n_rel', 'compound_rel'),
    'Europreise sind hoch.': ('_europreis_n_rel',),
    'Wuchtgewichte sind teuer.': ('_wuchtgewicht_n_rel',),
    'Der Mann boxt.': ('_boxen_v_n-haben_rel',),
    'Er hat geboxt.': ('_boxen_v_n-haben_rel',),
    'Der Ball passt rein.': ('_rein+passen_v_n-haben_rel',),
    'Er hat den Ball reingemacht.': ('_rein+machen_v_n-a-haben_rel',),
    'Er gestaltet den Platz neu.': ('_neu+gestalten_v_n-a-haben_rel',),
    'Er hat den Platz neugestaltet.': ('_neu+gestalten_v_n-a-haben_rel',),
    'Er arbeitet auf den Erfolg hin.': ('_hin+arbeiten_v_n-auf-haben_rel',),
    'Sie ist angeheitert.': ('_angeheitert_a_rel',),
    'Das ist schockierend.': ('_schockierend_a_rel',),
    'Der halbschattige Platz ist schön.': ('_halbschattig_a_rel',),
    'Die Lösung ist solide.': ('_solid_a_rel',),
    'Er arbeitet solide.': ('_solid_a_rel',),
    'Der gordische Knoten ist fest.': ('_gordisch_a_rel',),
}
NAMES = 'Androsch Chew Clear Dalal Eckerlin Faki Gardiner Glattauer Maschal Tarrio Thumann Wawra Wollitz Yunupingu Dramé Hurst Kaczor'.split()
for name in NAMES:
    GOOD[f'{name} schläft.'] = (' family-'+name.lower()+'-reviewed ',)
BAD = [
    'Sie kann dem Fehler wiedergutmachen.', 'Er macht das wiedergut.',
    'Er hat den Schaden gewiedergutmacht.', 'Er muss rannen.',
    'Die Kinder muss ran.', 'Er segnt die Kinder.', 'Er segnet dem Mann.',
    'Sie hat den Jungen gesegnt.', 'Das Altwerden sind schön.',
    'Die Altwerden sind schön.', 'Kimber schläft.', 'Tag schläft.',
    'Martin Kimber schlafen.', 'Die Autobahn GmbH wachsen.', 'Gemini sind gut.',
    'Die Beobachtern schlafen.', 'Er hilft den Beobachter.',
    'Das Eckball ist gut.', 'Er sieht das Eckball.', 'Die Eckball ist gut.',
    'Die Pumpe sind neu.', 'Die Wärmepumpe sind neu.', 'Die Werkstatten sind neu.',
    'Die Keramikwerkstatten sind teuer.', 'Er hat den Platz neugegestaltet.',
    'Er hat den Ball gereinmacht.', 'Er hat dem Ball reingemacht.',
    'Der Ball passen rein.', 'Der Ball passent rein.', 'Er hat geboxen.',
    'Er hat eine solideen Lösung.', 'Ein halbschattigen Platz ist schön.',
    'maschal schläft.', 'Wollitz schlafen.',
]
# A homonym may still parse by an independent lexical path.
EXCLUDE = {
    'Er hat das wieder sehr gut gemacht.': '_wiedergut+machen_v',
    'Er kennt AB Inbev.': ' fixed-ab-inbev ',
    'Er kennt Škoda auto.': ' fixed-škoda-auto ',
    'Er kennt die Autobahn Gmbh.': ' fixed-autobahn-gmbh ',
    'Er sieht den Tag.': ' family-tag-component ',
    'Braune schläft.': ' family-braune-component ',
    'Peter kennt das Gold.': ' family-gold-component ',
}
SENTENCES = [*GOOD, *BAD, *EXCLUDE]


def run(parse, ace, image):
    rows = parse(ace, image, SENTENCES, roots=SENTENCE_ROOTS, trees=True)
    for text, readings in zip(SENTENCES, rows):
        if text in EXCLUDE:
            if any(EXCLUDE[text] in r for r in readings):
                yield f'Illicit lexical analysis in {text}'
        elif text in BAD:
            if readings:
                yield f'Unexpected inflection or argument in {text}'
        elif not any(all(key in r for key in GOOD[text]) and
                     (text.split()[0] not in NAMES or text.split()[0] in named_arguments(r))
                     for r in readings):
            yield f'Expected lexical analysis missing in {text}'
