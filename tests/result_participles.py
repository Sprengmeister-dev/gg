"""Result participles, subject binding and independence from passive voice."""
from coord_root import SENTENCE_ROOTS
from questions import linked

RESULTS = {
    'Der geflüchtete Mann schläft.': ('flüchten', 'mann'),
    'Der geflohene Mann schläft.': ('fliehen', 'mann'),
    'Der aus der Stadt geflüchtete Mann schläft.': ('flüchten', 'mann'),
    'Der gestern geflohene Mann ist müde.': ('fliehen', 'mann'),
    'Dem geflüchteten Mann hilft er.': ('flüchten', 'mann'),
    'Er sieht den geflüchteten Mann.': ('flüchten', 'mann'),
    'Die geflüchtete Frau sieht den Mann.': ('flüchten', 'frau'),
    'Das geflüchtete Kind schläft.': ('flüchten', 'kind'),
    'Die geflohenen Kinder schlafen.': ('fliehen', 'kind'),
    'Der gestürzte Mann schläft.': ('stürzen', 'mann'),
    'Das verwaiste Kind schläft.': ('verwaisen', 'kind'),
    'Die verwaisten Kinder schlafen.': ('verwaisen', 'kind'),
    'Der umgestürzte Baum liegt im Garten.': ('um+stürzen', 'baum'),
    'Das ausgebrannte Auto ist rot.': ('aus+brennen', 'auto'),
    'Das abgebrannte Haus ist rot.': ('ab+brennen', 'haus'),
    'Die gestiegenen Preise sind hoch.': ('steigen', 'preis'),
}
KEEP = [
    'Er flieht vor dem Mann.', 'Er flüchtet aus der Stadt.', 'Er ist geflohen.',
    'Er ist geflüchtet.', 'Er hat sich in den Garten geflüchtet.',
    'Der Geflüchtete schläft.', 'Die Geflüchteten schlafen.', 'Geflüchtete schlafen.',
    'Der Flüchtende schläft.', 'Es wird geflüchtet.', 'Es wurde geflüchtet.',
    'Es wird geflohen.', 'Es wurde nach Berlin geflüchtet.',
    'Der vor dem Mann geflüchtete Junge schläft.', 'Der nach Berlin geflüchtete Junge schläft.',
    'Der vom Pferd gestürzte Mann steht auf.', 'Der eingeschlafene Mann schläft.',
    'Er hat den Mann gestürzt.', 'Das Kind verwaist.', 'Das Kind verwaiste.',
    'Das Kind ist verwaist.', 'Der Baum stürzt um.', 'Der Baum stürzte um.',
    'Er weiß, dass der Baum umstürzt.', 'Er weiß, dass das Auto ausbrennt.',
    'Der Baum ist umgestürzt.', 'Das Auto brennt aus.', 'Das Haus brennt ab.',
    'Das Auto ist ausgebrannt.', 'Das Haus ist abgebrannt.', 'Er hat das Haus abgebrannt.',
    'Er hat den Baum umgestürzt.', 'Er stürzt den Baum um.', 'Er hat die Wunde ausgebrannt.',
]
BAD = [
    'Der gerannte Mann schläft.', 'Der geschlafene Mann ist müde.',
    'Der gearbeitete Mann schläft.', 'Der gelachte Mann schläft.',
    'Der geflüchteten Mann schläft.', 'Der gefliehene Mann schläft.',
    'Er hat geflohen.', 'Er hat geflüchtet.', 'Das Kind hat verwaist.',
    'Das Auto hat ausgebrannt.', 'Der Baum hat umgestürzt.',
    'Er wurde geflohen.', 'Er wird geflüchtet.', 'Er hat den Mann geflohen.',
    'Er hat den Mann geflüchtet.', 'Er hat das Kind verwaist.',
]
SENTENCES = [*RESULTS, *KEEP, *BAD]


def run(parse, ace, image):
    rows = parse(ace, image, SENTENCES, roots=SENTENCE_ROOTS, trees=True)
    for text, items in zip(SENTENCES, rows):
        if bool(items) != (text not in BAD):
            yield f'{text} Unexpected acceptability.'
        if text in RESULTS:
            verb, noun = RESULTS[text]
            subjects = [r for r in items if linked(r, f'_{verb}_v_n-sein_rel', 'ARG1', f'_{noun}_n_rel')]
            if not subjects or any('parg_d_rel' in r for r in subjects):
                yield f'{text} Missing active subject or received a passive argument.'
            if verb == 'steigen' and any(' participle-result-path-rule ' in r for r in items):
                yield f'{text} Duplicated the existing ergative participle.'
        if text == 'Der gestürzte Mann schläft.' and not any(
                linked(r, '_stürzen_v_n-a-haben_rel', 'ARG2', '_mann_n_rel') for r in items):
            yield f'{text} Lost the transitive reading.'
        if text == 'Er hat den Baum umgestürzt.' and not any(
                linked(r, '_um+stürzen_v_n-a-haben_rel', 'ARG2', '_baum_n_rel') for r in items):
            yield f'{text} Missing direct object.'
