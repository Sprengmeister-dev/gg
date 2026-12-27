"""Association with focus, sentence initial connectors and punctuation."""
from pathlib import Path
import re
from questions import linked

FORMS = re.findall(r'(?m)^focus-(np|pp)-[^ ]+ := .*\n \[ MORPH.LIST.FIRST.STEM < (.*?) >,',
                   (Path(__file__).resolve().parents[1]/'focus-particles.tdl').read_text())
FOCUS = {}
for category, entry in FORMS:
    particle = entry.replace('", "', ' ').strip('"')
    key = particle.replace(' ', '+')
    if category == 'pp':
        FOCUS[f'{particle.capitalize()} im Garten schläft er.'] = ('pp', f'_{key}_a_focus_rel')
    else:
        FOCUS[f'{particle.capitalize()} die Kinder schlafen.'] = ('np', f'_{key}_a_scop_rel')

CONNECTORS = [
    'Denn Peter schläft.', 'Denn er ist müde.', 'Denn er hat das gesagt.',
    'Denn die Unterstützung könnte bröckeln.', 'Denn sie ist in Berlin.',
]
CONTROLS = {
    'Wer schläft denn?': '_denn_a_rel',
    'Wer hat denn das gesagt?': '_denn_a_rel',
    'Peter schläft, denn er ist müde.': '_denn-subord_x_rel',
    'Er ist müde, denn Peter schläft.': '_denn-subord_x_rel',
    'Sie wird schlafen, denn sie ist müde.': '_denn-subord_x_rel',
    'Auch nur im Garten schläft er.': '_nur_a_focus_rel',
    'Auch auf ihn wartet sie.': '_warten_v_n-auf-haben_rel',
    'Auch an ihn denkt sie.': '_an_p_sel_rel',
    'Er schläft nur im Garten.': '_nur_a_rel',
    'Auch Peter schläft.': '_auch_a_scop_rel',
    'Er weiß, dass sogar Peter schläft.': '_sogar_a_scop_rel',
}
BAD = [
    'Auch auch im Garten schläft er.', 'Nur nur im Garten schläft er.',
    'Sogar schläft er.', 'Denn schläft Peter.', 'Denn, Peter schläft.',
    'Denn Peter heute schläft.', 'Denn er das gesagt hat.',
    'Peter schläft denn er ist müde.', 'Er ist müde denn Peter schläft.',
    'Sie wird schlafen denn sie ist müde.', 'Sie sieht ihn denn er schläft.',
    'Auch im den Garten schläft er.', 'Nur im Garten schlafen er.',
    'Sogar die Kinder schläft.', 'Auch im garten schläft er.',
]
SENTENCES = [*FOCUS, *CONNECTORS, *CONTROLS, *BAD]


def scoped(row, predicate):
    q = re.search(fr'"{re.escape(predicate)}"<[^>]*> LBL: h\d+ ARG1: (h\d+)', row)
    det = re.search(r'"_def_q_rel"<[^>]*> LBL: (h\d+)', row)
    return q and det and f'{q[1]} qeq {det[1]} ' in row


def check(rows):
    if not FORMS or len(FOCUS) != len(FORMS):
        yield 'Particle inventory empty or duplicate'
    for text, readings in zip(SENTENCES, rows):
        if text in BAD:
            if readings:
                yield f'{text} Unlicensed focus or juncture.'
        elif text in FOCUS:
            category, pred = FOCUS[text]
            if category == 'np':
                if not any(scoped(r, pred) for r in readings):
                    yield f'{text} Missing nominal restriction.'
            elif not any(linked(r, pred, 'ARG1', '_in_p_loc_rel')
                         and linked(r, '_in_p_loc_rel', 'ARG1', '_schlafen_v_n-haben_rel')
                         for r in readings):
                yield f'{text} Missing focus on the locative PP.'
        elif text in CONNECTORS:
            if not any('denn-initial' in r and '_denn_coord_rel' in r
                       and 'coord-comp-fin' in r and 'filler-h' in r for r in readings):
                yield f'{text} Missing discourse connector with V2.'
        elif not any(CONTROLS[text] in r for r in readings):
            yield f'{text} Missing {CONTROLS[text]}.'
        if text == 'Auch auf ihn wartet sie.' and not any(
                re.search(r'_auch_a_focus_rel"<[^>]*> LBL: (h\d+) ARG1: (x\d+) .*?'
                          r'_auf_p_sel_rel<[^>]*> LBL: \1 .*?ARG2: \2 .*?'
                          r'_warten_v_n-auf-haben_rel".*?ARG2: \2 ', r) for r in readings):
            yield f'{text} Focus lost the argument of the selected preposition.'
