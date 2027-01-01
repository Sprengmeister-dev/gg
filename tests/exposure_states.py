"""State readings of unter, retaining a dative nominal restriction."""
from coord_root import SENTENCE_ROOTS
from pnc import quantified
from questions import linked

NOUNS = {'Beschuss': 'starkem', 'Bewachung': 'strenger',
         'Schock': 'schwerem', 'Therapie': 'intensiver'}
GOOD = {frame.format(np): '_' + noun.lower() + '_n_rel'
        for noun, adjective in NOUNS.items()
        for np in (noun, adjective + ' ' + noun)
        for frame in ('Er steht unter {}.', 'Unter {} steht er.',
                      'Er ist unter {}.', 'Er arbeitet unter {}.',
                      'Sie sagt, dass er unter {} steht.')}
GOOD['Er steht unter Beobachtung.'] = '_beobachtung_n_rel'
GOOD['HIV ist unter Therapie nicht übertragbar.'] = '_therapie_n_rel'
BAD = [f'Er steht unter {np}.' for np in (
    'strenge Bewachung', 'intensive Therapie', 'starken Beschuss',
    'schweren Schock', 'starker Beschuss', 'schwerer Schock', 'strenger Therapieen',
    'strengem Bewachung', 'intensiver therapie', 'schock', 'Tisch', 'Helm')]
BAD.extend(['Er kauft Therapie.', 'Er sieht Bewachung.', 'Er sieht Schock.',
            'Er steht unter dem Therapie.', 'Er arbeitet unter Therapie'])
SENTENCES = [*GOOD, *BAD]


def run(parse, ace, image):
    rows = parse(ace, image, SENTENCES, roots=SENTENCE_ROOTS, trees=True)
    for text, readings in zip(SENTENCES, rows):
        if text in BAD:
            if readings:
                yield f'Unexpected noun, case or spelling in {text}'
        elif not any(quantified(r, GOOD[text]) and
                     linked(r, '_unter_p_state_rel', 'ARG2', GOOD[text]) for r in readings):
            yield f'Missing nominal restriction in {text}'
