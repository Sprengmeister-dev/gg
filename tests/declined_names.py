"""Check all reviewed name forms, both local agreement and semantic identity."""
from pathlib import Path
import re

ROOT = Path(__file__).resolve().parents[1]
FRAMES = {
    'na-s-f': 'Er sieht die {}.', 'gd-s-f': 'Er hilft der {}.',
    'n-s-m': 'Der {} wächst.', 'da-s-m': 'Er sieht den {}.',
    'g-s-m': 'Der Name des {} fehlt.',
    'na-s-n': 'Er sieht das {}.', 'd-s-n': 'Er hilft dem {}.',
    'g-s-n': 'Der Name des {} fehlt.',
    'c-p-g': 'Die {} fehlen.', 'nga-p-g': 'Die {} fehlen.',
    'd-p-g': 'Er hilft den {}.',
}
FORMS = {}
for block in (ROOT/'institution-names.tdl').read_text(encoding='utf8').split('\n\n')[1:]:
    tokens = re.search(r'STEM < "(.*?)" >', block)[1].split('", "')
    surface = ' '.join(tokens).replace('- ', '-')
    case = re.search(r'KEYAGR (.*?),', block)[1]
    name = re.search(r'KEYTAG "([^"]+)"', block)[1]
    FORMS[FRAMES[case].format(surface)] = name
EXTRA = {
    'Er hilft dem Deutschen Bundestag.': 'Deutscher Bundestag',
    'Er arbeitet bei der Deutschen Bank.': 'Deutsche Bank',
    'Die Deutsche Bank wächst.': 'Deutsche Bank',
    'Die Sitzung des Europäischen Parlaments beginnt.': 'Europäisches Parlament',
    'Er wohnt in den Vereinigten Staaten.': 'Vereinigte Staaten',
    'Er arbeitet in den Bayerischen Staatsgemäldesammlungen.': 'Bayerische Staatsgemäldesammlungen',
}
CONTROLS = [
    'Die deutsche Bank wächst.', 'Die deutschen Banken wachsen.',
    'Er sieht das weiße Haus.', 'Er ist Deutscher.', 'Er ist deutsch.',
    'Er liest die deutsche Zeitung.', 'Die Staatsgemäldesammlungen fehlen.',
]
NEG = [
    'Er arbeitet bei der Deutsche Bank.', 'Er arbeitet bei die Deutsche Bank.',
    'Das Deutsche Bank wächst.', 'Die Deutschen Bank wächst.',
    'Die Deutsche Banken wachsen.', 'Die Deutsche bank wächst.',
    'Die deutsche bank wächst.', 'Die Deutsche Katze schläft.',
    'Er sieht den Europäischen Kommission.', 'Der Europäische Parlament wächst.',
    'Die Europäische Union wachsen.', 'Er hilft der Europäische Union.',
    'Die Bayerische Staatsgemäldesammlungen wachsen.', 'Er sieht den Deutsche Bundestag.',
    'Der Deutschen Bundestag wächst.', 'Die Bank des Deutschen Bundestag wächst.',
    'Die Bank des Deutsches Bundestages wächst.', 'Er sieht den Deutschen Mann.',
    'Er sieht das Weiße Auto.', 'Er sieht die Roten Schuhe.', 'Der Weiße Mann schläft.',
]
SENTENCES = list(FORMS) + list(EXTRA) + CONTROLS + NEG


def check(rows):
    for text, readings in zip(SENTENCES, rows):
        if text in NEG:
            if readings:
                yield f'{text} Unexpected name or agreement.'
        elif not readings:
            yield f'{text} No analysis.'
        elif text in CONTROLS:
            if any(' org-' in r for r in readings):
                yield f'{text} Ordinary adjective promoted to a fixed name.'
        else:
            expected = EXTRA.get(text, FORMS.get(text))
            if not any(f'CARG: "{expected}"' in r and ' org-' in r for r in readings):
                yield f'{text} Missing named entity {expected}.'
