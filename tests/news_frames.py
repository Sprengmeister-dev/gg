"""Check independent topic frames, bare role PPs and Partizip I valence."""
import re
from coord_root import SENTENCE_ROOTS
from pnc import quantified
from questions import linked

TOPICS = {
    'Die Wahl: Peter gewinnt.': 'nominal',
    'Die Wahl: Wer gewinnt?': 'nominal',
    'Die Wahl: Gewinnt Peter?': 'nominal',
    'Die neue Wahl: Peter gewinnt.': 'nominal',
    'Wahl: Peter gewinnt.': 'bare',
    'Neue Wahl: Wer gewinnt?': 'bare',
    'Wahl: Gewinnt Peter?': 'bare',
}
NAMES = ['Peter', 'Karl', 'Anna', 'Maria', 'Hans', 'Andrea', 'Thomas', 'Paul']
ROLES = {
    'Leitung': 'leitung', 'Vorsitz': 'vorsitz', 'Anleitung': 'anleitung',
    'Regie': 'regie', 'Vermittlung': 'vermittlung', 'Nutzung': 'nutzung',
    'Einsatz': 'einsatz',
}
REQUESTS = {
    'Einladung': 'einladung', 'Veranlassung': 'veranlassung',
    'Weisung': 'weisung', 'Anweisung': 'anweisung', 'Aufforderung': 'aufforderung',
    'Anregung': 'anregung', 'Bitte': 'bitte-n',
}
PP = {f'Er arbeitet unter {n} der Polizei.': ('_unter_p_means_rel', v)
      for n, v in ROLES.items()}
PP.update({f'Er arbeitet auf {n} der Polizei.': ('_auf_p_request_rel', v)
           for n, v in REQUESTS.items()})
PP.update({
    'Unter ärztlicher Leitung arbeitet er.': ('_unter_p_means_rel', 'leitung'),
    'Er arbeitet unter Hinweis auf den Vertrag.': ('_unter_p_means_rel', 'hinweis'),
    'Er arbeitet unter Anleitung.': ('_unter_p_means_rel', 'anleitung'),
    'Auf Einladung arbeitet er.': ('_auf_p_request_rel', 'einladung'),
})
PARTICIPLES = {
    'Das überholende Auto kommt.': '_überholen_v_n-haben_rel',
    'Das den Mann überholende Auto kommt.': '_überholen_v_n-a-haben_rel',
    'Das entgegenkommende Auto kommt.': '_entgegen+kommen_v_n-sein_rel',
    'Das ihm entgegenkommende Auto kommt.': '_entgegen+kommen_v_n-d-sein_rel',
}
CONTROLS = [
    'Er sagt: Peter schläft.', 'Peter: „Er schläft.“', 'Er arbeitet unter der Leitung der Polizei.',
    'Er überholt.', 'Er überholt den Wagen.', 'Das Auto kommt ihm entgegen.',
    'Das Auto ist ihm entgegengekommen.', 'Das Auto ist entgegengekommen.',
    'Die beiden Peter schlafen.', 'Zwei Peter schlafen.', 'Die Beatles spielen.',
    'Die Männer schlafen.', 'Peter und Karl schlafen.', 'Er sieht Peter und Karl.',
    'Das fordernde Spiel beginnt.', 'Ein packendes Spiel beginnt.',
    'Er sieht die Frau.', 'Die Wahl beginnt.',
] + [f'{name} schläft.' for name in NAMES]
REJECT = [
    'Den Mann: Peter schläft.', 'Dem Mann: Peter schläft.', 'Einen Mann: Peter schläft.',
    'Neue Wahl: der Mann schläft.', 'Neue Wahl: Der Mann schlafen.',
    'Neue Wahl: Weil Peter schläft.', 'Neue Wahl: Peter.', 'Neue Wahl: Peter schläft',
    'Neue Wahl: Peter schläft..', 'Neuer Wahl: Peter gewinnt.', 'Neue Wahl: Peter schlafen.',
    'Er arbeitet unter ärztlichen Leitung.', 'Er arbeitet unter ärztliche Leitung.',
    'Er arbeitet auf ärztlicher Einladung.', 'Er arbeitet unter Mann der Polizei.',
    'Er arbeitet unter Vorsitz.', 'Er arbeitet unter Leitung.', 'Er arbeitet unter Hinweis.',
    'Das Auto hat ihm entgegengekommen.', 'Das Auto hat entgegengekommen.',
    'Das überholenden Auto kommt.', 'Das dem Mann überholende Auto kommt.',
    'Das ihn entgegenkommende Auto kommt.', 'Das den Mann fordernde Spiel beginnen.',
    'Das fordernden Spiel beginnt.', 'Er hilft den überholenden Mann.',
    'Das Rote Auto kommt.', 'Der Grüne Mann schläft.',
] + [f'{name} schlafen.' for name in NAMES]
SENTENCES = [*TOPICS, *PP, *PARTICIPLES, *CONTROLS, *REJECT]


def run(parse, ace, image):
    rows = parse(ace, image, SENTENCES, roots=SENTENCE_ROOTS, trees=True)
    if len(rows) != len(SENTENCES):
        raise ValueError('Incomplete frame regression')
    for text, readings in zip(SENTENCES, rows):
        if text in TOPICS and len(readings) != 1:
            yield f'{text} Expected a unique topic frame.'
        if text in REJECT:
            # Hans is also a plural of the common noun Han. Its meaning
            # is odd with schlafen, but only the personal name is singular.
            if any(text != 'Hans schlafen.' or '"_han_n_rel"' not in r or ' hans-ne ' in r
                   for r in readings):
                yield f'{text} Unexpected acceptance ({len(readings)}).'
            continue
        if not readings:
            yield f'{text} No analysis.'
            continue
        for result in readings:
            mrs = result.split(' ; ')[0]
            if text in TOPICS:
                force = 'ques' if text.endswith('?') else 'prop'
                root = re.search(r'INDEX: (e\d+).*? SF: (\w+)', mrs)
                if (not root or root[2] != force or
                        f' {TOPICS[text]}-topic-frame ' not in result or
                        mrs.count('"frame_topic_rel"') != 1 or
                        not linked(mrs, 'frame_topic_rel', 'ARG2', '_wahl_n_rel') or
                        not linked(mrs, 'frame_topic_rel', 'ARG1', '_gewinnen_v_n-haben_rel') or
                        not re.search(r'"frame_topic_rel"[^\]]+?ARG1: '+root[1]+r'\b', mrs) or
                        TOPICS[text] == 'bare' and not quantified(mrs, '_wahl_n_rel')):
                    yield f'{text} Incorrect topic, force or quantification.'
            elif 'frame_topic_rel' in mrs:
                yield f'{text} Spurious discourse frame.'
            if text in PP:
                prep, noun = PP[text]
                noun = '_' + noun + '_n_rel'
                if not quantified(mrs, noun) or not linked(mrs, prep, 'ARG2', noun):
                    yield f'{text} Incorrect PP binding.'
            if text in PARTICIPLES:
                if not linked(mrs, PARTICIPLES[text], 'ARG1', '_auto_n_rel'):
                    yield f'{text} Lost participial subject.'
