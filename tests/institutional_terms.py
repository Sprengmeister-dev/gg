"""Case, spelling and the object of a parliamentary term."""
from coord_root import SENTENCE_ROOTS
from questions import linked
from coord_series import predicates

GOOD, BAD = {}, []
for stem, kind in [('Einfach', 'simple'), ('Klein', 'minor'), ('Groß', 'major'), ('Gross', 'major')]:
    pred = f'_{kind}_a_parliamentary_rel'
    for frame in ['Die {}e Anfrage fehlt.', 'Er beantwortet eine {}e Anfrage.',
                  'Sie spricht von der {}en Anfrage.', 'Sie liest die {}en Anfragen.',
                  'Die Zahl der {}en Anfragen steigt.', 'Sie stellt {}e Anfragen.',
                  'Die Zahl {}er Anfragen steigt.']:
        GOOD[frame.format(stem)] = pred
    BAD.extend([f'Die {stem}en Anfrage fehlt.', f'Sie liest die {stem}en Anfrage.',
                f'Er spricht von der {stem}e Anfrage.', f'Die {stem}e Anfrage fehlen.',
                f'Die {stem}e Frage fehlt.', f'Er beantwortet eine {stem}e Frage.'])
CONTROLS = ['Die kleine Frage fehlt.', 'Die große Anfrage fehlt.',
            'Sie beantwortet eine einfache Anfrage.', 'Die Frage ist einfach.']
REQUEST = ['Er antwortet auf Anfrage.', 'Er antwortet auf schriftliche Anfrage.']
SENTENCES = [*GOOD, *BAD, *CONTROLS, *REQUEST]


def classified(row, pred):
    eps = {ep['name']: ep for ep in predicates(row)}
    head = eps.get('nominalization_rel')
    return (head and pred in eps and '_anfrage_n_rel' in eps
            and head['ARG1'] == eps['_anfrage_n_rel']['LBL']
            and head['LBL'] == eps[pred]['LBL'] and head['ARG0'] == eps[pred]['ARG1'])


def run(parse, ace, image):
    for text, rows in zip(SENTENCES, parse(ace, image, SENTENCES, roots=SENTENCE_ROOTS)):
        if text in BAD:
            if rows:
                yield f'{text} Unlicensed capital or agreement.'
        elif not rows:
            yield f'{text} Missing reading.'
        elif text in GOOD:
            if not any(classified(row, GOOD[text]) for row in rows):
                yield f'{text} Missing specialized classifier.'
        elif text in REQUEST:
            if not any(linked(row, '_auf_p_request_rel', 'ARG2', 'nominalization_rel')
                       and '_anfrage_n_rel' in row for row in rows):
                yield f'{text} Missing preposition-noun construction.'
        elif any('_a_parliamentary_rel' in row for row in rows):
            yield f'{text} Descriptive adjective promoted to a term.'
