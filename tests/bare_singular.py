"""Test zero determiners by sense, predicate position and fixed PP."""
import re

from questions import linked

# Require both a lexical noun and a quantifier on the very same index.
NOUNS = {
    'Sie braucht Klarheit.': 'klarheit',
    'Er machte mir Hoffnung.': 'hoffnung',
    'Sie sorgt für Unruhe.': 'unruhe',
    'Religion ist die Erbin vieler Namen.': 'religion',
    'Er hat Spaß.': 'spass',
    'Er hat Kundschaft.': 'kundschaft',
    'Er ist bei Hochwasser hier.': 'hochwasser',
    'Er macht mir große Hoffnung.': 'hoffnung',
    'Sie braucht ärztliche Hilfe.': 'hilfe',
    'Er übt Kritik.': 'kritik',
    'Sie hat Geduld.': 'geduld',
    'Er hat Mut.': 'mut',
    'Sie braucht Erholung.': 'erholung',
    'Er hat Verständnis.': 'verständnis',
    'Er hat Ärger.': 'ärger',
    'Sie findet Anerkennung.': 'anerkennung',
    'Er braucht Aufmerksamkeit.': 'aufmerksamkeit',
    'Es gibt Aufregung.': 'aufregung',
    'Das findet Beachtung.': 'beachtung',
    'Sie braucht Beratung.': 'beratung',
    'Er braucht Entspannung.': 'entspannung',
    'Er braucht Freiheit.': 'freiheit',
    'Sie macht mir Freude.': 'freude',
    'Sie braucht Pflege.': 'pflege',
    'Er nimmt Rücksicht.': 'rücksicht',
    'Sie braucht Sicherheit.': 'sicherheit',
    'Er hat Stress.': 'stress',
    'Sie braucht Unterhaltung.': 'unterhaltung',
    'Das sorgt für Verwirrung.': 'verwirrung',
    'Er braucht Zustimmung.': 'zustimmung',
    'Sie braucht Ruhe.': 'ruhe',
}
ROLES = {
    'Er ist passionierter Radfahrer.': 'radfahrer',
    'Sie ist Architektin.': 'architektin',
    'Er ist ehemaliger Bürgermeister.': 'bürgermeister',
    'Er ist Musiker.': 'musiker',
    'Sie ist langjährige Mitarbeiterin.': 'mitarbeiterin',
    'Er ist Kunde.': 'kunde',
    'Er ist langjähriger Kunde.': 'kunde',
    'Er ist langjähriger Lehrer.': 'lehrer',
    'Er ist ehemaliger Lehrer.': 'lehrer',
    'Sie ist Kundin.': 'kundin',
    'Er ist Gast.': 'gast',
    'Sie ist Mitglied.': 'mitglied',
    'Das ist Ausgangspunkt der Reise.': 'ausgangspunkt',
}
LINKS = {
    'Er machte mir Hoffnung.': ('_machen_v_n-a-d-haben_rel', 'ARG2', '_hoffnung_n_rel'),
    'Sie sorgt für Unruhe.': ('_sorgen_v_n-für-haben_rel', 'ARG2', '_unruhe_n_rel'),
    'Sie spricht über Funk.': ('_über-funk_a_rel', 'ARG1', '_sprechen_v_n-haben_rel'),
    'Er steht vor Gericht.': ('_vor-gericht_a_rel', 'ARG1', '_stehen_v_n-haben_rel'),
}
OTHER = {
    'Er ist vor Gericht.': '_vor-gericht_a_rel',
    'Sie geht vor Gericht.': '_vor-gericht_a_rel',
    'Er steht vor dem Gericht.': '_gericht_n_rel',
    'Sie spricht über den Funk.': '_funk_n_rel',
    'Sie braucht die Klarheit.': '_klarheit_n_rel',
    'Er hat eine Hoffnung.': '_hoffnung_n_rel',
    'Die Hoffnungen bleiben.': '_hoffnung_n_rel',
    'Er ist besser.': '_gut_a_rel',
    'Er ist ein besserer Lehrer.': '_gut_a_rel',
    'Er ist ein guter Lehrer.': '_gut_a_rel',
    'Sie ist eine gute Lehrerin.': '_gut_a_rel',
    'Gute Lehrer schlafen.': '_gut_a_rel',
    'Gute Beratung hilft.': '_gut_a_rel',
    'Er sieht einen guten Lehrer.': '_gut_a_rel',
    'Er hat gute Hoffnung.': '_gut_a_rel',
    'Das Vertrauen der Bankkunden ist groß.': 'compound_rel',
    'Er ist Bankkunde.': 'compound_rel',
    'Die Kunden schlafen.': '_kunde_n_rel',
    'Er hat einen guten Kunden.': '_kunde_n_rel',
    'Die Frau hilft dem guten Kunden.': '_kunde_n_rel',
    'Er ist ein sehr guter Kunde.': '_kunde_n_rel',
    'Er ist ein guter Kunde.': '_kunde_n_rel',
    'Er sieht den Kunden.': '_kunde_n_rel',
    'Er sieht Kunden.': '_kunde_n_rel',
    'Kunden schlafen.': '_kunde_n_rel',
    'Sie hilft dem Kunden.': '_kunde_n_rel',
}
NEGATIVE = [
    'Er ist guter Radfahrer.', 'Er sieht passionierten Radfahrer.',
    'Architektin schläft.', 'Er hilft langjähriger Mitarbeiterin.',
    'Er kennt erfahrenen Musiker.',
    'Er ist guter Lehrer.', 'Er ist guter Kunde.', 'Sie ist gute Lehrerin.',
    'Er ist guter Arzt.', 'Er ist guter.', 'Er ist besserer.',
    'Er sieht guten Lehrer.', 'Kunde schläft.', 'Er sieht Kunde.', 'Er sieht Kundin.', 'Die Frau sieht Mitglied.',
    'Mann schläft.', 'Kind liest Buch.', 'Die Frau kauft Tisch.', 'Ich sehe Hund.',
    'Er kauft Gericht.', 'Er steht vor Kirche.', 'Er steht vor gericht.',
    'Sie spricht über funk.', 'Er hat Kunde gesehen.',
]
# An unknown family name is possible here, but never the fixed expression.
NAME = 'Er steht vor Gerichter.'
SENTENCES = list(dict.fromkeys([*NOUNS, *ROLES, *LINKS, *OTHER, *NEGATIVE, NAME]))


def quantified(reading, noun):
    # An MRS can contain several occurrences of udef_q_rel.
    def indices(pred):
        return set(re.findall(re.escape('"' + pred + '"') + r'<[^>]*> LBL: h\d+ ARG0: (x\d+)', reading))
    return bool(indices('udef_q_rel') & indices(noun))


def check(rows):
    for text, readings in zip(SENTENCES, rows):
        if text == NAME:
            if any('_vor-gericht_a_rel' in r for r in readings):
                yield f'{text} Incorrect inflection of fixed expression.'
            continue
        if text in NEGATIVE:
            if readings:
                yield f'{text} Unexpected bare singular or malformed expression.'
            continue
        if not readings:
            yield f'{text} Missing reading.'
            continue
        if text in NOUNS or text in ROLES:
            noun = '_' + (NOUNS.get(text) or ROLES[text]) + '_n_rel'
            if not any(quantified(r, noun) and
                       (text not in ROLES or linked(r, '_sein_v_id-sein_rel', 'ARG2', noun))
                       for r in readings):
                yield f'{text} Missing quantified noun or predicate link.'
        if text in LINKS and not all(linked(r, *LINKS[text]) for r in readings):
            yield f'{text} Wrong argument in fixed expression or abstract noun.'
        if text in OTHER and not any(OTHER[text] in r for r in readings):
            yield f'{text} Lost ordinary reading.'
        if text in ('Er ist Kunde.', 'Sie ist Kundin.', 'Er steht vor Gericht.',
                    'Er ist vor Gericht.', 'Sie spricht über Funk.') and len(readings) != 1:
            yield f'{text} Expected one reading, got {len(readings)}.'
