"""Check each licensed sense, case agreement and count/abstract contrasts."""
import csv
from pathlib import Path
import re

from pnc import quantified
from questions import linked

ROOT = Path(__file__).resolve().parents[1]
with (ROOT / "scripts/abstracts.tsv").open(encoding="utf8") as src:
    ENTRIES = list(csv.DictReader(src, delimiter="\t"))
PRED = {r['lemma']: r['predicate'] for r in ENTRIES}
assert len(ENTRIES) == len(PRED) == len(set(PRED.values()))
# One common template also works for abstract subjects outside the training data.
INVENTORY = {f'{word} ist wichtig.': pred for word, pred in PRED.items()}
FRAMES = {
    'Er sucht Gerechtigkeit.': ('Gerechtigkeit', '_suchen_v_n-a-haben_rel'),
    'Er besitzt Wissen.': ('Wissen', '_besitzen_v_n-a-haben_rel'),
    'Wissen besitzt er.': ('Wissen', '_besitzen_v_n-a-haben_rel'),
    'Er empfindet tiefe Trauer.': ('Trauer', '_empfinden_v_n-a-haben_rel'),
    'Tiefe Trauer empfindet er.': ('Trauer', '_empfinden_v_n-a-haben_rel'),
    'Er spürt große Erleichterung.': ('Erleichterung', '_spüren_v_n-a-haben_rel'),
    'Sie verdient großen Respekt.': ('Respekt', '_verdienen_v_n-a-haben_rel'),
    'Er hat großen Ehrgeiz.': ('Ehrgeiz', '_haben_v_n-a-haben_rel'),
    'Er hat starken Willen.': ('Wille', '_haben_v_n-a-haben_rel'),
    'Er hat großes Vertrauen.': ('Vertrauen', '_haben_v_n-a-haben_rel'),
    'Großes Vertrauen hat er.': ('Vertrauen', '_haben_v_n-a-haben_rel'),
    'Er spürt tiefen Hass.': ('Hass', '_spüren_v_n-a-haben_rel'),
    'Sie begegnet großem Widerstand.': ('Widerstand', '_begegnen_v_n-d-sein_rel'),
    'Großem Widerstand begegnet sie.': ('Widerstand', '_begegnen_v_n-d-sein_rel'),
    'Er begegnet großem Misstrauen.': ('Misstrauen', '_begegnen_v_n-d-sein_rel'),
    'Sie arbeitet mit großer Sorgfalt.': ('Sorgfalt', '_mit_p_rel'),
    'Sie arbeitet ohne Unterstützung.': ('Unterstützung', '_ohne_p_rel'),
    'Trotz großer Erschöpfung arbeitet er.': ('Erschöpfung', '_trotz_p_rel'),
    'Wegen großen Vertrauens arbeitet er.': ('Vertrauen', '_wegen_p_rel'),
}
CONTROL = {
    'Er hat keinen Willen.': '_wille_n_rel',
    'Er hat einen starken Willen.': '_wille_n_rel',
    'Er hat Kraft.': '_kraft-n_n_rel',
    'Er spürt Zorn.': '_zorn_n_rel',
    'Er empfindet Stolz.': '_stolz_n_rel',
    'Kapitalismen sind wichtig.': '_kapitalismus_n_rel',
    'Rassismen sind wichtig.': '_rassismus_n_rel',
    'Die Feminismen sind wichtig.': '_feminismus_n_rel',
    'Die Kapitalismen sind wichtig.': '_kapitalismus_n_rel',
    'Der Kapitalismus ist wichtig.': '_kapitalismus_n_rel',
    'Ich brauche deine Unterstützung.': '_unterstützung_n_rel',
    'Wir brauchen eine Entscheidung.': '_entscheidung_n_rel',
    'Er hat große Angst.': '_angst_n_rel',
    'Er hat viel Vertrauen.': '_vertrauen_n_rel',
}
REJECT = [
    'Er hat große Vertrauen.', 'Er hat viele Vertrauen.', 'Er hat großen Vertrauen.',
    'Wissen sind wichtig.', 'Er benötigt großen Unterstützung.',
    'Er empfindet tiefen Trauer.', 'Er spürt großem Hass.',
    'Er hat große Respekt.', 'Er verdient großen respekt.',
    'Wegen Vertrauens arbeitet er.', 'Er kauft Möglichkeit.', 'Er trifft Entscheidung.',
    'Er hat Gelegenheit.', 'Er kauft Fähigkeit.', 'Er sieht Einheit.',
    'Er hat Universität.', 'Er hat große Möglichkeit.', 'Er sieht Persönlichkeit.',
]
HOMONYM = {'Er hat starken Wille.': 'Wille',
           'Die Kapitalismusse sind wichtig.': 'Kapitalismus',
           'Die Kapitalismussen sind wichtig.': 'Kapitalismus'}
SENTENCES = [*FRAMES, *CONTROL, *REJECT, *HOMONYM]
assert len(SENTENCES) == len(set(SENTENCES))


def check(rows):
    for text, readings in zip(SENTENCES, rows):
        if text in FRAMES:
            word, selector = FRAMES[text]
            noun = PRED[word]
            if len(readings) != 1 or not (quantified(readings[0], noun)
                                          and linked(readings[0], selector, 'ARG2', noun)):
                yield f'{text} Check unique quantified object of {selector}.'
        elif text in CONTROL:
            if not any(CONTROL[text] in r for r in readings):
                yield f'{text} Missing {CONTROL[text]}.'
        elif text in HOMONYM:
            if any(PRED[HOMONYM[text]] in r for r in readings):
                yield f'{text} Unexpected common noun inflection.'
        elif readings:
            yield f'{text} Unexpected analysis.'


def inventory(parse, ace, image):
    for source in {r['source'] for r in ENTRIES}:
        text = (ROOT / (source + '.tdl')).read_text(encoding='utf8')
        actual = re.findall(r'(?m)^\S+ := (?:abstract-common-noun|nc-[piq]+-abstract)-le &\n'
                            r'(?:(?!\n\n)[\s\S])*?KEYREL "([^"]+)"', text)
        expected = [r['predicate'] for r in ENTRIES if r['source'] == source]
        if sorted(actual) != sorted(expected):
            yield f'{source} does not match the abstract noun inventory.'
    sentences = list(INVENTORY)
    for i in range(0, len(sentences), 400):
        batch = sentences[i:i+400]
        for text, readings in zip(batch, parse(ace, image, batch)):
            if sum(quantified(r, INVENTORY[text]) for r in readings) != 1:
                yield f'{text} Expected exactly one quantified {INVENTORY[text]}.'
