"""Exercise the complete additional inventory in sentence contexts."""
from pathlib import Path
from coord_root import SENTENCE_ROOTS
from proper_names import named_arguments
from questions import linked

TABLE = Path(__file__).resolve().parents[1] / 'scripts/corroborated_names.tsv'
FORMS = {}
for line in TABLE.read_text(encoding='utf8').splitlines():
    name, kind = line.split('\t')
    if kind in {'place', 'short'}:
        FORMS[f'Er lebt in {name}.'] = (name, '_in_p_loc_rel', 'ARG2')
    else:
        FORMS[f'{name} schläft.'] = (name, '_schlafen_v_n-haben_rel', 'ARG1')

PAIRS = ['Max Verstappen', 'Max Eberl', 'Zubin Mehta', 'Sadio Mané', 'Ivona Dadic',
         'Vital Heynen', 'Franca Lehfeldt']
BAD = ['Er lebt in murnau.', 'Er lebt in dießen.', 'Murnau fehlen.',
       'Er kennt haseloff.', 'Haseloff schlafen.', 'Er lebt in scheeßel.', 'Er lebt in aadorf.', 'Er lebt in schmirn.',
       'Er kennt verstappen.', 'Er hat in Eberl geschlafen.', 'Eberl schlafen.',
       'Scheeßel fehlen.', 'Sadio Mané schlafen.', 'Max Eberl schlafen.',
       'Er kennt max Verstappen.', 'Er kennt Max verstappen.', 'Zubin Tisch schläft.']
CONTROL = {f'{n} schläft.': n.split() for n in PAIRS}
SENTENCES = [*FORMS, *CONTROL, *BAD]


def run(parse, ace, image):
    for start in range(0, len(SENTENCES), 150):
        batch = SENTENCES[start:start+150]
        rows = parse(ace, image, batch, roots=SENTENCE_ROOTS)
        if len(rows) != len(batch):
            raise ValueError('Incomplete proper name test')
        for text, readings in zip(batch, rows):
            if text in FORMS:
                name, pred, role = FORMS[text]
                hits = [r for r in readings if name in named_arguments(r)
                        and linked(r, pred, role, 'named_rel')]
                if len(hits) != 1:
                    yield f'{text} Expected one {role} name, found {len(hits)}.'
            elif text in CONTROL:
                if not any(all(n in named_arguments(r) for n in CONTROL[text])
                           and 'compound_rel' in r for r in readings):
                    yield f'{text} Expected a two-part name.'
            elif readings:
                yield f'{text} Unexpected reading.'
