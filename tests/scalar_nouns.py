"""Selection, adjective inflection, plural quantifiers and umlaut realization."""
from pathlib import Path
import re

LEXICON = (Path(__file__).resolve().parents[1] / 'lexicon.tdl').read_text(encoding='utf8')
NOUNS = re.findall(r':= (?:nc-[piq]+-)?quantity-alternating-noun-le &(?:(?!\n\n)[\s\S])*?STEM < "([^"]+)"', LEXICON)
assert len(set(NOUNS)) >= 128
EXPECTED = {
    # The dictionary lookup stem may be lowercase. Test the noun in
    # its surface spelling, preserving all internal capitalization.
    f'Er fordert {quant} {noun[:1].upper() + noun[1:]}.': rule
    for noun in NOUNS
    for quant, rule in [('mehr', 'more-mass-det'), ('weniger', 'less-mass-det')]
}
EXPECTED.update({
    # Bare non-individual readings have independent argument evidence.
    'Er braucht Tempo.': '_tempo_n_rel',
    'Er braucht Effizienz.': '_effizienz_n_rel',
    'Er fordert zwei Leistungen.': 'leistung-n',
    'Die Leistung ist gut.': 'leistung-n',
    'Die Leistungen sind gut.': 'leistung-n',
    'Er fordert mehr Freiheiten.': 'mehr_qua-d',
    'Er sorgt für weniger Sicherheit.': 'less-mass-det',
    'Mehr Sicherheit ist wichtig.': 'more-mass-det',
    'Er fordert mehr bezahlbaren Wohnraum.': 'more-mass-det',
    'Er fordert weniger bezahlbaren Wohnraum.': 'less-mass-det',
    'Er sieht mehr kleine Kinder.': 'mehr_qua-d',
    'Er hilft mehr kleinen Kindern.': 'mehr_qua-d',
    'Er will mehr.': 'more-quantity-object',
    'Mehr ist besser.': 'more-quantity-object',
    'Weniger ist mehr.': 'less-quantity-object',
    'Ein paar Kinder schlafen.': '_ein-paar_q_rel',
    'Er sieht ein paar gute Freunde.': '_ein-paar_q_rel',
    'Er hilft ein paar Kindern.': '_ein-paar_q_rel',
    'Vor ein paar Monaten war das anders.': '_monat_n_rel',
    'Vor ein paar Tagen war das anders.': '_tag_n_rel',
    'Vor zwei Wochen war das anders.': '_woche_n_rel',
    'Vor drei Tagen war das anders.': '_tag_n_rel',
    'Vor drei Monaten war das anders.': '_monat_n_rel',
    'Er hat vor zwei Jahren gearbeitet.': '_jahr_n_rel',
    'Er ist vor zwei Tagen gekommen.': '_tag_n_rel',
    'Er hat Jahre gearbeitet.': '_jahr_n_rel',
    'Er hat vor den Kindern zwei Jahre geschwiegen.': '_jahr_n_rel',
    'Er hat vor zwei Wochen zwei Jahre gewartet.': '_woche_n_rel',
    'Er hat seit drei Jahren gearbeitet.': '_jahr_n_rel',
    'Er ist seit 20 Jahren krank.': '_jahr_n_rel',
    'Er hat vor zwei gearbeitet.': '_arbeiten_v_',
    'Er ist vor zwei Uhr gekommen.': '_kommen_v_',
    'Er stellt sich vor die Kinder.': '_kind_n_rel',
    'Die Arbeit letzten Monat war gut.': '_monat_n_rel',
    'Das Spiel letzte Woche war gut.': '_woche_n_rel',
    'Vor ein paar Jahren war das anders.': '_ein-paar_q_rel',
    'Er wartet ein paar Stunden.': '_ein-paar_q_rel',
    'Er hat ein paar Äpfel.': '_ein-paar_q_rel',
    'Ein Paar schläft.': '_paar_n_rel',
    'Er kauft einen Apfel.': 'apfel-n',
    'Er kauft die Axt.': 'axt-n',
    'Er hilft den Ärzten.': 'arzt-n',
})
UMLAUT = {
    f'Er sieht zwei {form}.': f'_{lemma}_n_rel'
    for form, lemma in zip('Äcker Ämter Ängste Äpfel Ärsche Ärzte Äste Äxte Öfen'.split(),
                           'acker amt angst apfel arsch arzt ast axt ofen'.split())
}
EXPECTED.update(UMLAUT)
INVALID = [
    'Er fordert mehr Hund.', 'Er braucht mehr Haus.', 'Er braucht mehr Buch.',
    'Er braucht weniger Tisch.', 'Er braucht Abteilung.', 'Er braucht Fabrik.',
    'Er braucht hoher Effizienz.', 'Er braucht schnellem Tempo.',
    'Die Leistungen ist gut.', 'Er fordert mehr bezahlbare Wohnraum.',
    'Er fordert weniger bezahlbare Wohnraum.', 'Er fordert mehr bezahlbarer Wohnraum.',
    'Er fordert mehr bezahlbaren Häuser.', 'Er sieht mehr kleinen Kinder.',
    'Er hilft mehr kleine Kindern.', 'Ein paar Kinder schläft.', 'Ein Paar schlafen.',
    'Er sieht ein paar Kind.', 'Er hilft ein paar Kinder.', 'Er sieht ein paar Kindern.',
    'Er sieht ein paar guten Freunde.', 'Vor ein paar Jahre war das anders.',
    'Vor ein paar Tage war das anders.', 'Vor ein paar Monate war das anders.',
    'Vor zwei Jahre war das anders.', 'Vor drei Tage war das anders.',
    'Vor drei Monate war das anders.',
    'Das ist vor 2 Jahre passiert.', 'Das ist vor ein paar Jahre passiert.',
    'Er hat vor zwei Jahre gearbeitet.', 'Er ist vor zwei Tage gekommen.',
    'Er ist vor zehn Jahre gekommen.', 'Er hat seit zwei Jahre gearbeitet.',
    'Er lebt seit zwei Tage hier.',
    'Er kauft äpfel.', 'Er kauft einen Äpfel.', 'Er kauft zwei Apfel.',
    'Er hilft den Ärzte.', 'Er kauft den Axt.',
]
SENTENCES = [*EXPECTED, *INVALID]


def check(rows):
    for text, readings in zip(SENTENCES, rows):
        if text in INVALID:
            if readings:
                yield f'{text} Unexpected singular, case or agreement.'
        elif not any(EXPECTED[text] in reading for reading in readings):
            yield f'{text} Expected {EXPECTED[text]}.'
        elif text in UMLAUT and any('generic_name' in r or 'nx-umlaut_infl_rule' not in r for r in readings):
            yield f'{text} Expected productive umlaut on the lexical noun.'
        elif text == 'Ein Paar schläft.' and any('_ein-paar_q_rel' in r for r in readings):
            yield f'{text} The noun was treated as a quantifier.'
