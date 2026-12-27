"""A PP ground and a postnominal time are distinct attachment sites."""
from coord_root import SENTENCE_ROOTS
from questions import linked

PLACES = 'hier dort oben außen unten vorne hinten links rechts drinnen draußen'.split()
ORIGINS = {f'Er kommt von {place}.': ('von', place, 'place_rel') for place in PLACES}
ORIGINS.update({
    'Er schläft seit gestern.': ('seit', 'gestern', 'time_rel'),
    'Er arbeitet bis heute.': ('bis', 'heute', 'time_rel'),
    'Er bleibt bis morgen.': ('bis', 'morgen', 'time_rel'),
    'Der Weg nach oben ist lang.': ('nach', 'oben', 'place_rel'),
    'Der Weg nach links ist lang.': ('nach', 'links', 'place_rel'),
    'Der Weg von rechts ist lang.': ('von', 'rechts', 'place_rel'),
    'Das Spiel von gestern war gut.': ('von', 'gestern', 'time_rel'),
    'Die Leute von heute schlafen.': ('von', 'heute', 'time_rel'),
})
TIMES = {
    'Die Sitzung gestern war gut.': ('sitzung', 'gestern'),
    'Das Konzert gestern war schön.': ('konzert', 'gestern'),
    'Der Termin heute ist wichtig.': ('termin', 'heute'),
    'Das Spiel heute ist wichtig.': ('spiel', 'heute'),
    'Die Wahl morgen ist wichtig.': ('wahl', 'morgen'),
}
ACCEPT = [
    'Das Zeitfenster gestern war kurz.', 'Das Fenster hier ist offen.',
    'Seit gestern ist er krank.', 'Ab morgen arbeitet er.', 'Von dort kommt der Zug.',
    'Von außen sieht das Haus gut aus.', 'Er arbeitet von heute bis morgen.',
    'Der Termin für morgen steht fest.', 'Der Weg nach rechts und der Weg nach links sind lang.',
    'Er arbeitet seit gestern in der Stadt.', 'Seit Montag arbeitet er.',
    'Die Sitzung in Berlin gestern war lang.', 'Er wohnt seit drei Jahren hier.',
    'Das Spiel ist heute.', 'Heute ist das Spiel.', 'Er ist gestern gekommen.',
    'Er kauft die Zeitung von gestern.', 'Er kommt von dort oben.',
]
REJECT = [
    'Er kommt von sehr.', 'Er kommt von müde.', 'Von freundlich kommt der Mann.',
    'Er kommt von schnell.', 'Er kommt von gehend.', 'Er schläft seit oben.',
    'Er fährt bis rechts.', 'Der Weg nach gestern ist lang.', 'Der Weg nach dort ist lang.',
    'Der Weg von müde ist lang.', 'Der Weg von rechts sind lang.',
    'Die Kinder gestern schlafen.', 'Das Spiel gestern gestern war gut.',
    'Das Spiel von gestern waren gut.', 'Die Menschen hier dort schlafen.',
]
PAIRS = {'Vom Anfang an ist er müde.': 'an', 'Vom Bahnhof aus kommt er.': 'aus',
         'Von heute an schläft er.': 'an', 'Von morgen an wird sie arbeiten.': 'an',
         'Vom ersten Tag an spielt er gut.': 'an', 'Er fährt von Berlin aus.': 'aus',
         'Von hier aus sieht er den Berg.': 'aus', 'Von dort aus fährt er nach Berlin.': 'aus'}
REJECT.extend(['Er kommt vom Bahnhof im.', 'Er kommt mit dort aus.',
               'Er kommt vom müde aus.', 'Er fährt von den Bahnhof aus.'])
SENTENCES = [*PAIRS, *ORIGINS, *TIMES, *ACCEPT, *REJECT]


def run(parse, ace, image):
    for text, readings in zip(SENTENCES, parse(ace, image, SENTENCES, roots=SENTENCE_ROOTS, trees=True)):
        if bool(readings) != (text not in REJECT):
            yield f'{text} Unexpected acceptability.'
        if text in ORIGINS:
            prep, adv, ground = ORIGINS[text]
            relation = '_von_p_rel' if prep == 'von' else f'_{prep}_p_setting_rel'
            if not any(linked(r, relation, 'ARG2', ground)
                       and linked(r, f'_{adv}_a_rel', 'ARG1', ground) for r in readings):
                yield f'{text} Missing bound ground.'
        if text in PAIRS and not any(f' {PAIRS[text]}-pp-prep ' in r for r in readings):
            yield f'{text} Lost the circumposition.'
        if text in TIMES:
            noun, adv = TIMES[text]
            if not any(' n-setting ' in r and linked(
                    r, f'_{adv}_a_rel', 'ARG1', f'_{noun}_n_rel') for r in readings):
                yield f'{text} Wrong temporal host.'
