"""Distinguish the judge of a threshold from the subject and lexical datives."""
from questions import linked

POSITIVE = {
    'Dem Ingenieur ist nichts zu schwer.': ('zu','schwer','ingenieur','thing'),
    'Nichts ist dem Ingenieur zu schwer.': ('zu','schwer','ingenieur','thing'),
    'Das ist mir allzu teuer.': ('allzu','teuer','pron','pron_n_deictic'),
    'Der Kaffee ist mir zu heiß.': ('zu','heiß','pron','kaffee'),
    'Das ist mir gut genug.': ('genug','gut','pron','pron_n_deictic'),
    'Ich glaube, dass dem Ingenieur nichts zu schwer ist.': ('zu','schwer','ingenieur','thing'),
}
CONTROL = ['Nichts ist zu schwer.', 'Er ist alt genug.', 'Das ist mir bekannt.',
           'Dem Ingenieur ist kalt.', 'Das ist für mich zu schwer.']
NEGATIVE = ['Das ist mich zu schwer.', 'Den Ingenieur ist nichts zu schwer.',
            'Das ist mir sehr schwer.', 'Das ist mir schwer.', 'Das ist mir dir zu schwer.']
SENTENCES = [*POSITIVE, *CONTROL, *NEGATIVE]


def check(rows):
    for text, readings in zip(SENTENCES, rows):
        if text in NEGATIVE:
            if readings:
                yield f'{text} Unexpected dative or case.'
        elif text in CONTROL:
            if not readings or any(' judge-' in r for r in readings):
                yield f'{text} Lost ordinary analysis or introduced a judge.'
        else:
            degree, quality, judge, subject = POSITIVE[text]
            d, q = f'_{degree}_a_rel', f'_{quality}_a_rel'
            target = '_pron_n_deictic_rel' if subject=='pron_n_deictic' else f'_{subject}_n_rel'
            if not readings or (text == SENTENCES[0] and len(readings)!=1):
                yield f'{text} Expected a complete analysis, got {len(readings)}.'
            for row in readings:
                if not (linked(row,d,'ARG1',q) and linked(row,d,'ARG2',f'_{judge}_n_rel')
                        and linked(row,q,'ARG1',target)):
                    yield f'{text} Incorrect degree, judge or subject link.'
