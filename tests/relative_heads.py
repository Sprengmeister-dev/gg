"""Demonstratives, d-relative projections and overt recipients."""
from coord_root import SENTENCE_ROOTS
from questions import linked

REL = ['Der, der lacht, gewinnt.', 'Die, die das Kind sieht, kommt.',
       'Der, den ich liebe, kommt.', 'Ich helfe dem, der das Buch liest.',
       'Ich sehe den, der das Buch liest.', 'Ich sehe den, dem du hilfst.',
       'Er kennt die, die hier wohnen.', 'Peter und der, der zuerst kommt, gewinnen.']
RECIPIENTS = ['Das bringt dem Kind einen Preis ein.', 'Das bringt den Kindern einen Preis ein.',
              'Das hat dem Kind einen Preis eingebracht.', 'Das brachte ihm einen Preis ein.',
              'Die Arbeit brachte der Frau einen Preis ein.']
OTHER = {
    'Er bringt den Vorschlag ein.': 'einbringen-i-v13',
    'Er hat den Vorschlag eingebracht.': 'einbringen-i-v13',
    'Er bringt den Koffer rein.': 'reinbringen-i-v13',
    'Er hat das Kind reingebracht.': 'reinbringen-i-v13',
}
BAD = ['Der, die zuerst kommt, gewinnt.', 'Die, der zuerst kommt, gewinnt.',
       'Der der lacht, gewinnt.', 'Der, der lacht gewinnt.',
       'Den, der zuerst kommt, gewinnt.', 'Ich helfe den, der das Buch liest.',
       'Das hat ihn einen Preis eingebracht.', 'Das bringen ihm Geld ein.']

# The case of the gap is determined inside the relative clause.
GROUPS = ['Der Mann und sein Sohn, die schlafen, lachen.',
          'Die Frau und der Mann, die gestern angekommen sind, lesen.',
          'Der Mann und die Frau, die ich sehe, schlafen.',
          'Er sieht den Mann und die Frau, die im Garten sind.',
          'Er hilft dem Mann und der Frau, die im Garten sind.',
          'Er kennt den Mann und die Frau, denen er hilft.',
          'Der Mann und die Frau, denen ich helfe, schlafen.',
          'Der Mann und die Frau, die uns helfen, schlafen.',
          'Die Frau und der Mann, die dort schlafen, lachen.',
          'Peter und Maria, die kommen, lachen.',
          'Der Mann und sein Sohn, die im Garten sind, lesen ein Buch.',
          'Der Mann und sein Sohn, die sich im Fahrzeug befanden, konnten den Wagen verlassen.']
LOCAL = ['Der Mann und die Frau, die uns hilft, schlafen.',
         'Der Mann und die Frau, der ich helfe, schlafen.',
         'Der Mann und sein Sohn, den ich sehe, schlafen.',
         'Der Mann und die Frau, die dort schläft, lachen.']
BAD.extend(['Der Mann und die Frau, die uns helfen, schläft.',
            'Der Mann und sein Sohn, die schläft, lachen.',
            'Der Mann und sein Sohn, die im Haus sind lachen.',
            'Der Mann und sein Sohn die im Haus sind, lachen.',
            'Er sieht dem Mann und der Frau, die lachen.',
            'Er sieht den Mann und die Frau, die ich helfen.'])
SENTENCES = [*REL, *RECIPIENTS, *OTHER, *GROUPS, *LOCAL, *BAD]


def run(parse, ace, image):
    rows = parse(ace, image, SENTENCES, roots=SENTENCE_ROOTS, trees=True)
    for text, readings in zip(SENTENCES, rows):
        if text in BAD:
            if readings:
                yield f'Unexpected case, agreement or punctuation: {text}'
        elif text in GROUPS:
            group = [r for r in readings if ' coordinated-antecedent-relative ' in r]
            if not group:
                yield f'Missing group antecedent: {text}'
            if text in GROUPS[6:8]:
                role = 'ARG2' if 'denen' in text else 'ARG1'
                if not all(linked(r, '_helfen_v_n-d-haben_rel', role, '_und_coord_rel')
                           and linked(r, '_schlafen_v_n-haben_rel', 'ARG1', '_und_coord_rel')
                           for r in group):
                    yield f'Group index not shared: {text}'
        elif text in LOCAL:
            if not readings or any(' coordinated-antecedent-relative ' in r for r in readings):
                yield f'Lost single antecedent: {text}'
        elif text in REL:
            if not any(' demonstrative-relative ' in r and ' recursive-nom-coord ' not in r
                       for r in readings):
                yield f'Missing demonstrative head: {text}'
        elif text in RECIPIENTS:
            pred = '_ein+bringen_v_n-a-d-haben_rel'
            if not any(' einbringen-return-ditr ' in r and linked(r, pred, 'ARG2', '_preis_n_rel')
                       and ('Kind' not in text or linked(r, pred, 'ARG3', '_kind_n_rel'))
                       for r in readings):
                yield f'Missing recipient or result: {text}'
            if text == RECIPIENTS[0] and len(readings) != 1:
                yield f'Duplicate particle verb: {text}'
        elif not any(f' {OTHER[text]} ' in r for r in readings):
            yield f'Lost particle verb: {text}'
