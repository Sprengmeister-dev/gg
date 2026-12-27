"""Lexical frame, inflection and score selection contrasts for the news audit."""
import re

from pnc import quantified
from questions import linked

ROLES = {
    'Er verwaltet das Geld.': ('_verwalten_v_n-a-haben_rel', 'ARG2', '_geld_n_rel'),
    'Er bildet die Lage ab.': ('_ab+bilden_v_n-a-haben_rel', 'ARG2', '_lage_n_rel'),
    'Er kühlt das Wasser ab.': ('_ab+kühlen_v_n-a-haben_rel', 'ARG2', '_wasser_n_rel'),
    'Das Wasser kühlt ab.': ('_ab+kühlen_v_n-sein_rel', 'ARG1', '_wasser_n_rel'),
    'Er hat das abgestritten.': ('_ab+streiten_v_n-a-haben_rel', 'ARG2', '_pron_n_deictic_rel'),
    'Er spiegelt ihm den Erfolg vor.': ('_vor+spiegeln_v_n-a-d-haben_rel', 'ARG2', '_erfolg_n_rel'),
    'Das Pferd galoppiert.': ('_galoppieren_v_n-sein_rel', 'ARG1', '_pferd_n_rel'),
}
ACCEPT = [
    'Er verwaltete das Geld.', 'Er hat das Geld verwaltet.', 'Er hat die Lage abgebildet.',
    'Er goutiert den Plan.', 'Er bündelt die Kräfte.', 'Er emuliert den Rechner.',
    'Er hat das Buch betitelt.', 'Er unterteilt die Gruppe.', 'Er hat die Daten gesichtet.',
    'Er unterschlägt das Geld.', 'Er unterschlug das Geld.', 'Er hat das Geld unterschlagen.',
    'Er spiegelt den Erfolg vor.', 'Er hat ihm den Erfolg vorgespiegelt.',
    'Er sagt, dass er ihm den Erfolg vorspiegelt.', 'Er spiegelt den Erfolg dem Mann vor.',
    'Anhänger streiten das ab.', 'Er stritt das ab.', 'Er sagt, dass er das abstreitet.',
    'Er wehrt den Angriff ab.', 'Er hat den Angriff abgewehrt.', 'Er ist ausgerückt.',
    'Die Uhr tickt.', 'Die Uhr hat getickt.', 'Das Wasser ist abgekühlt.',
    'Er arbeitet mitunter.', 'Er arbeitet durchwegs.', 'Er arbeitet eigens dafür.',
    'Sie gewannen das Spiel.', 'Sie haben das Spiel gewonnen.', 'Sie gewännen das Spiel.',
    'Er verzieh ihm den Fehler.', 'Er hat den Fehler verziehen.',
    'Er zerriss den Brief.', 'Er zerrisse den Brief.', 'Er hat den Brief zerrissen.',
    'Es erwies sich, dass er schlief.',
    'Er gewinnt mit 1:0 und sie verliert mit 2:1.',
    'Er gewann 1:0 und sie verlor 2:1.',
]
SCORES = {
    'Das 2:1 ist wichtig.': 'n', 'Das 0:0 ist wichtig.': 'n', 'Das 104:121 ist wichtig.': 'n',
    'Er gewinnt 2:1.': 'a', 'Sie gewannen 104:121.': 'a', 'Sie spielen 1:1.': 'a',
    'Er gewinnt heute 2:1.': 'a', 'Er gewinnt 2:1 heute.': 'a', 'Das Spiel endet 0:0.': 'a',
    'Er sagt, dass die Mannschaft 2:0 gewinnt.': 'a', 'Er hat gestern 2:1 gewonnen.': 'a',
    'Er gewinnt mit 2:1.': 'mit', 'Er gewinnt das Spiel mit 2:1.': 'mit',
    'Er verliert mit 1:3.': 'mit', 'Die Mannschaft siegte mit 3:1.': 'mit',
    'Es steht 1:0.': 'state', 'Es stand 1:0.': 'state', 'Es steht jetzt 1:0.': 'state',
    'Er sagt, dass es 1:0 steht.': 'state', 'Jetzt steht es 1:0.': 'state', 'Steht es 1:0?': 'state',
}
BOUND = {
    'Der 1:0-Sieg war wichtig.': '_sieg_n_rel',
    'Die 1:0-Siege waren wichtig.': '_sieg_n_rel',
    'Der 2:1-Erfolg ist wichtig.': '_erfolg_n_rel',
    'Der 12:13-Erfolg ist wichtig.': '_erfolg_n_rel',
    'Die 2:1-Niederlage ist bitter.': '_niederlage_n_rel',
    'Die 1:3-Pleite war bitter.': '_pleite_n_rel',
    'Das 2:1-Spiel ist wichtig.': '_spiel_n_rel',
    'Er gewann mit einem 2:1-Sieg.': '_sieg_n_rel',
}
REJECT = [
    'Die 1:0-Sieg war wichtig.', 'Das 1:0-Sieg war wichtig.',
    'Der 1:0-Siege war wichtig.', 'Der 1:0-Sieg waren wichtig.',
    'Der 01:0-Sieg war wichtig.', 'Der 2:00-Sieg war wichtig.',
    'Der 2:1-sieg war wichtig.', 'Der 2::1-Sieg war wichtig.',
    'Der 2:1 Sieg war wichtig.', 'Der 2:1- Sieg war wichtig.',
    'Der 2:1- war wichtig.', 'Der 2:1-Pleite war bitter.',
    'Der 2:1-Sieges war wichtig.',
    'Er verwalten das Geld.', 'Er verwaltet dem Kind.', 'Er hat das Geld geverwaltet.',
    'Er hat die Lage geabbildet.', 'Er emuliert dem Rechner.', 'Er hat den Plan gegoutiert.',
    'Er hat das Geld unterschlagt.', 'Er hat das Geld untergeschlagen.',
    'Er hat die Gruppe untergeteilt.', 'Er streitet dem Kind ab.', 'Er hat das geabstritten.',
    'Er sagt, dass er das streitet ab.', 'Er hat den Angriff geabwehrt.',
    'Er hat das Wasser geabkühlt.', 'Die Uhr tickt den Mann.', 'Das Pferd ist gegaloppiert.',
    'Sie gewonnen das Spiel.', 'Er verzeihte den Fehler.', 'Er zerreißte den Brief.',
    'Es erweiste sich, dass er schlief.', 'Der 2:1 ist wichtig.', 'Die 2:1 ist wichtig.',
    'Das 1:1 sind wichtig.', 'Er schläft 2:1.', 'Er zahlt 2:1.', 'Er schläft mit 2:1.',
    'Er hat mit 2:1 geschlafen.', 'Er wird 2:1 schlafen.', 'Er möchte 2:1.', 'Es regnet 2:1.',
    'Er gewinnt 2:1 3:1.', 'Er gewinnt 2:1 mit 2:1.', 'Er gewinnt mit 2:1 mit 2:1.',
    'Er steht 1:0.', 'Es stehen 2:1.', 'Er weiß, dass er 1:0 steht.',
    'Es steht 1:0 1:0.', 'Er gewinnt mit 2:1 Uhr.', 'Er kommt um 2:1.', 'Er kommt um 1:0 Uhr.', 'Er gewann 1::0.', 'Das 01:1 ist wichtig.',
]
SENTENCES = [*ROLES, *ACCEPT, *SCORES, *BOUND, *REJECT]
assert len(SENTENCES) == len(set(SENTENCES))


def check(rows):
    for text, readings in zip(SENTENCES, rows):
        if text in REJECT:
            if readings:
                yield f'{text} Unexpected analysis.'
        elif not readings:
            yield f'{text} No analysis.'
        elif text in ROLES and not any(linked(r, *ROLES[text]) for r in readings):
            yield f'{text} Missing semantic role {ROLES[text]}.'
        elif text in BOUND:
            value = re.search(r'\d+:\d+', text).group()
            if len(readings) != 1 or not linked(readings[0], '_spielstand_a_rel', 'ARG1', BOUND[text]):
                yield f'{text} Expected exactly one score linked to {BOUND[text]}.'
            if any(f'CARG: "{value}"' not in r or 'clock_time' in r for r in readings):
                yield f'{text} Score lost or confused with a time.'
        elif text in SCORES:
            kind = SCORES[text]
            pred = '_spielstand_a_rel' if kind == 'a' else '_spielstand_n_rel'
            value = re.search(r'\d+:\d+', text).group()
            for r in readings:
                if pred not in r or f'CARG: "{value}"' not in r or 'clock_time' in r:
                    yield f'{text} Missing score value or unexpected clock.'
                if kind == 'mit' and not (quantified(r, pred) and linked(r, '_mit_p_rel', 'ARG2', pred)):
                    yield f'{text} Missing quantified complement of mit.'
                if kind == 'state' and not (quantified(r, pred) and linked(r, '_stehen_v_score_rel', 'ARG1', pred)):
                    yield f'{text} Missing quantified score complement.'
                if kind == 'a' and not any(linked(r, pred, 'ARG1', host) for host in
                                           re.findall(r'"(_[^"]+_v_[^"]+_rel)"', r)):
                    yield f'{text} Score not linked to event.'
            if len(readings) != 1:
                yield f'{text} Unexpected score ambiguity ({len(readings)}).'
