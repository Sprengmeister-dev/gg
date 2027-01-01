"""Check the participle, its patient and the scope of a bare PP."""
from coord_root import SENTENCE_ROOTS
from questions import linked

# In every test, the nominal argument is singular and the PP is dative.
FRAMES = [
    ('hinter vorgehaltener Hand', 'hinter_p_confidential', 'vor+halten', 'hand'),
    ('mit gezogener Waffe', 'mit_p', 'ziehen', 'waffe'),
    ('mit gesenktem Kopf', 'mit_p', 'senken', 'kopf'),
    ('mit ausgestrecktem Arm', 'mit_p', 'aus+strecken-waecd1ca806', 'arm-n'),
    ('mit erhobenem Haupt', 'mit_p', 'erheben', 'haupt'),
    ('mit erhobener Stimme', 'mit_p', 'erheben', 'stimme'),
    ('bei geöffnetem Fenster', 'bei_p_circumstance', 'öffnen', 'fenster'),
    ('bei geschlossener Tür', 'bei_p_circumstance', 'schließen-close', 'tür'),
    ('bei geschlossenem Fenster', 'bei_p_circumstance', 'schließen-close', 'fenster'),
    ('bei geöffneter Tür', 'bei_p_circumstance', 'öffnen', 'tür'),
    ('vor versammelter Mannschaft', 'vor_p_audience', 'versammeln', 'mannschaft'),
    ('auf verlorenem Posten', 'auf_p_position', 'verlieren', 'posten'),
]
GOOD = {text: (f'_{p}_rel', f'_{v}_v_n-a-haben_rel', f'_{n}_n_rel')
        for phrase, p, v, n in FRAMES
        for text in (f'Er spricht {phrase}.', f'{phrase[0].upper()}{phrase[1:]} spricht er.')}
BAD = [
    'Er spricht hinter Hand.', 'Er spricht hinter vorgehaltene Hand.',
    'Er spricht hinter vorgehaltenem Hand.', 'Er spricht hinter alter Hand.',
    'Er spricht hinter gehobener Hand.', 'Er spricht hinter gesenktem Kopf.',
    'Er spricht bei gezogener Waffe.', 'Er spricht bei geöffnetem Kopf.',
    'Er spricht vor versammeltem Mann.', 'Er spricht bei geschlossene Tür.',
    'Er spricht mit gesenktem Kopf', 'Er spricht mit gesenkten Kopf.',
]
CONTROL = [
    # Free mit plus an attendant circumstance is already independently
    # available. Semantic oddity does not preclude this construction.
    'Er spricht mit gezogener Tür.',
    'Er spricht hinter der vorgehaltenen Hand.', 'Er spricht hinter der Tür.',
    'Er spricht mit einer Frau.', 'Er spricht vor der Mannschaft.',
    'Er spricht bei dem geöffneten Fenster.', 'Er spricht vor vielen Leuten.',
]
SENTENCES = [*GOOD, *BAD, *CONTROL]


def run(parse, ace, image):
    rows = parse(ace, image, SENTENCES, roots=SENTENCE_ROOTS, trees=True)
    for text, readings in zip(SENTENCES, rows):
        if text in GOOD:
            prep, verb, noun = GOOD[text]
            if not any(linked(row, prep, 'ARG2', noun) and linked(row, verb, 'ARG2', noun)
                       and linked(row, 'parg_d_rel', 'ARG2', noun) for row in readings):
                yield f'{text} Missing participial PP.'
            if prep == '_mit_p_rel' and any('mit-contr-mod ' not in row for row in readings
                                             if linked(row, prep, 'ARG2', noun)):
                yield f'{text} Duplicated the general construction.'
            if any(' digit-one-sg ' in row for row in readings):
                yield f'{text} Silent numeral.'
        elif text in BAD:
            if readings:
                yield f'{text} Unexpected reading.'
        elif not readings or any('-pnc ' in row for row in readings):
            yield f'{text} Lost ordinary complement or introduced a bare PP.'
