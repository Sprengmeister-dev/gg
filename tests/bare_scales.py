"""Quantifiable does not entail freely determinerless in the singular."""
import csv
from pathlib import Path

from coord_root import SENTENCE_ROOTS
from pnc import quantified

with (Path(__file__).resolve().parents[1] / 'scripts/abstracts.tsv').open(encoding='utf8') as src:
    WORDS = {r['lemma']: r['predicate'] for r in csv.DictReader(src, delimiter='\t')
             if r['evidence'] == 'scalar-review'}
if not WORDS:
    raise ValueError('No scalar senses to test')
GOOD = {template.format(word): pred for word, pred in WORDS.items()
        for template in ('{} ist wichtig.', 'Ich brauche {}.', 'Ich spreche von {}.')}
GOOD.update({
    'Es gibt Bedarf.': '_bedarf_n_rel',
    'Gibt es dafür wirklich Bedarf?': '_bedarf_n_rel',
    'Er hat großen Bedarf.': '_bedarf_n_rel',
    'Er hat Bedarf an Wasser.': '_bedarf_n_rel',
    'Die Firma macht Gewinn.': '_gewinn_n_rel',
    'Er verliert Gewicht.': '_gewicht_n_rel',
    'Die Lampe gibt Licht.': '_licht_n_rel',
    'Es gibt zu wenig Wohnraum.': '_wohnraum_n_rel',
    'Wir brauchen gute Infrastruktur.': '_infrastruktur_n_rel',
    'Er arbeitet mit moderner Technik.': '_technik_n_rel',
    'Die Karosserie bestand aus Duroplast.': '_duroplast_n_rel',
    'Mobilfunk ist wichtig.': '_mobilfunk_n_rel',
})
KEEP = ['Er kauft jungem Personal Material.', 'Er verkauft altem Personal Material.',
        'Er kauft armen Kindern frisches Brot.', 'Er verkauft dem Kranken Wasser.',
        'Er verkauft Kranken Wasser.', 'Er kauft dem jungen Futter.',
        'Er verkauft dem jungen Mann Material.', 'Er verkauft jungen Männern Material.',
        'Er verkauft den jungen Männern Material.', 'Er verkauft dem alten Material.',
        'Er verkauft dem Mann Material.', 'Er kauft dem Mann Material.', 'Er verkauft der Frau Material.',
        'Er kauft Kindern Material.', 'Er kauft dem Kleinen Material.',
        'Er kauft dem kleinen Jungen teures Material.', 'Er kauft teures Material.',
        'Er verkauft teures Material.', 'Er verkauft dem Mann das teure.',
        'Sie arbeitet mit teurem Material.', 'Er trinkt roten und sie trinkt weißen.']
BAD = ['Er verkauft kaltem Wasser.', 'Er verkauft altem Material.',
       'Er verkauft teurem Material.', 'Er kauft billigem Material.',
       'Er verkauft billigem Material.', 'Er verwendet teurem Material.',
       'Er hat großen Nachfrage.', 'Die Leistung sind gut.',
       'Er kauft teurem Material.', 'Er hilft dem Bedarfes.',
       'Er braucht Telefon.', 'Er kauft Lampe.', 'Er spricht von Wohnung.',
       'Er braucht Haus.', 'Er hat Bett.', 'Er hat großen Licht.',
       'Er legt Wert von dem Buch.', 'Er sieht Bezug.', 'Er kauft Wert.',
       'Es gibt bedarf.', 'Gibt es dafür Bedarf']
AGR = {f'{word} sind wichtig.': pred for word, pred in WORDS.items()}
SENTENCES = [*GOOD, *BAD, *AGR, *KEEP]


def run(parse, ace, image):
    rows = parse(ace, image, SENTENCES, roots=SENTENCE_ROOTS, trees=True)
    for text, readings in zip(SENTENCES, rows):
        bare = [r for r in readings if ' empty-det-sg ' in r]
        if text in KEEP and not readings:
            yield f'Missing dative, theme or ellipsis: {text}'
        elif text in BAD and readings:
            yield f'Bad case, determiner or spelling: {text}'
        elif text in GOOD:
            target = GOOD[text]
            if not any(quantified(r, target) for r in readings):
                yield f'Missing quantified {target} in {text}'
            if any(' spielraum-location-n ' in r for r in bare):
                yield f'Count sense used as mass noun: {text}'
        elif text in AGR and any(quantified(r, AGR[text]) for r in bare):
            yield f'Singular reading with plural verb: {text}'
