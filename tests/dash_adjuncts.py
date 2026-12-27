"""Dash junctures, overt coordinators, and supplementary adjuncts."""
from questions import linked

COORD = {f'Peter schläft {dash} und Maria liest.': 'und' for dash in ('–', '-', '—')}
COORD.update({
    'Peter schläft – oder Maria liest.': 'oder',
    'Peter schläft – aber Maria liest.': 'aber',
    'Peter schläft – doch Maria liest.': 'doch',
    'Peter schläft – und schnarcht.': 'und',
    'Peter singt – und tanzt.': 'und',
    'Peter ist müde – aber glücklich.': 'aber',
    'Er liest ein Buch – und eine Zeitung.': 'und',
    'Er sieht Peter – und Maria.': 'und',
})
LOCATIVE = {
    'Peter schläft – im Garten.': 'dash-afterthought',
    'Er hat geschlafen – im Garten.': 'dash-afterthought',
    'Peter schläft – nur im Garten.': 'dash-afterthought',
    'Peter hat – im Garten – geschlafen.': 'dash-interposed-adjunct',
    'Peter schläft – im Garten – sehr gut.': 'dash-interposed-adjunct',
}
OTHER = {
    'Er hat – weil er müde war – geschlafen.': 'dash-interposed-clause',
    'Er hat – obwohl er müde ist – gearbeitet.': 'dash-interposed-clause',
    'Er schläft – weil er arbeitet.': 'dash-clause-afterthought',
    'Er schläft – wenn es regnet.': 'dash-clause-afterthought',
    'Er kommt – morgen.': 'dash-adverb-afterthought',
    'Er kommt – überraschend.': 'dash-adverb-afterthought',
    'Er schläft – heute – gut.': 'dash-interposed-adverb',
    'Er ist müde – obwohl er schläft.': 'dash-clause-afterthought',
    'Er ist müde – weil er nicht schläft.': 'dash-clause-afterthought',
    'Er sagt, dass Peter heute schläft – und dass Maria morgen kommt.': 'dash-before-coordinator',
    'Peter sieht Männer, Frauen – und Kinder.': 'dash-before-coordinator',
    'Peter schläft – trotz des Lärms.': 'dash-afterthought',
    'Er hat – mit seiner Frau – geschlafen.': 'dash-interposed-adjunct',
    'Er ist in die Stadt gefahren – mit seiner Frau.': 'dash-afterthought',
    'Peter schläft – er ist müde.': '_endash_coord_rel',
    'Peter und Maria schlafen.': '_und_coord_rel',
}
NEGATIVE = [
    'Er hat – weil er müde war geschlafen.', 'Er hat – weil er war müde – geschlafen.',
    'Er hat – dass er müde war – geschlafen.', 'Er schläft – weil er müde ist –.',
    'Er schläft – dass es regnet.', 'Er kommt – weil er hat Zeit.',
    'Er kommt – weil.', 'Er kommt – in.', 'Er kommt – sehr.', 'Er kommt – sogar.',
    'Er schläft – denn sie ein Buch liest.', 'Er kommt – nicht.',
    'Peter schläft – und.', 'Peter schläft – – Maria liest.',
    'Peter schläft – und und Maria liest.', 'Peter schläft – und Maria lesen.',
    'Peter schläft – und Maria ein Buch liest.', 'Peter schläft – und dass Maria liest.',
    'Peter schläft – und Maria liest', 'Peter schläft -.', 'Peter – – schläft.',
    'Er schläft – im.', 'Er schläft – im Garten –.', 'Er schläft – – im Garten.',
    'Er schläft – im Garten – – sehr gut.', 'Er schläft im – Garten.',
    'Er schläft – im Garten', 'Peter und – Maria singen.',
    'Er hat – im Garten geschlafen.', 'Er hat im Garten – geschlafen.',
]
SENTENCES = [*COORD, *LOCATIVE, *OTHER, *NEGATIVE]


def check(rows):
    for text, readings in zip(SENTENCES, rows):
        if text in NEGATIVE:
            if readings:
                yield f'{text} Unexpected dash analysis.'
        elif text in COORD:
            pred = f'_{COORD[text]}_coord_rel'
            if (len(readings) != 1 or readings[0].count(pred) != 1
                    or 'dash-before-coordinator' not in readings[0]
                    or 'dash_coord_rel' in readings[0]):
                yield f'{text} Expected one overt relation {pred}.'
        elif text in LOCATIVE:
            if not any(LOCATIVE[text] in r
                       and linked(r, '_in_p_loc_rel', 'ARG1', '_schlafen_v_n-haben_rel')
                       and linked(r, '_in_p_loc_rel', 'ARG2', '_garten_n_rel')
                       for r in readings):
                yield f'{text} Location lost its host or object.'
        elif not any(OTHER[text] in r for r in readings):
            yield f'{text} Missing {OTHER[text]}.'
