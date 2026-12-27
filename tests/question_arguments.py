"""Embedded questions have their own force and occupy selected argument slots."""
import re

ADJECTIVES = ('unklar klar fraglich offen egal bekannt wichtig gleichgültig ungewiss '
              'entscheidend strittig umstritten zweifelhaft absehbar unerheblich '
              'ungeklärt unbekannt unsicher').split()
CASES = {}
for adj in ADJECTIVES:
    for text in (f'Es ist {adj}, ob er schläft.', f'Ob er schläft, ist {adj}.'):
        CASES[text] = (f'_{adj}_a_rel', 'ARG1')
for form, adj in [('bleibt', 'offen'), ('scheint', 'fraglich'), ('erscheint', 'fraglich')]:
    for text in (f'Es {form} {adj}, ob er schläft.', f'Ob er schläft, {form} {adj}.'):
        CASES[text] = (f'_{adj}_a_rel', 'ARG1')
CASES['Ob er schläft, ist unklar geblieben.'] = ('_unklar_a_rel', 'ARG1')
for text in ['Die Frage, ob er schläft, ist offen.', 'Er stellt die Frage, ob er schläft.',
             'Er beantwortet die Frage, ob er schläft.']:
    CASES[text] = ('_frage_n_rel', 'ARG1')
for form, infinitive in [('prüft', 'prüfen'), ('überprüft', 'überprüfen'),
                         ('untersucht', 'untersuchen'), ('klärt', 'klären'),
                         ('testet', 'testen'), ('stellt fest', 'fest+stellen')]:
    CASES[f'Er {form}, ob sie schläft.'] = (f'_{infinitive}_v_n-h-haben_rel', 'ARG2')
INVALID = [
    'Er schläft, ob er kommt.', 'Es ist unklar ob er kommt.', 'Ob sie kommt ist unklar.',
    'Es ist unklar, ob kommt er.', 'Es ist unklar, ob er kommen.', 'Es ist unklar, ob.',
    'Es ist müde, ob sie kommt.', 'Es ist grün, ob sie kommt.', 'Es sind offen, ob sie kommt.',
    'Die Frau ist fraglich, ob sie kommt.', 'Der Mann ist unklar, ob sie kommt.',
    'Er bleibt unklar, ob er schläft.', 'Ob er schläft, bleiben unklar.',
    'Ob er schläft, bleibt müde.', 'Der Hund, ob er kommt, ist wichtig.',
    'Die Frage ob er kommt ist wichtig.', 'Die Frage, ob er kommt ist wichtig.',
    'Die Frage ob er kommt, ist wichtig.', 'Die Frage, ob er kommt, sind wichtig.',
    'Die Frage, ob kommt er, ist wichtig.', 'Er prüft, ob kommt sie.',
    'Er prüft ob sie kommt.', 'Er prüft den Mann, ob er kommt.',
]
CONTROLS = ['Er bleibt müde.', 'Er prüft das Auto.', 'Er überprüft den Wagen.',
            'Es ist klar, dass er kommt.', 'Er weiß, ob sie kommt.',
            'Er untersucht, wann sie schläft.', 'Er stellt fest, wann sie schläft.']
SENTENCES = [*CASES, *INVALID, *CONTROLS]


def linked(text, row):
    pred, role = CASES[text]
    body = re.search(r'"_schlafen_v_n-haben_rel"<[^>]+> LBL: (h\d+) [^>]*?SF: ques ', row)
    return body and re.search(fr'"{re.escape(pred)}"<[^>]+> LBL: h\d+ [^>]*?{role}: {body[1]} ', row)


def uncertainty(row):
    """The question can be the subject, or the content of a child's uncertainty."""
    mrs, _, tree = row.partition(' ; ')
    if ' es-expl ' in tree and linked('Es ist unsicher, ob er schläft.', mrs):
        return 'subject'
    holder = re.search(r'"_pron_n_ppro_rel"<0:2> LBL: h\d+ ARG0: (x\d+) ', mrs)
    question = re.search(r'"_schlafen_v_n-haben_rel"<[^>]+> LBL: (h\d+) [^>]*?SF: ques ', mrs)
    if (' es-nom-pis ' in tree and holder and question
            and re.search(fr'"_unsicher_a_rel"<[^>]+> LBL: h\d+ ARG1: {holder[1]} [^>]*?ARG2: {question[1]} ', mrs)):
        return 'content'


def check(rows):
    for text, readings in zip(SENTENCES, rows):
        if text in INVALID:
            if readings:
                yield f'{text} Unexpected embedded question.'
        elif not readings:
            yield f'{text} Missing analysis.'
        elif text == 'Es ist unsicher, ob er schläft.':
            # Expletive es has no experiencer. Anaphoric es can resume das Kind.
            if sorted(uncertainty(r) or 'invalid' for r in readings) != ['content', 'subject']:
                yield f'{text} Expected one question subject and one anaphoric holder.'
        elif text in CASES and not all(linked(text, row.split(' ; ')[0]) for row in readings):
            yield f'{text} Missing question handle or force.'
