"""Argument composition with existential es and transitive zu infinitives."""
from coord_root import SENTENCE_ROOTS
from news_control import controls
from questions import linked

TRANSITIVE = {
    'Es gibt ein Buch zu lesen.': ('_lesen_v_n-a-haben_rel', '_buch_n_rel'),
    'Es gibt Bücher zu lesen.': ('_lesen_v_n-a-haben_rel', '_buch_n_rel'),
    'Es gibt einen Mann zu sehen.': ('_sehen_v_n-a-haben_rel', '_mann_n_rel'),
    'Einen Mann gibt es zu sehen.': ('_sehen_v_n-a-haben_rel', '_mann_n_rel'),
}
GOOD = [*TRANSITIVE, 'Es gibt viel zu tun.', 'Es gab viel zu tun.',
        'Hier gibt es viel zu tun.', 'Es gibt nichts zu essen.',
        'Es gab im Haus nichts zu essen.', 'Es gibt etwas zu trinken.',
        'Es gibt kein Geld zu verdienen.', 'Es gibt nur 22 Tassen zu kaufen.',
        'Es gibt schöne Bilder zu sehen.', 'Es gibt etwas zu besprechen.',
        'Es gibt heute ein Buch zu gewinnen.', 'Es gibt weniger zu tun.',
        'Es gibt dort Geld zu verdienen.', 'Es gibt vieles zu entdecken.',
        'Es gibt nichts zu verbergen.', 'Es gibt viele Probleme zu lösen.',
        'Es gibt viel zu tun und zu sehen.']
OTHER = ['Es gibt Bücher.', 'Er gibt ihr das Buch.', 'Er hat ein Buch zu lesen.',
         'Das Buch ist zu lesen.', 'Er bittet sie, ein Buch zu lesen.']
BAD = ['Es gibt den Mann zu helfen.', 'Es gibt den Mann zu schlafen.',
       'Es gibt der Frau zu lesen.', 'Es gibt ein Buch lesen.',
       'Es geben Bücher zu lesen.', 'Sie gibt Bücher zu lesen.',
       'Es gibt einen Mann zu kommen.', 'Es gibt ihm zu schlafen.',
       'Er gibt Bücher zu lesen.', 'Es gibt ein Buch zu regnen.',
       'Es gibt Bücher zu sein.', 'Es gibt die Frau das Buch zu lesen.',
       'Es gibt ein Buch zu lesen ist.', 'Es gibt Bücher zu lesen zu geben.']
SENTENCES = GOOD + OTHER + BAD


def run(parse, ace, image):
    for text, rows in zip(SENTENCES, parse(ace, image, SENTENCES, roots=SENTENCE_ROOTS, trees=True)):
        modal = [r for r in rows if ' geben-exist-modal ' in r]
        if bool(rows) != (text not in BAD) or bool(modal) != (text in GOOD):
            yield f'{text} Expected modal {text in GOOD}, got {len(modal)}/{len(rows)}.'
        if text in TRANSITIVE:
            verb, patient = TRANSITIVE[text]
            if len(modal) != 1 or not (
                    linked(modal[0], verb, 'ARG2', patient)
                    and controls(modal[0], '_geben_v_modal-expl_rel', 'ARG1', verb)):
                yield f'{text} Check embedded object and modal scope.'
