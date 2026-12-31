"""Licensing bare objects requires both the verb and the matching noun."""
from coord_root import SENTENCE_ROOTS
from questions import linked

# Surface forms are kept separate from predicate names, particularly
# for strong verbs and separated particles.
FRAMES = [
    ('Bericht', 'erstatten', 'erstattet', 'erstattet'),
    ('Anzeige', 'erstatten', 'erstattet', 'erstattet'),
    ('Stellung', 'nehmen', 'nimmt', 'genommen'),
    ('Anklage', 'erheben', 'erhebt', 'erhoben'),
    ('Klage', 'erheben', 'erhebt', 'erhoben'),
    ('Bilanz', 'ziehen', 'zieht', 'gezogen'),
    ('Einspruch', 'ein+legen', 'legt', 'eingelegt'),
    ('Widerspruch', 'ein+legen', 'legt', 'eingelegt'),
    ('Auskunft', 'erteilen', 'erteilt', 'erteilt'),
    ('Auskunft', 'geben', 'gibt', 'gegeben'),
    ('Antwort', 'geben', 'gibt', 'gegeben'),
    ('Bescheid', 'geben', 'gibt', 'gegeben'),
    ('Abstand', 'halten', 'hält', 'gehalten'),
    ('Wort', 'halten', 'hält', 'gehalten'),
    ('Schritt', 'halten', 'hält', 'gehalten'),
    ('Rücksprache', 'halten', 'hält', 'gehalten'),
    ('Vorsorge', 'treffen', 'trifft', 'getroffen'),
    ('Partei', 'ergreifen', 'ergreift', 'ergriffen'),
]
EXPECTED = {}
for noun, lemma, finite, participle in FRAMES:
    particle = lemma.rpartition('+')[0]
    for text in [' '.join(filter(bool, ['Sie', finite, noun, particle])) + '.',
                 f'Sie hat {noun} {participle}.',
                 f'Ich weiß, dass sie {noun} {particle}{finite}.']:
        EXPECTED[text] = (f'_{lemma}_v_{noun.lower()}_rel', f'_{noun.lower()}_n_rel')
REPORTS = [
    'Peter erstattet ihr Bericht.', 'Peter hat ihr Bericht erstattet.',
    'Ich weiß, dass Peter ihr Bericht erstattet.', 'Bericht erstattet Peter ihr.',
]
GOOD = ['Sie erstattet eine Anzeige.', 'Sie erstattet einen Bericht.',
        'Sie erstattet ihm die Kosten.', 'Sie hat ihm den Betrag erstattet.',
        'Er hat ihn erstattet.', 'Sie erstattet den Schaden.',
        'Sie hat das Geld erstattet.', 'Sie hat die Gebühren erstattet.',
        'Er erstattet die Kosten und die Gebühren.', 'Sie zieht eine Bilanz.', 'Sie gibt eine Auskunft.',
        'Sie erhebt eine Klage.', 'Sie hält ein Wort.', 'Sie legt einen Einspruch ein.',
        'Sie nimmt Abstand von dem Plan.', 'Sie hat die Anzeige gesehen.']
BAD = [
    'Sie sieht Bericht.', 'Sie hält Bericht.', 'Sie erstattet ihn Bericht.',
    'Die Frau hat den Mann erstattet.', 'Die Frau hat das Kind erstattet.',
    'Die Frau hat den Plan erstattet.', 'Die Frau hat die Aufgabe erstattet.',
    'Sie erstattet ihm den Mann.', 'Der Mann wird erstattet.',
    'Er erstattet die Kosten und den Mann.',
    'Sie sieht Anzeige.', 'Sie sieht Bilanz.', 'Sie liest Antwort.', 'Sie findet Wort.',
    'Sie erstattet Wort.', 'Sie hält Anzeige.', 'Sie zieht Antwort.', 'Sie nimmt Bilanz.',
    'Sie legt Klage ein.', 'Sie legt Anzeige ein.', 'Sie legt Einspruch.',
    'Sie hat Widerspruch geinlegt.', 'Sie hat Widerspruch ein gelegt.',
    'Sie ist Anzeige erstattet.', 'Sie haben Anzeige erstattet hat.',
    'Bilanz kommt.', 'Er sieht die Anzeige und Wort.', 'Sie hält Tisch.',
]
# Neither attributive nor secondary predication may discharge the
# nominal restriction on behalf of a different noun.
ORDINARY = [
    'Der getroffene Mann schläft.', 'Er wurde getroffen.', 'Sie hat ihn gehalten.',
    'Der erteilte Auftrag ist wichtig.', 'Die Frau hat das Kind genommen.',
    'Die gezogene Zahl ist klein.', 'Der gehaltene Vortrag ist gut.',
    'Die Entscheidung wurde getroffen.', 'Peter hat ihn getroffen.',
]
SENTENCES = [*EXPECTED, *REPORTS, *GOOD, *ORDINARY, *BAD]


def run(parse, ace, image):
    rows = parse(ace, image, SENTENCES, roots=SENTENCE_ROOTS, trees=True)
    for text, readings in zip(SENTENCES, rows):
        if bool(readings) != (text not in BAD):
            yield f'Unexpected acceptability in {text}'
        elif text in REPORTS:
            if not any(linked(r, '_erstatten_v_bericht_rel', 'ARG2', '_bericht_n_rel')
                       and linked(r, '_erstatten_v_bericht_rel', 'ARG3', '_pron_n_ppro_rel')
                       for r in readings):
                yield f'Missing report or recipient in {text}'
        elif text in ORDINARY and any('-support ' in r for r in readings):
            yield f'Escaped support predicate in {text}'
        elif text in EXPECTED:
            pred, noun = EXPECTED[text]
            if not any(linked(r, pred, 'ARG2', noun)
                       and linked(r, 'udef_q_rel', 'ARG0', noun) for r in readings):
                yield f'Lost nominal predicate or quantifier in {text}'
