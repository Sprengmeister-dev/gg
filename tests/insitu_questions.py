"""Question scope must survive V2 when the prefield lacks a question phrase."""
from coord_root import SENTENCE_ROOTS

ECHO = ['Er schläft wann?', 'Er geht wo?', 'Sie kommt weshalb?', 'Er ist warum müde?',
        'Er hat wen gesehen?', 'Er hat was gesehen?', 'Er ist wo gewesen?',
        'Er will warum gehen?', 'Er hat sich wann gemeldet?', 'Er wird wann kommen?',
        'Er ist wo?', 'Er wird wo sein?', 'Er hat wo geschlafen?', 'Er steht wann auf?']
POLAR = ['Er schläft?', 'Er geht heute?', 'Er hat geschlafen?', 'Er ist müde?',
         'Er ist müde gewesen?', 'Er ist zu Hause gewesen?']
INDEFINITE = ['Er hat wen gesehen.', 'Er hat was gesehen.']
AMBIGUOUS = ['Er ist wo.', 'Er ist wo gewesen.', 'Er wird wo sein.', 'Er hat wo geschlafen.']
BAD = ['Er schläft wann.', 'Er schläft, wann.', 'Er schläft, weshalb.', 'Er geht wo.',
       'Sie kommt weshalb.', 'Er ist warum müde.', 'Er steht wann auf.', 'Er wird wann kommen.',
       'Er will warum gehen.', 'Er hat sich wann gemeldet.']
MULTIPLE = ['Wer macht was?', 'Wer hat wen gesehen?', 'Wem hat er was gegeben?', 'Wo schläft er wann?']
EMBEDDED = ['Er fragt, wann er schläft.', 'Er weiß nicht, wer wann kommt.',
            'Er weiß, warum er schläft.', 'Er fragt, ob sie kommt.', 'Er weiß, wer wo ist.',
            'Er weiß, wer wo gewesen ist.']
OVERT = ['Er weiß es, was mich freut.', 'Er weiß es schon, was mich überrascht.',
         'Er hat es gesagt, was mich überrascht.', 'Er freut sich, was mich überrascht.']
SENTENCES = ECHO + BAD + POLAR + INDEFINITE + AMBIGUOUS + MULTIPLE + EMBEDDED + OVERT


def run(parse, ace, image):
    for text, rows in zip(SENTENCES, parse(ace, image, SENTENCES, roots=SENTENCE_ROOTS, trees=True)):
        if text in AMBIGUOUS or text in INDEFINITE:
            # Colloquial indefinites can survive, an interrogative must not.
            if any('wh_q_rel' in r for r in rows) or (text in INDEFINITE and not rows):
                yield f'{text} Check indefinite reading.'
        elif bool(rows) != (text not in BAD):
            yield f'{text} Unexpected acceptability.'
        elif text in ECHO and not any(' echo-wh-filler ' in r and 'wh_q_rel' in r
                                      and 'ques' in r.partition('RELS:')[0] for r in rows):
            yield f'{text} In-situ force missing.'
        elif text in ECHO and any((' echo-wh-filler ' in r) != ('wh_q_rel' in r) for r in rows):
            yield f'{text} Unlicensed alternative derivation.'
        elif text in POLAR and (len(rows) != 1 or ' echo-wh-filler ' in rows[0]):
            yield f'{text} Spurious question ambiguity.'
        elif text in MULTIPLE and not any(r.partition(' ; ')[0].count('wh_q_rel') >= 2 for r in rows):
            yield f'{text} Multiple wh lost.'
        elif text in EMBEDDED and not any('SF: prop' in r.partition('RELS:')[0]
                 and 'SF: ques' in r.partition(' ; ')[0] and (' int-clause ' in r or ' ob-comp ' in r) for r in rows):
            yield f'{text} Embedded question lost.'
        elif text in OVERT and not any(' continuation-was ' in r for r in rows):
            yield f'{text} Expected a continuative relative.'
