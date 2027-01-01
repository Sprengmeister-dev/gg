"""Test both arguments of the compound relation and inflection at the right boundary."""
import re
from coord_root import SENTENCE_ROOTS
from questions import linked

# Keys are the source predicates. A dictionary head can have several senses.
GOOD = {
    'Der Stimmanteil ist groß.': ('stimme', 'anteil'),
    'Die Schweinehalter kommen.': ('schwein', 'halter'),
    'Er hilft den Schweinehaltern.': ('schwein', 'halter'),
    'Die Erwachsenenvertretung kommt.': ('erwachsen', 'vertretung'),
    'Das Grundschulprojekt ist teuer.': ('grundschule', 'projekt'),
    'Das Musikschulprojekt ist teuer.': ('musikschule', 'projekt'),
    'Die Musikschulverbände wachsen.': ('musikschule', 'verband'),
    'Das Wohnbauprojekt ist teuer.': ('wohnbau', 'projekt'),
    'Das Redebedürfnis ist groß.': ('rede', 'bedürfnis'),
    'Das Analyseunternehmen wächst.': ('analyse', 'unternehmen-n'),
    'Das Strompreisprojekt ist teuer.': ('strompreis', 'projekt'),
    'Der Revierförster kommt.': ('revier', 'förster'),
    'Die Teilnahmeberechtigung ist wichtig.': ('teilnahme', 'berechtigung'),
    'Die Hospizarbeit ist wichtig.': ('hospiz', 'arbeit'),
    'Die Bundespolizeidirektion kommt.': ('bundespolizei', 'direktion'),
    'Die Brauereigruppe wächst.': ('brauerei', 'gruppe'),
    'Das Transparenzgesetz ist wichtig.': ('transparenz', 'gesetz'),
    'Die Landesligaspieler kommen.': ('landesliga', 'spieler'),
    'Die Pappwaben sind leicht.': ('pappe-substance', 'wabe'),
    'Das Wellnessprojekt ist teuer.': ('wellness', 'projekt'),
    'Der Betreiberkonzern wächst.': ('betreiber', 'konzern'),
    'Der Wiederaufbaufonds ist groß.': ('wiederaufbau', 'fonds'),
}
BAD = ['Die Schweinehaltern kommen.', 'Die Revierförsterin kommen.',
       'Das Grundschulprojekt sind teuer.', 'Der Musikschulprojekt ist teuer.',
       'Die Brauereigruppe wachsen.', 'Die Hospizarbeit sind wichtig.',
       'Der Transparenzgesetz ist wichtig.', 'Die Musikschulverbänden wachsen.']
SENTENCES = [*GOOD, *BAD]


def component(reading, role, lemma):
    return any(linked(reading, 'compound_rel', role, pred)
               for pred in re.findall(f'_{lemma}(?:-w[a-f0-9]+)?_n_rel', reading))


def run(parse, ace, image):
    rows = parse(ace, image, SENTENCES, roots=SENTENCE_ROOTS, trees=True)
    for text, readings in zip(SENTENCES, rows):
        if text in BAD:
            if readings:
                yield f'Bad head inflection: {text}'
            continue
        left, head = GOOD[text]
        if not any(component(r, 'ARG1', head) and component(r, 'ARG2', left)
                   for r in readings):
            yield f'Missing interpretation: {text}'
        if any(' generic_name ' in r or r.count('compound_rel') > 1 for r in readings):
            yield f'Name fallback or oversegmentation: {text}'
