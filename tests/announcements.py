"""Independent clause links, PP scope and explicitly selected reports."""
import re

from coord_root import SENTENCE_ROOTS
from questions import linked

FRAMES = ['In der Stadt: Peter schläft.', 'In Berlin: Wer gewinnt?',
          'In der Stadt: Schläft er?', 'Am Montag: Er kommt.',
          'Im Gegenteil: Peter kommt.', 'Nach dem Spiel: Die Fans jubeln.']
PAIRS = ['Und eines ist klar: Es folgen weitere Titel.',
         'Die Botschaft lautet: Investiert in die Innovation.',
         'Er ist müde: Schlaf jetzt!', 'Und eines ist klar: Er kommt.', 'Und er ist müde: Er schläft.',
         'Aber die Frau kommt: Er schläft.', 'Video: Er kommt: Wer gewinnt?',
         'Er ist müde: Die Frau schläft, aber er kommt.', 'Er kommt: Die Frau schläft.', 'Er ist müde: Er schläft.',
         'Er hat eine Frage: Wann kommt der Mann?',
         'Er kommt: „Er schläft.“', 'Sie hat eine Frage: „Wer gewinnt?“',
         'Es gibt Kritik: „Die Straße ist zu eng.“',
         'Er ist müde: Er schläft und sie arbeitet.',
         'Er ist müde: Er schläft; sie arbeitet.',
         'Er ist müde: Die Frau schläft, und er liest.']
COMMANDS = ['Er sagt: Geh!', 'Er sagt: „Geh!“', 'Er sagt: Geh.', 'Er sagt ihr: Geh!',
            'Er sagt: Lies das Buch!', 'Er sagt: Schlaf ein!', 'Er sagt: Gehen Sie!',
            'Er sagt: „Gehen Sie!“', 'Er sagt: Schlafen Sie.', 'Er sagt: Kommen Sie!']
PRESENTATIONS = ['Er sagt: Es folgen Titel.', 'Er sagt: „Es folgen Titel.“']
REPORTS = COMMANDS + PRESENTATIONS + ['Er sagte dazu: „Er schläft.“', 'Er sagte gestern: Peter schläft.',
           '«Das heißt konkret: Er schläft.»', 'Er sagt: „Er schläft und sie liest.“', 'Er sagt: Der Mann schläft.',
           'Er berichtet: „Peter kommt.“', 'Sie erklärt: „Peter kommt.“',
           'Er antwortet: „Er schläft.“', 'Er antwortet ihr: „Er schläft.“']
CONTROLS = ['Er sagt: Gehen sie?', 'Er sagt: Gehen Sie?', 'Er sagt: Sie gehen!',
            'Er sagt, er schläft.', 'Er kommt; sie geht.', 'Er kommt, sie geht.',
            'Er kommt – sie geht.', 'Die Wahl: Gewinnt Peter?']
BAD = ['Er sagt: Gehen sie!', 'Er sagt: Kommen sie!', 'Er sagt: Geht er!',
       'Er behauptet: Gehen Sie!', 'Er sagt: Geh?', 'Er glaubt: Geh!', 'Er hofft: Geh!', 'Er sagt: geh!', 'Er sagt: „geh!“',
       'Er sagt: „Geh“', 'Er sagt, geh!', 'Er sagt: Es folgen ein Mann.',
       'Er sagt: Es folgen.', 'Und er ist müde: er schläft.', 'Er kommt: Peter schläft: Die Frau liest.',
       'Er ist müde: er schläft.', 'Er ist müde: Er schlafen.',
       'Er ist müde: Er schläft', 'Mit den Mann: Die Frau kommt.',
       'In die Stadt: Peter schläft.', 'In der Stadt: die Frau kommt.',
       'In der Stadt: Die Frau kommen.', 'In der Stadt: Die Frau.',
       'In der Stadt: Weil die Frau kommt.', 'Er kommt: „er schläft.“',
       'Er kommt: „Er schläft“', 'Er kommt: „Er schläft“.', 'Er kommt: „Er schläft.«',
       'Er kommt: „Weil er schläft.“', 'Er sagt: er schläft.']
SENTENCES = [*FRAMES,*PAIRS,*REPORTS,*CONTROLS,*BAD]


def run(parse, ace, image):
    rows = parse(ace, image, SENTENCES, roots=SENTENCE_ROOTS, trees=True)
    for text, readings in zip(SENTENCES, rows):
        if bool(readings) != (text not in BAD):
            yield f'{text} Unexpected reading count {len(readings)}.'
        if text in CONTROLS and any(' colon-directive ' in r for r in readings):
            yield f'{text} Unexpected directive.'
        if text in COMMANDS:
            if len(readings) != 1:
                yield f'{text} Expected one directive.'
            for r in readings:
                if not re.search(r' (colon|quoted)-directive ', r) or 'SF: comm' not in r:
                    yield f'{text} Missing independent imperative force.'
                if text in COMMANDS[:3]:
                    content = re.search(r'"_gehen_v_n-sein_rel"<[^>]+> LBL: (h\d+)', r)
                    if not content or not re.search(
                            r'"_sagen_v_n-h-haben_rel"[^]]*ARG2: '+content[1]+' ', r):
                        yield f'{text} Unlinked imperative.'
        if text in PRESENTATIONS and not any(
                re.search(r' (colon|quoted)-presentative ', r) for r in readings):
            yield f'{text} Expected positional es.'
        if text in FRAMES and not any(' prepositional-frame ' in r for r in readings):
            yield f'{text} Missing prepositional frame.'
        if text == FRAMES[0] and not any(
                linked(r, '_in_p_loc_rel', 'ARG1', '_schlafen_v_n-haben_rel') and
                linked(r, '_in_p_loc_rel', 'ARG2', '_stadt_n_rel') for r in readings):
            yield f'{text} Unlinked circumstance.'
        if text in PAIRS and not any(' clause-announcement ' in r for r in readings):
            yield f'{text} Missing independent continuation.'
        if text == 'Er kommt: Die Frau schläft.' and not any(
                linked(r, 'announcement_rel', 'ARG1', '_kommen_v_n-sein_rel') and
                linked(r, 'announcement_rel', 'ARG2', '_schlafen_v_n-haben_rel') for r in readings):
            yield f'{text} Unlinked events.'
        if text in REPORTS + CONTROLS and any('announcement_rel' in r for r in readings):
            yield f'{text} Unexpected independent continuation.'
