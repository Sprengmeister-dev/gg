"""GG 1335. Require noun predicates, not merely a name fallback."""
from pathlib import Path
import re
import sys
import compounds

ROOT = Path(__file__).resolve().parents[1]
sys.path.append(str(ROOT / 'scripts'))
import hyphen_heads
sys.path.pop()

POS = {
    'Der En schläft.': '_en_n_rel',
    'Er arbeitet im Ern.': '_ern_n_rel',
    'Die En kommen.': '_en_n_rel',
    'Die Ern sind groß.': '_ern_n_rel',
    'Er kennt den Namen des Service.': '_service_n_rel',
    'Er kennt den Namen des Services.': '_service_n_rel',
    'Er kennt den Namen des Kundenservice.': '_kundenservice_n_rel',
    'Er kennt den Namen des Kundenservices.': '_kundenservice_n_rel',
    'Er zahlt zehn Franc.': '_franc_n_currency_rel',
    'Er zahlt zehn Francs.': '_franc_n_currency_rel',
    'Super Service.': '_service_n_rel',
    'Guter Service ist wichtig.': '_service_n_rel',
    'Gute Preise und astreiner Service!': '_service_n_rel',
    'Äusserst freundlicher Kundenservice, top Preise und Spitzenservice!': '_kundenservice_n_rel',
    'Die Online-Zeit der Nutzer ist gut.': '_zeit_n_rel',
    'Peter schläft.': 'CARG: "Peter"',
    'Peter sieht Maria.': 'CARG: "Maria"',
    'Der Service ist wunderbar.': '_service_n_rel',
    'Die Services sind wichtig.': '_service_n_rel',
    'Die Arbeit des Services ist wichtig.': '_service_n_rel',
    'Der PC ist gut.': '_pc_n_rel',
    'Die PCs sind gut.': '_pc_n_rel',
    'Die Pendants sind gut.': '_pendant_n_rel',
    'Das Chinesisch ist wichtig.': '_chinesisch_n_rel',
    'Das Thailändisch ist wichtig.': '_thailändisch_n_rel',
    'Die Cafés sind gut.': '_café_n_rel',
    'Die Werften sind wichtig.': '_werft_n_rel',
    'Die Chipsätze sind gut.': '_chipsatz_n_rel',
    'Er arbeitet ohne Vorbehalte.': '_vorbehalt_n_rel',
    'Er hat Vorbehalte.': '_vorbehalt_n_rel',
    'Die Vorgaben sind wichtig.': '_vorgabe_n_rel',
    'Die Annahme, dass er kommt, ist falsch.': 'annahme-n ',
    'Der Vorbehalt, dass er kommt, ist wichtig.': 'vorbehalt-n ',
    'Die Ware steht unter Eigentumsvorbehalt.': '_eigentumsvorbehalt_n_rel',
    'Das Server-Modul ist gut.': '_modul_n_component_rel',
    'Die Online-Netzwerke sind gut.': '_online-netzwerk_n_rel',
}
for word in ('Labor', 'Forschungslabor', 'Fotolabor'):
    for frame in ('Das {} ist wichtig.', 'Die {}e sind gut.', 'Die {}s sind gut.',
                  'Die Arbeit des {}s ist wichtig.'):
        POS[frame.format(word)] = f'_{word.lower()}_n_rel'
for left in ('Abhol Arzt Babysitter Bring Bürger Doctor Energieberatungs Fahr Geburtstags '
             'Karten Kinder Kunden Sekretariats Strand Stunden Telefon Wäsche').split():
    POS[f'Der {left}service ist gut.'] = f'_{left.lower()}service_n_rel'

FREE = {}
for block in (ROOT/'supplement.tdl').read_text().split('\n\n'):
    if re.search(r'-independent := (?:count-noun|evidence-count|propositional-count|nc-[piq]+-(?:count|evidence))-le\b', block):
        article = {'m':'Der', 'n':'Das', 'f':'Die'}[re.search(r'KEYAGR c-.-([mfn])', block)[1]]
        word = re.search(r'STEM < "([^"]+)"', block)[1]
        FREE[f'{article} {word} ist wichtig.'] = re.search(r'KEYREL "([^"]+)"', block)[1]
assert len(FREE) == 32

CHAINS = {
    'Die Online-Projekte sind gut.': ('projekt', 'online'),
    'Er arbeitet mit den Online-Projekten.': ('projekt', 'online'),
    'Die Online-Banken arbeiten.': ('bank_finance', 'online'),
    'Der Online-Dienst ist gut.': ('dienst', 'online'),
    'Der Internet-Dienst ist gut.': ('dienst', 'internet'),
    'Der Web-Dienst ist gut.': ('dienst', 'web'),
    'Der Online-Dienst AOL ist gut.': ('dienst', 'online'),
    'Die Web-Site AppleInsider ist gut.': ('site', 'web'),
    'Das Online-Archiv Berlin ist gut.': ('archiv', 'online'),
    'Die Peer-to-Peer-Netzwerke sind gut.': ('netzwerk','peer-to-peer'),
    'Die Peer-to-Peer-Konzepte sind wichtig.': ('konzept','peer-to-peer'),
    'Die Online-Mailarchive sind gut.': ('archiv','mail','online'),
    'Die Internet-Cafés sind gut.': ('café','internet'),
    'Er arbeitet mit den Online-Archiven.': ('archiv','online'),
    'Die Internet-Bücher sind gut.': ('buch','internet'),
    'Der Internet-PC ist gut.': ('pc','internet'),
    'Die News-Reader sind wichtig.': ('reader','news'),
}
for left in hyphen_heads.PREFIXES:
    CHAINS[f'Das {left}-Projekt ist gut.'] = ('projekt',left.lower())

BAD = ['Die Online-Projekten sind gut.', 'Er hat Vorgabe.', 'Er hat Gelegenheit.', 'Der Service sind gut.',
       'Das PC ist gut.', 'Die Netzwerks sind gut.', 'Der Internet-Café ist gut.',
       'Das Internet-Cafés ist gut.', 'Die Internet-Café sind gut.',
       'Die Online-Archiven sind gut.', 'Die online-Archive sind gut.',
       'Die Online-archive sind gut.', 'Die Peer-to-Peer-netzwerke sind gut.',
       'Die Annahme dass Peter schläft ist falsch.']
for left in hyphen_heads.PREFIXES:
    BAD.extend([f'Der {left}-Projekt ist gut.', f'Die {left}-Projekt sind gut.',
                f'Das {left}-Projekte ist gut.'])
BLOCK = {'Die Pce sind gut.': '_pc_n_rel', 'Die Pcs sind gut.': '_pc_n_rel',
         'Er hat Vorbehälte.': '_vorbehalt_n_rel'}
SENTENCES = [*POS,*FREE,*CHAINS,*BAD,*BLOCK]
assert len(SENTENCES) == len(set(SENTENCES))


def check(rows):
    assert hyphen_heads.pattern() in hyphen_heads.SPLIT.read_text()
    for text, rs in zip(SENTENCES, rows):
        key = POS.get(text) or FREE.get(text)
        if key and not any(key in row for row in rs):
            yield f'{text} Missing {key}.'
        if text in FREE and len(rs) != 1:
            yield f'{text} Expected exactly one independent noun.'
        if text in CHAINS and (len(rs) != 1 or not compounds.linked(rs[0], CHAINS[text])):
            yield f'{text} Expected one linked compound, got {len(rs)} readings.'
        if text in BAD and rs:
            yield f'{text} Unexpected acceptance.'
        if text in BLOCK and any(BLOCK[text] in row for row in rs):
            yield f'{text} Unexpected nominal reading.'
