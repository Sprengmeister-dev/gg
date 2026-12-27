"""Constructional licensing of bare singulars. Check every competing MRS."""
import re
from questions import linked


# (nominal predicate, selector, semantic role). These nouns must remain
# independently quantified, also with internal modification or extraction.
CASES = {}


def group(selector, role, examples):
    for sentence, noun in examples.items():
        assert sentence not in CASES
        CASES[sentence] = (noun, selector, role)


group('_unter_p_state_rel', 'ARG2', {
    'Er steht unter Druck.': 'druck_n_pressure',
    'Unter Druck steht er.': 'druck_n_pressure',
    'Unter Druck arbeitet er gut.': 'druck_n_pressure',
    'Er arbeitet unter Druck.': 'druck_n_pressure',
    'Er hat unter Druck gearbeitet.': 'druck_n_pressure',
    'Der Mann, der unter Druck steht, schläft.': 'druck_n_pressure',
    'Er weiß, dass die Frau unter Druck steht.': 'druck_n_pressure',
    'Er steht unter enormem Druck.': 'druck_n_pressure',
    'Er steht unter erheblichem wirtschaftlichem Druck.': 'druck_n_pressure',
    'Unter enormem Druck steht der Mann.': 'druck_n_pressure',
    'Er steht unter großem Druck.': 'druck_n_pressure',
    'Er stand unter Druck.': 'druck_n_pressure',
    'Der Mann steht unter Zeitdruck.': 'zeitdruck_n',
    'Das Haus steht unter Denkmalschutz.': 'denkmalschutz_n',
    'Die Kinder spielen unter Aufsicht.': 'aufsicht_n',
    'Der Mann steht unter Kontrolle.': 'kontrolle_n',
    'Sie steht unter besonderer Beobachtung.': 'beobachtung_n',
    'Er steht unter Verdacht.': 'verdacht_n',
    'Er ist unter Druck.': 'druck_n_pressure',
    'Er ist unter großem Druck.': 'druck_n_pressure',
    'Er ist unter besonderer Beobachtung.': 'beobachtung_n',
    'Sie ist unter Kontrolle.': 'kontrolle_n',
    'Er ist unter Verdacht.': 'verdacht_n',
    'Er ist unter Aufsicht.': 'aufsicht_n',
    'Er ist unter Zeitdruck.': 'zeitdruck_n',
})
group('_unter_p_means_rel', 'ARG2', {
    'Er kommt unter Berufung auf das Gesetz.': 'berufung_n',
    'Er kommt unter Umgehung der Regeln.': 'umgehung_n',
    **{'Die Firma arbeitet unter ' + phrase + '.': phrase.split()[0].lower() + '_n'
       for phrase in ('Ausschluss der Öffentlichkeit', 'Beteiligung des Bundes',
                      'Mitwirkung des Bundes', 'Einbeziehung der Kinder',
                      'Verwendung von Wasser', 'Einhaltung der Regeln', 'Verzicht auf Geld')},
})
group('_in_p_manner_rel', 'ARG2', {
    'Die Rechnung liegt in Kopie vor.': 'kopie_n',
    'Er arbeitet in traditionellem Stil.': 'stil_n',
    'Sie arbeitet in guter Gesellschaft.': 'gesellschaft_n',
    'Er kommt in gutem Einvernehmen mit der Frau.': 'einvernehmen_n',
})
group('_auf_p_request_rel', 'ARG2', {
    'Er arbeitet auf Wunsch.': 'wunsch_n',
    'Er kommt auf ausdrücklichen Wunsch.': 'wunsch_n',
    'Er kommt auf Antrag.': 'antrag_n',
    'Er kommt auf Empfehlung der Frau.': 'empfehlung_n',
    'Er kommt auf Anordnung des Mannes.': 'anordnung_n',
    'Er kommt auf Befehl.': 'befehl_n',
})
group('_auf_p_basis_rel', 'ARG2', {
    'Er arbeitet auf Basis des Gesetzes.': 'basis_n',
    'Er arbeitet auf Grundlage des Gesetzes.': 'grundlage_n',
})
group('_bei_p_condition_rel', 'ARG2', {'Er kommt bei Bedarf.': 'bedarf_n'})
group('_aus_p_origin_rel', 'ARG2', {'Sie kommen aus nachhaltigem Anbau.': 'anbau_n_cultivation'})
group('_gewinnen_v_n-scale-an-haben_rel', 'ARG2', {
    'Er gewinnt an Bedeutung.': 'bedeutung_n',
    'Er hat an Bedeutung gewonnen.': 'bedeutung_n',
    'Das Haus gewinnt an Wert.': 'wert_n',
    'Die Firma gewinnt an Gewicht.': 'gewicht_n',
})
group('_verlieren_v_n-scale-an-haben_rel', 'ARG2', {
    'Die Firma verliert an Bedeutung.': 'bedeutung_n',
    'Die Firma hat an Bedeutung verloren.': 'bedeutung_n',
})
group('_geraten_v_n-pressure-unter-sein_rel', 'ARG2', {
    'Er gerät unter großen Druck.': 'druck_n_pressure',
    'Er geriet unter Druck.': 'druck_n_pressure',
})
group('_setzen_v_n-a-pressure-unter-haben_rel', 'ARG3', {
    'Er setzt den Mann unter großen Druck.': 'druck_n_pressure',
})
group('_gehen_v_n-ground-zu-sein_rel', 'ARG2', {'Er geht zu Boden.': 'boden_n'})
group('_fallen_v_n-ground-zu-sein_rel', 'ARG2', {'Er fällt zu Boden.': 'boden_n'})
group('_kommen_v_n-auf-freien-fuß-sein_rel', 'ARG2', {
    'Er kommt auf freien Fuß.': 'fuß_n', 'Er kam auf freien Fuß.': 'fuß_n',
    'Er kommt auf freien Fuss.': 'fuß_n',
})
group('_setzen_v_n-a-auf-freien-fuß-haben_rel', 'ARG3', {
    'Er setzt ihn auf freien Fuß.': 'fuß_n', 'Er wurde auf freien Fuß gesetzt.': 'fuß_n',
})
group('_legen_v_wert-auf_rel', 'ARG2', dict.fromkeys((
    'Er legt Wert darauf.', 'Er legt Wert auf Qualität.',
    'Er legt großen Wert auf die Qualität.', 'Großen Wert legt er auf Qualität.',
    'Wert legt er auf Qualität.', 'Er hat großen Wert auf die Qualität gelegt.',
    'Er legt Wert darauf, dass er kommt.', 'Er legt sehr großen Wert darauf.',
    'Darauf legt er Wert.'), 'wert_n'))
group('_nehmen_v_abstand-von_rel', 'ARG2', dict.fromkeys((
    'Er nimmt Abstand von dem Plan.', 'Er nimmt großen Abstand von dem Plan.',
    'Er nimmt von dem Plan Abstand.', 'Er nimmt Abstand vom Plan.',
    'Er hat Abstand von dem Plan genommen.'), 'abstand_n'))
group('_nehmen_v_bezug-auf_rel', 'ARG2', dict.fromkeys((
    'Er nimmt Bezug auf den Brief.', 'Er nimmt auf das Buch Bezug.',
    'Er nahm Bezug auf den Brief.'), 'bezug_n'))
group(None, None, {
    'Er hat Erfolg.': 'erfolg_n', 'Er hat großen Erfolg.': 'erfolg_n',
    'Sie hat großen Einfluss.': 'einfluss_n', 'Sie braucht Stabilität.': 'stabilität_n',
    'Er macht Propaganda.': 'propaganda_n', 'Wir brauchen Wachstum.': 'wachstum_n',
    'Wir brauchen Wertschöpfung.': 'wertschöpfung_n', 'Sie trägt Verantwortung.': 'verantwortung_n',
})

NEGATIVE = [
    'Mann schläft.', 'Ich sehe Hund.', 'Kind liest Buch.', 'Er kauft Tisch.',
    'Er steht unter großem Tisch.', 'Er steht unter Buch.',
    'Er arbeitet in Stil.', 'Er arbeitet auf Grundlage.', 'Er arbeitet auf Basis.', 'Er geht unter Kopie.', 'Er kommt in Wunsch.',
    'Er steht vor Druck.', 'Er kauft Druck.', 'Er steht unter druck.',
    'Er steht Unter Druck.', 'Er kauft Denkmalschutz.', 'Er sieht Aufsicht.',
    'Er steht unter großen Druck.', 'Er steht unter großer Druck.',
    'Er steht unter besonderem Beobachtung.', 'Er gerät unter großem Druck.',
    'Er gewinnt an Tisch.', 'Er schläft an Bedeutung.', 'Er tritt an Bedeutung.',
    'Er trinkt zu Boden.', 'Er geht zu großem Boden.', 'Er kommt auf Fuß.',
    'Er kommt auf großen Fuß.', 'Er kommt auf freien Tisch.', 'Er kommt auf freien fuß.',
    'Er kommt auf freien großen Fuß.', 'Er kauft Wert.', 'Wert liegt hier.',
    'Er nimmt Wert.', 'Er sieht Abstand.', 'Er sieht Bezug.', 'Er liest Wert.',
    'Er geht in Wert.', 'Er schläft auf Wert.', 'Er spricht über Wert.',
    'Er legt wert auf Qualität.', 'Er legt großen Tisch auf das Buch.',
    'Er legt Wert auf dem Brief.', 'Er legt Wert von dem Buch.',
    'Er nimmt Wert auf den Brief.', 'Er legt Bezug auf die Qualität.',
    'Er nimmt Bezug von dem Brief.', 'Er nimmt Abstand auf die Frau.',
    'Er hat große Erfolg.', 'Er sieht Kunde.', 'Er kauft Anbau.',
    'Er arbeitet unter Berufung.', 'Er kommt unter Verwendung.',
    'Er kommt unter Umgehung.', 'Er arbeitet unter Verzicht.',
    'Er kommt unter Einbeziehung.', 'Er schläft unter Einhaltung.',
]
CONTROLS = {
    'Er steht unter dem Druck.': '_druck_n_print_rel',
    'Er steht unter einem enormen Druck.': '_druck_n_pressure_rel',
    'Er legt einen Wert auf den Tisch.': '_legen_v_n-a-haben_rel',
    'Er nimmt den Bezug auf den Sessel.': '_nehmen_v_n-a-haben_rel',
    'Er hat einen Kunden.': '_kunde_n_rel', 'Er hat einen großen Erfolg.': '_erfolg_n_rel',
    'Die Erfolge sind groß.': '_erfolg_n_rel', 'Der Anbau ist groß.': '_anbau_n_rel',
    'Er hat Erfolge.': '_erfolg_n_rel', 'Er spricht mit dem Mann.': '_mann_n_rel',
}
# Cross five prepositions with six unrelated count nouns. Baum also
# has a genuine surname entry. Test the distinction in the MRS.
NAME_CONTROLS = []
for prep in ('unter', 'auf', 'in', 'an', 'bei'):
    for word in ('Tisch', 'Schrank', 'Stuhl', 'Baum', 'Zaun', 'Regal'):
        CONTROLS[f'Er steht {prep} dem {word}.'] = f'_{word.lower()}_n_rel'
        (NAME_CONTROLS if word == 'Baum' else NEGATIVE).append(f'Er steht {prep} {word}.')

SENTENCES = [*CASES, *CONTROLS, *NEGATIVE, *NAME_CONTROLS]
assert len(SENTENCES) == len(set(SENTENCES))


def quantified(mrs, noun):
    # Check the noun index and the qeq to its own label, including in
    # sentences with other quantifiers or multiple bare singulars.
    nominal = re.search(re.escape(noun) + r'"?<[^>]*> LBL: (h\d+) (?:CARG: "[^"]*" )?ARG0: (x\d+)\b', mrs)
    if not nominal:
        return False
    label, index = nominal.groups()
    restrictors = re.findall(r'"udef_q_rel"<[^>]*> LBL: h\d+ ARG0: ' + index +
                             r'\b[^>]*? RSTR: (h\d+)', mrs)
    return len(restrictors) == 1 and re.search(
        rf'\b{restrictors[0]} qeq {label}\b', mrs) is not None


def check(rows):
    for text, readings in zip(SENTENCES, rows):
        if text in NEGATIVE:
            if readings:
                yield f'{text} Unlicensed bare singular ({len(readings)} readings).'
            continue
        if not readings:
            yield f'{text} No reading.'
            continue
        if text in NAME_CONTROLS:
            if any('CARG: "Baum"' not in r or '_baum_n_rel' in r for r in readings):
                yield f'{text} Only the surname should be possible.'
            continue
        if text in CONTROLS:
            if not any(CONTROLS[text] in r for r in readings):
                yield f'{text} Lost ordinary sense.'
            if any('-pnc ' in r or '-fvg ' in r or 'support-wert ' in r for r in readings):
                yield f'{text} Unexpected collocational parse.'
            continue
        stem, selector, role = CASES[text]
        noun = '_' + stem + '_rel'
        if not any(quantified(r, noun) and (not selector or linked(r, selector, role, noun))
                   for r in readings):
            yield f'{text} Missing quantifier or incorrectly linked {noun}.'
        if any('_druck_n_print_rel' in r or '_wert_x_sel_rel' in r for r in readings):
            yield f'{text} Unwanted print or particle reading.'
        if text == 'Er steht unter erheblichem wirtschaftlichem Druck.':
            if len(readings) != 1 or not all(linked(readings[0], pred, 'ARG1', noun)
                    for pred in ('_erheblich_a_rel', '_wirtschaftlich_a_rel')):
                yield f'{text} Check both adjective attachments.'
        if text == 'Er legt großen Wert auf die Qualität.':
            if not any(linked(r, '_groß_a_rel', 'ARG1', noun) and
                       linked(r, selector, 'ARG3', '_qualität_n_rel') for r in readings):
                yield f'{text} Lost modifier or PP target.'
