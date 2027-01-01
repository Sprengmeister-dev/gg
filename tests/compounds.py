"""Right-headed nominal composition. Test actual ACE trees and linked MRS roles."""
import re
from pathlib import Path

FEMININE = """Spracherkennung Datensicherung Bildschirmaufnahme Fahrplanänderung
Sprachsteuerung Werbeeinblendung Gesichtserkennung Akkuladung Datenübertragung
Suchfunktion Bilderkennung Klimaanlage""".split()
# Predicates in order from the whole-word head to the leftmost modifier.
CHAINS = {
    'Die Bankenstadt ist groß.': ('stadt', 'bank_finance'),
    'Die Bankenstädte sind groß.': ('stadt', 'bank_finance'),
    'Die Ultraschalldiagnostik ist teuer.': ('diagnostik', 'ultraschall'),
    'Die Ultraschallmessung ist teuer.': ('messung', 'ultraschall'),
    'Die Schulwegesicherung ist wichtig.': ('sicherung', 'weg-n', 'schule'),
    'Die Wegeplanung ist wichtig.': ('planung', 'weg-n'),
    'Die Semmelfüllung ist gut.': ('Füllung', 'semmel'),
    'Die Torbeteiligungen fehlen.': ('beteiligung', 'tor'),
    'Die Torbilanz ist gut.': ('bilanz', 'tor'),
    'Der Radkranz fehlt.': ('kranz', 'rad'),
    'Die Radkränze fehlen.': ('kranz', 'rad'),
    'Er repariert den Radkranz.': ('kranz', 'rad'),
    'Die Schuhreparatur ist teuer.': ('reparatur', 'schuh'),
    'Die Anwendungsarchitektur ist gut.': ('architektur', 'anwendung'),
    'Die Satellitentechnik ist teuer.': ('technik', 'satellit'),
    'Die Angriffsmethode ist bekannt.': ('methode', 'angriff'),
    'Die Angriffssoftware ist teuer.': ('software', 'angriff'),
    'Er kennt den Fertigungstermin.': ('termin', 'fertigung'),
    'Das Überwachungsgerät ist kaputt.': ('gerät', 'überwachung'),
    'Die Oberflächentechnik ist teuer.': ('technik', 'oberfläche'),
    'Heute kauft die Firma Sprachbücher.': ('buch', 'sprache'),
    'Die Spracherkennung funktioniert.': ('erkennung', 'sprache'),
    'Spracherkennung funktioniert.': ('erkennung', 'sprache'),
    'Die Spracherkennung funktioniert, oder?': ('erkennung', 'sprache'),
    'Die neue Spracherkennung funktioniert.': ('erkennung', 'sprache'),
    'Die Bildschirmaufnahme von Peter funktioniert.': ('aufnahme', 'bildschirm'),
    'Die gute Bildschirmaufnahme funktioniert.': ('aufnahme', 'bildschirm'),
    'Die Fahrplanänderungen funktionieren.': ('aenderung', 'fahrplan'),
    'Er arbeitet mit den neuen Fahrplanänderungen.': ('aenderung', 'fahrplan'),
    'Der Preis des Geburtstagsgutscheins steigt.': ('gutschein', 'geburtstag'),
    'Er bezahlt mit den Geburtstagsgutscheinen.': ('gutschein', 'geburtstag'),
    'Ich sehe den Geburtstagsgutschein.': ('gutschein', 'geburtstag'),
    'Das Küchenstudio ist teuer.': ('studio', 'küche'),
    'Die Küchenstudios sind teuer.': ('studio', 'küche'),
    'Die Bücherlieferung kommt.': ('lieferung', 'buch'),
    'Das Sprachbuch ist teuer.': ('buch', 'sprache'),
    'Die neuen Sprachbücher sind teuer.': ('buch', 'sprache'),
    'Ich arbeite mit den Sprachbüchern.': ('buch', 'sprache'),
    'Die Spracherkennungssoftware funktioniert.': ('software', 'erkennung', 'sprache'),
    'Die Gesichtserkennungssoftware funktioniert.': ('software', 'erkennung', 'gesicht'),
    'Die Schulbuchausstellung ist gut.': ('ausstellung', 'buch', 'schule'),
    'Das Strassenprojekt ist teuer.': ('projekt', 'straße'),
    'Das Straßenprojekt ist teuer.': ('projekt', 'straße'),
}
STORED = {
    'Der Radsport ist teuer.': '_radsport_n_rel',
    'Die Zugangsdaten fehlen.': '_zugangsdatum_n_rel',
    'Die Sprachwissenschaft funktioniert.': '_sprachwissenschaft_n_rel',
    'Die Sprachsteuerung funktioniert.': '_sprachsteuerung_n_rel',
    'Die Datenbank funktioniert.': '_datenbank_n_rel',
    'Die Haustür ist offen.': '_haustür_n_rel',
    'Die Firma Wintergartenbau arbeitet.': 'CARG: "Wintergartenbau"',
    'Der Laden Kirchenallee ist teuer.': 'CARG: "Kirchenallee"',
}
BAD = {
    'Der Radskranz fehlt.', 'Die Radkranz fehlt.', 'Das Radkranz fehlt.',
    'Er bezahlt den Schuhreparatur.', 'Die Anwendungarchitektur ist gut.',
    'Die Anwendungssarchitektur ist gut.', 'Die Angriffmethode ist bekannt.',
    'Das Überwachunggerät ist kaputt.', 'Der Fertigungtermin ist bekannt.',
    'Die Arbeitstelle ist gut.', 'Die Arbeitssstelle ist gut.',
    'Die Arbeitstunde ist teuer.', 'Der Haussschutz ist gut.',
    'Das Bildungprojekt ist teuer.', 'Das Zahlungssergebnis ist gut.',
    'Ein neuer Sprachbuch ist teuer.', 'Der Sprachbuch ist teuer.',
    'Die Spracherkennung funktionieren.', 'Die Spracherkennungen funktioniert.',
    'Das Küchenstudios ist teuer.', 'Die spracherkennung funktioniert.',
    'Die SprachErkennung funktioniert.', 'Die Spracherkennung funktioniert oder?',
    'Die Spracherkennung funktioniert weil die Software gut ist.',
}
POS = {'Die Arbeitsstelle ist gut.', 'Der Arbeitgeber ist gut.',
       'Der Schadenersatz ist hoch.', 'Der Schadensersatz ist hoch.',
       'Die Schiffreise ist teuer.', 'Die Schiffsreise ist teuer.',
       'Der Liebesbrief ist gut.', 'Der Arbeitnehmer arbeitet.',
       'Die Arbeitsstunde ist teuer.', 'Der Hausstand ist teuer.',
       'Ich lese „Arbeitbericht“.', 'Die FDP-Bundestagsfraktion arbeitet.', 'Das DVD-Audio-Format ist gut.',
       'Die Bildschirm-Aufnahme funktioniert.'}
for noun in FEMININE:
    POS.add(f'Die {noun} funktioniert.')
    BAD.update(f'{art} {noun} funktioniert.' for art in ('Der', 'Das'))
SENTENCES = sorted(POS | BAD | CHAINS.keys() | STORED.keys())


def linked(row, chain):
    mrs, _, tree = row.partition(' ; ')
    # Remove variable property brackets before extracting individual EPs.
    simple = re.sub(r'([xehui]\d+) \[ [^\[\]]*\]', r'\1', mrs)
    eps = [(p.strip('"'), dict(re.findall(r'(\w+): (\w+)', body)))
           for p, body in re.findall(r'\[ ([^ <]+)<-?\d+:-?\d+> ([^\]]+)\]', simple)]
    qeq = set(re.findall(r'(h\d+) qeq (h\d+)', simple))
    links = [a for p, a in eps if p == 'compound_rel']
    if len(links) != len(chain)-1 or len(re.findall(r'\bnn-[\w-]+_infl_rule ', tree)) != len(links):
        return False
    for right, left in zip(chain, chain[1:]):
        if not any((r['LBL'], r['ARG0'], l['ARG0']) == (c['LBL'], c['ARG1'], c['ARG2'])
                   and l['ARG0'] == q['ARG0'] and (q['RSTR'], l['LBL']) in qeq
                   for p, r in eps if p == f'_{right}_n_rel'
                   for p, l in eps if p == f'_{left}_n_rel'
                   for p, q in eps if p == 'udef_q_rel'
                   for c in links):
            return False
    return True


def check(batch):
    errors = []
    for s, rows in zip(SENTENCES, batch):
        if bool(rows) != (s not in BAD):
            errors.append(f'{s} Unexpected parse count {len(rows)}')
        if s in CHAINS and any(not linked(row, CHAINS[s]) for row in rows):
            errors.append(f'{s} Check compound dependencies')
        if s in STORED and any(STORED[s] not in row or 'compound_rel' in row for row in rows):
            errors.append(f'{s} Check lexical priority or apposition')
        if s in POS and s.split()[1] in FEMININE and any('named_rel' in row for row in rows):
            errors.append(f'{s} Unexpected name fallback')
        if s == 'Das Sprachbuch ist teuer.' and len(rows) != 1:
            errors.append('Check order of umlaut and compounding')
    return errors


def productivity(parse, ace, image):
    """Withhold listed whole words. Probe one novel combination per rule."""
    root = Path(__file__).resolve().parents[1]
    source = (root/'compound-inflr.tdl').read_text()
    words = {word.lower() for file in ('lexicon.tdl', 'wiktionary.tdl', 'supplement.tdl')
             for word in re.findall(r'STEM < "([^"]+)" >', (root/file).read_text())}
    forms = re.findall(r'%prefix \(\* (\w+)\)\s+compound-stem-lrule .*?PRED "([^"]+)"', source)
    properties = re.findall(r'%prefix \(\* (\w+)\)\s+property-join-lrule .*?PRED "([^"]+)"', source)
    assert len(forms) + len(properties) + source.count(' hyphen-join-lrule &') == source.count('_infl_rule :=') > 0
    modifiers = {pred for _, pred in properties}
    heads = [('Die','messe'), ('Das','museum'), ('Der','bericht'),
             ('Die','datenbank'), ('Das','projekt'), ('Der','film')]
    test = {}
    for i, (left, pred) in enumerate(forms + properties):
        for art, head in heads[i%len(heads):] + heads[:i%len(heads)]:
            word = left.capitalize()+head
            if word.lower() not in words:
                test[f'{art} {word} ist gut.'] = (f'nn-{left}_infl_rule ', pred, f'_{head}_n_rel')
                break
    assert len(test) == len(forms) + len(properties)
    rows = parse(ace, image, list(test), trees=True)
    return [s for (s, keys), rs in zip(test.items(), rows)
            if not any(all(k in r for k in keys) and
                       ('compound_rel' in r) == (keys[1] not in modifiers) for r in rs)]
