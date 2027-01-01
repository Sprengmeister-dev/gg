"""Government and scope of time expressions and circumstantial PPs."""
from pathlib import Path
import re

from coord_root import SENTENCE_ROOTS
from questions import linked

LINKS = {
    'Er kommt binnen zwei Stunden.': ('_binnen_p_rel', 'ARG2', '_stunde_n_rel'),
    'Er kommt binnen 17 Tagen.': ('_binnen_p_rel', 'ARG2', '_tag_n_rel'),
    'Er kommt binnen eines Jahres.': ('_binnen_p_rel', 'ARG2', '_jahr_n_rel'),
    'Er kommt entgegen dem Rat.': ('_entgegen_p_rel', 'ARG2', '_rat_n_rel'),
    'Er handelt entgegen dem Trend.': ('_entgegen_p_rel', 'ARG2', '_trend_n_rel'),
}
for degree in ('knapp', 'rund', 'ungefähr', 'gut'):
    for text, noun in (('einem Monat', 'monat'), ('einem halben Jahr', 'jahr'), ('einer Woche', 'woche')):
        LINKS[f'Er kam vor {degree} {text}.'] = (f'_{degree}_a_bound_rel', 'ARG1', f'_{noun}_n_rel')
for base in ('Einsturz', 'Brand', 'Lawinen', 'Lebens', 'Verletzungs', 'Ansteckungs'):
    LINKS[f'Sie wurde wegen {base}gefahr gesperrt.'] = ('_wegen_p_rel', 'ARG2', f'_{base.lower()}gefahr_n_rel')

GOOD = [
    'Er war mit in den Schlagzeilen.', 'Er lebt mit in dem Garten.',
    'Er war mit dem Mann im Garten.',
    'Er arbeitet knapp einen Tag.', 'Er hat knapp einen Tag gearbeitet.',
    'Knapp einen Tag hat er gearbeitet.', 'Er kam vor knapp einem Tag.',
    'Er hat geschlafen vor knapp einem Jahr.',
    'Er kommt binnen einer Stunde.', 'Er kommt binnen der Frist.',
    'Er kam binnen einem Jahr.', 'Er kam binnen eines Monats.',
    'Er kommt entgegen allen Erwartungen.', 'Er kommt entgegen aller Erwartungen.',
    'Er kommt entgegen früherer Absichten.', 'Er kommt entgegen den Erwartungen.',
    'Er kommt ihm entgegen.', 'Er ist ihm entgegengekommen.',
    'Er geht dem Mann entgegen.', 'Er kam vor einem halben Jahr.',
    'Er kam vor knapp zwei Jahren.', 'Er hat knapp zehn Euro.',
    'Er fehlt wegen akuter Gefahr.', 'Die Brücke wurde wegen der Einsturzgefahr gesperrt.',
    'Er blieb bis zuletzt.', 'Bis zuletzt blieb er ruhig.', 'Er möchte bis zuletzt arbeiten.',
    'Tags darauf kam er.', 'Er kam tags darauf.', 'Er kam zuletzt.',
    'Er wohnt in der Emilia-Romagna.', 'Er kommt aus der Emilia-Romagna.',
    'Er sieht die Emilia-Romagna.',
]
BAD = [
    'Er war mit mit im Garten.', 'Er war mit im den Garten.',
    'Er wohnt mit der Mann.',
    'Er kommt binnen dem Buch.', 'Er kommt binnen einen Tag.',
    'Er kommt binnen drei Tage.', 'Er kommt binnen den Tag.',
    'Er kommt entgegen die Erwartungen.', 'Er kommt entgegen den Rat.',
    'Er kam vor knapp eines Jahres.', 'Er kam vor knapp einen Tag.',
    'Er kam vor knapp dem Jahr.', 'Er kam vor knapp einem Mann.',
    'Er kam vor knapp knapp einem Jahr.', 'Er kam Tags darauf.',
    'Er kam tags Darauf.', 'Er kam tags, darauf.', 'Er kam bis, zuletzt.',
    'Er ging bis Zuletzt.', 'Er fehlt wegen Frau.', 'Er fehlt wegen Mann.',
    'Er fehlt wegen akute Gefahr.', 'Er lebt in Emilia-Romagna.',
    'Er kommt aus dem Emilia-Romagna.', 'Er lebt in der Emilia- Romagna.',
    'Er lebt in der Emilia-romagna.',
]
SENTENCES = [*LINKS, *GOOD, *BAD]


def run(parse, ace, image):
    # Require a reviewed mapping for each stored Gefahr head, even when
    # the productive compound route is blocked by a lexicalized reading.
    root = Path(__file__).resolve().parents[1]
    keys = {key for name in ('lexicon', 'wiktionary')
            for key in re.findall(r'KEYREL "(_[A-Za-zäöüß]*gefahr_n_rel)"',
                                  (root / (name + '.tdl')).read_text())}
    selected = re.findall(r':= risk-cause-le &\s+\[ SYNSEM.LKEYS.--COMPKEY "([^"]+)"',
                          (root / 'supplement.tdl').read_text())
    if sorted(keys) != sorted(selected):
        yield f'Check risk predicate mappings: {keys ^ set(selected)}, {len(selected)} entries.'
    rows = parse(ace, image, SENTENCES, trees=True, roots=SENTENCE_ROOTS)
    for text, rs in zip(SENTENCES, rows):
        if bool(rs) != (text not in BAD):
            yield f'{text} Unexpected acceptability.'
        elif text in LINKS and not any(linked(r, *LINKS[text]) for r in rs):
            yield f'{text} Expected semantic dependency {LINKS[text]}.'
