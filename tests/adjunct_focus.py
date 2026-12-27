"""Particle association applies to the whole adjunct, preserving its valence."""
from coord_root import SENTENCE_ROOTS
from coord_series import predicates

FOCUS = {
    'Peter hätte schon gestern kommen müssen.': ('schon', 'gestern_a'),
    'Noch gestern kam er.': ('noch', 'gestern_a'),
    'Schon heute kam er.': ('schon', 'heute_a'),
    'Schon jetzt schläft er.': ('schon', 'jetzt_a'),
    'Bereits heute schläft er.': ('bereits', 'heute_a'),
    'Vor allem hier schläft er.': ('vor+allem', 'hier_a'),
    'Gerade dort schläft er.': ('gerade', 'dort_a'),
    'Auch wenn er schläft, kommt sie.': ('auch', 'wenn_x'),
    'Selbst wenn sie schläft, kommt er.': ('selbst', 'wenn_x'),
    'Er kommt, auch wenn sie schläft.': ('auch', 'wenn_x'),
    'Auch wenn er das Buch liest, kommt sie.': ('auch', 'wenn_x'),
    'Nur wenn es regnet, kommt er.': ('nur', 'wenn_x'),
    'Nur weil er schläft, geht sie.': ('nur', 'weil_x'),
    'Allein weil er schläft, geht sie.': ('allein', 'weil_x'),
    'Sie geht, nur weil er schläft.': ('nur', 'weil_x'),
    'Gerade weil er krank ist, kommt sie.': ('gerade', 'weil_x'),
    'Vor allem weil es regnet, bleibt er hier.': ('vor+allem', 'weil_x'),
    'Bereits bevor er schlief, ging sie.': ('bereits', 'bevor_x'),
    'Erst als er schlief, ging sie.': ('erst', 'als-subord_x'),
    'Noch bevor er schlief, ging sie.': ('noch', 'bevor_x'),
    'Sie geht, noch bevor er schläft.': ('noch', 'bevor_x'),
}
CONTROLS = [
    'Sie kommt auch, wenn er schläft.', 'Er geht noch, bevor sie schläft.',
    'Wenn er schläft, kommt sie.', 'Sie kommt, wenn er schläft.',
    'Nicht einmal im Garten schläft er.', 'Noch am selben Tag kam er.',
    'Noch vor der Wahl kam er.', 'Nicht einmal die Kinder schlafen.',
    'Auch hier schläft er.', 'Und auch wenn es regnet, kommt er.',
]
BAD = [
    'Er kommt auch wenn er schläft.', 'Auch wenn er schläft kommt sie.',
    'Auch wenn er liest das Buch, kommt sie.', 'Auch wenn die Kinder schläft, kommt er.',
    'Auch wenn er schläft, sie kommt.', 'Auch auch wenn er schläft, kommt sie.',
    'Auch dass er schläft, kommt sie.', 'Nur weil er schläft, sie geht.',
    'Sie geht noch bevor er schläft.', 'Noch bevor er schläft geht sie.',
    'Schon schon gestern kam er.', 'Schon schon im Garten schläft er.',
    'Schon heute kamen er.', 'Schon heute er kam.', 'Er kommt, auch wenn.',
    'Sie geht, noch bevor.', 'Er kommt, auch, wenn er schläft.',
]
SENTENCES = [*FOCUS, *CONTROLS, *BAD]


def linked(row, particle, target):
    eps = {p['name']: p for p in predicates(row)}
    focus = eps.get(f'_{particle}_a_focus_rel', {})
    host = eps.get(f'_{target}_rel', {})
    return bool(host and focus.get('ARG1') == host['ARG0'] and focus['LBL'] == host['LBL']
                and (not target.endswith('_x') or ' focus-subordinate ' in row))


def run(parse, ace, image):
    rows = parse(ace, image, SENTENCES, roots=SENTENCE_ROOTS, trees=True)
    for text, readings in zip(SENTENCES, rows):
        if text in BAD:
            if readings:
                yield f'Unexpected focus combination in {text}'
        elif not readings:
            yield f'Missing analysis in {text}'
        elif text in FOCUS and not any(linked(r, *FOCUS[text]) for r in readings):
            yield f'Missing focus link in {text}'
