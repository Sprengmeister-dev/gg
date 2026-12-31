"""The classifier, legal form and inner name occupy different semantic slots."""
from pathlib import Path
import sys

from coord_root import SENTENCE_ROOTS
from coord_series import predicates
from proper_names import named_arguments

sys.path.insert(0, str(Path(__file__).resolve().parents[1]))
from scripts.fixed_names import NAMES

FIXED = {}
for (use, agr, _), names in NAMES.items():
    article, oblique = {
        'c-s-f': ('die ', 'der '), 'c-s-m': ('den ', 'dem '),
        'c-s-n': ('das ', 'dem '), 'c-p-g': ('die ', 'den '),
    }[agr] if use != 'bare' else ('', '')
    for name in names:
        FIXED[f'Er kennt {article}{name}.'] = name
        FIXED[f'Er hilft {oblique}{name}.'] = name
FRAMES = {
    'Die Firma {} wächst.': '_firma_n_rel',
    'Er kennt das Unternehmen {}.': '_unternehmen-n_n_rel',
    'Er hilft dem Konzern {}.': '_konzern_n_rel',
    'Die Mitarbeiter der Firma {} arbeiten.': '_firma_n_rel',
}
LEGAL = {text.format(f'{name} {suffix}'): (pred, name, f'_{suffix.lower()}_n_rel')
         for suffix in ('AG', 'GmbH', 'KG') for name in ('Siemens', 'Müller')
         for text, pred in FRAMES.items()}
PERSONAL = {text.format(f'{given} {last} {suffix}'): (pred, given, last, f'_{suffix.lower()}_n_rel')
            for given, last in [('Peter', 'Müller'), ('Emil', 'Egger')]
            for suffix in ('AG', 'GmbH', 'KG')
            for text, pred in [*FRAMES.items(), ('Die {} wächst.', None),
                               ('Er hilft der {}.', None)]}
REGISTERED = {text.format(name): (pred, name) for name in (
    'Deutsche Bank', 'Deutsche Bahn', 'Deutsche Post', 'Deutsche Telekom', 'Credit Suisse', 'DZ Bank',
) for text, pred in FRAMES.items()}
STACKED = {
    'Das Deutsche Rote Kreuz hilft.': 'Deutsches Rotes Kreuz',
    'Er hilft dem Deutschen Roten Kreuz.': 'Deutsches Rotes Kreuz',
    'Der Name des Deutschen Roten Kreuzes ist bekannt.': 'Deutsches Rotes Kreuz',
    'Er wohnt in den Vereinigten Arabischen Emiraten.': 'Vereinigte Arabische Emirate',
    'Die Vereinigten Arabischen Emirate sind groß.': 'Vereinigte Arabische Emirate',
}
CONTROL = ['Die Siemens AG wächst.', 'Die Deutsche Bank wächst.', 'Die deutsche Bank wächst.',
           'Die Firma Müller wächst.', 'Er liest das Buch „Der Mann“.']
BAD = [
    'Die Firma Peter Müller AG wachsen.', 'Der Peter Müller AG wächst.',
    'Die Firma Peter Müller AG GmbH wächst.', 'Die Firma Peter die Müller AG wächst.',
    'Er hilft die Peter Müller AG.', 'Die Firma Peter, Müller AG wächst.',
    'Die Firma Siemens AG wachsen.', 'Das Firma Siemens AG wächst.',
    'Er hilft die Firma Müller GmbH.', 'Er hilft der Unternehmen Siemens AG.',
    'Das Unternehmen Müller GmbH wachsen.', 'Die Firma Kinder AG wächst.',
    'Die Firma Siemens AG GmbH wächst.', 'Die Firma die Siemens AG wächst.',
    'Die Firma Siemens, AG wächst.', 'Die Firma, Siemens AG wächst.',
    'Die Frau Siemens AG wächst.', 'Der Tisch Siemens AG wächst.',
    'Die Firma Deutschen Bank wächst.', 'Das Unternehmen Deutschen Bahn wächst.',
    'Die Firma die Deutsche Bank wächst.', 'Er kennt die Firma die Deutsche Bahn.', 'Die Firma Deutsche Bank wachsen.',
    'Das Unternehmen Deutsche Katze wächst.', 'Die Firma Europäische Union wächst.',
    'Das Deutsche Roten Kreuz hilft.', 'Das Deutschen Rote Kreuz hilft.',
    'Das Deutsche Rote Kreuz helfen.', 'Die Vereinigten Arabischen Emirate wächst.',
    'Er hilft dem Deutsche Roten Kreuz.', 'Er hilft dem Deutschen Rote Kreuz.',
    'Er hilft den Vereinigten Arabischen Emirate.', 'Er hilft die Champions League.',
    'Er kennt den Champions League.', 'Er kennt die Champions league.',
    'Er hilft die Wall Street.', 'Er hilft den Green Deal.',
]
SENTENCES = [*FIXED, *LEGAL, *PERSONAL, *REGISTERED, *STACKED, *CONTROL, *BAD]


def correct(row, text):
    args = named_arguments(row)
    if text in PERSONAL:
        classifier, given, name, form = PERSONAL[text]
    elif text in LEGAL:
        classifier, name, form = LEGAL[text]
    else:
        classifier, name = REGISTERED[text]
    eps = list(predicates(row))
    links = {(p.get('ARG1'), p.get('ARG2')) for p in eps if p['name'] == 'appos_rel'}
    ids = {p['name']: p['ARG0'] for p in eps if 'ARG0' in p}
    if text in PERSONAL:
        if name not in args or given not in args or form not in ids:
            return False
        whole = (ids[form], args[name]) in links and any(
            p['name'] == 'compound_rel' and p.get('ARG1') == args[name]
            and p.get('ARG2') == args[given] for p in eps)
        if not classifier:
            return whole and ' company-label-' not in row
        return whole and (ids.get(classifier), ids[form]) in links
    if name not in args or classifier not in ids:
        return False
    host, tag = ids[classifier], args[name]
    if text in REGISTERED:
        return ' company-label-registered ' in row and (host, tag) in links
    return (' company-label-legal ' in row and form in ids and
            (host, ids[form]) in links and (ids[form], tag) in links)


def run(parse, ace, image):
    for text, rows in zip(SENTENCES, parse(ace, image, SENTENCES, roots=SENTENCE_ROOTS, trees=True)):
        if text in BAD:
            if rows:
                yield f'{text} Unlicensed designation.'
        elif not rows:
            yield f'{text} Missing analysis.'
        elif text in PERSONAL:
            if not all(correct(row, text) for row in rows):
                yield f'{text} The first and last name must jointly identify the company.'
        elif text in LEGAL or text in REGISTERED:
            if not any(correct(row, text) for row in rows):
                yield f'{text} Check the classifier, company and name.'
        elif text in CONTROL:
            if any(' company-label-' in row for row in rows):
                yield f'{text} Spurious company name.'
        else:
            expected = FIXED.get(text) or STACKED[text]
            if not any(expected in named_arguments(row) for row in rows):
                yield f'{text} Missing name {expected}.'
