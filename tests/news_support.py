"""Lexically selected bare PPs in several orders and under passive."""
from coord_root import SENTENCE_ROOTS
from questions import linked
from news_control import controls

ROLES = {
    'Die Frau ist zu Fall gekommen.': ('_kommen_v_n-fall-sein_rel', 'ARG2', '_fall_n_rel'),
    'Die Maschine kommt in Schwung.': ('_kommen_v_n-motion-sein_rel', 'ARG2', '_schwung_n_rel'),
    'Er bringt die Maschine in Schwung.': ('_bringen_v_n-a-motion-haben_rel', 'ARG3', '_schwung_n_rel'),
    'Die Hilfe wird in Anspruch genommen.': ('_nehmen_v_n-a-recourse-haben_rel', 'ARG2', '_hilfe_n_rel'),
    'Er gibt den Bau in Auftrag.': ('_geben_v_n-a-commission-haben_rel', 'ARG3', '_auftrag_n_rel'),
    'Den Bau gibt die Frau in Auftrag.': ('_geben_v_n-a-commission-haben_rel', 'ARG2', '_bau_n_rel'),
    'Die Lösung kommt in Betracht.': ('_kommen_v_n-consideration-sein_rel', 'ARG2', '_betracht_n_rel'),
    'Er zieht die Lösung in Betracht.': ('_ziehen_v_n-a-consideration-haben_rel', 'ARG3', '_betracht_n_rel'),
    'Den Mann setzt sie in Kenntnis.': ('_setzen_v_n-a-inform-haben_rel', 'ARG2', '_mann_n_rel'),
    'Das Auto geht in Serie.': ('_gehen_v_n-onset-sein_rel', 'ARG2', '_serie_n_rel'),
    'Er zieht das Haus in Mitleidenschaft.': ('_ziehen_v_n-a-involvement-haben_rel', 'ARG3', '_mitleidenschaft_n_rel'),
}
GOOD = [
    'Der Mann kommt zu Fall.',
    'Er hat die Maschine in Schwung gebracht.',
    'Er nimmt die Hilfe in Anspruch.',
    'Die Frau hat die Hilfe in Anspruch genommen.',
    'Die Hilfe wurde in Anspruch genommen.',
    'Sie hat den Bau in Auftrag gegeben.',
    'Der Bau wird in Auftrag gegeben.',
    'Der Mann stellt Hilfe in Aussicht.',
    'Er stellt die Hilfe in Aussicht.',
    'Der Mann kommt in Betracht.',
    'Die Lösung wird in Betracht gezogen.',
    'Er bringt die Arbeit zu Ende.',
    'Das Spiel geht zu Ende.',
    'Die Frau tritt in Erscheinung.',
    'Der Wunsch geht in Erfüllung.',
    'Der Mann geht in Berufung.',
    'Sie geht in Pension.',
    'Sie tritt in Pension.',
    'Er setzt die Frau in Kenntnis.',
    'Er hat die Frau in Kenntnis gesetzt.',
    'Die Frau wird in Kenntnis gesetzt.',
    'Sie tritt mit Peter in Verbindung.',
    'Sie tritt in Verbindung.',
    'Der Mann gerät in Verruf.',
    'Die Firma gerät in Verruf.',
    'Er bringt die Firma in Verruf.',
    'Er hat das Geld in Umlauf gebracht.',
    'Die Münze kommt in Umlauf.',
    'Der Mann gerät in Konflikt.',
    'Er kommt in Mode.',
    'Der Sender geht auf Sendung.',
    'Das steht unter Strafe.',
    'Er gewinnt an Boden.',
    'Er verliert an Boden.',
    'Er gewinnt an Fahrt.',
    'Er verliert an Fahrt.',
    'Sie hat das Haus in Mitleidenschaft gezogen.',
    'Das Haus wird in Mitleidenschaft gezogen.',
    'Den Mann hat sie in Kenntnis gesetzt.',
    'Den Vertrag zieht sie in Betracht.',
    'Den Plan hat die Frau in Betracht gezogen.',
    'Die Hilfe nimmt er in Anspruch.',
    'Die Hilfe hat er in Anspruch genommen.',
    'In Betracht zieht die Frau den Vertrag.',
    'In Betracht kommt nur diese Lösung.',
    'In Auftrag gab er den Bau.',
    'In Anspruch nahm er die Hilfe.',
]
BAD = [
    'Er bringt das Haus in Mitleidenschaft.',
    'Er bringt sie in Auftrag.',
    'Er gibt in Auftrag.',
    'Er gibt ihm in Auftrag.',
    'Er nimmt in Anspruch.',
    'Er nimmt dem Mann in Anspruch.',
    'Er kommt in Anspruch.',
    'Er kommt in Auftrag.',
    'Er gerät in Serie.',
    'Er geht in Betracht.',
    'Er tritt in Auftrag.',
    'Er kommt in Kenntnis.',
    'Er gibt das Geld in Betracht.',
    'Er zieht das Haus in Auftrag.',
    'Er setzt den Mann in Mitleidenschaft.',
    'Er bringt in Schwung.',
    'Er nimmt ihn zu Fall.',
    'Er hat in Betracht gekommen.',
    'Er gibt das Geld in auftrag.',
    'Er setzt die Frau in kenntnis.',
    'Sie zieht die Lösung in Betrachtung.',
    'Er schläft in Kauf.',
    'Er kauft in Betracht.',
    'Er liest an Boden.',
]

LITERAL = {'Er kommt in Schwünge.': 'in-schwung-motion',
           'Sie geht in Serien.': 'in-serie-entry-gehen'}
CLAUSES = {}
CONTROL = {}
for verb, finite, phrase, part, key in [
        ('ziehen', 'zieht', 'in Betracht', 'gezogen', 'consideration'),
        ('stellen', 'stellt', 'in Aussicht', 'gestellt', 'prospect'),
        ('nehmen', 'nimmt', 'in Kauf', 'genommen', 'acceptance')]:
    CONTROL[f'Die Frau {finite} {phrase}, zu kommen.'] = (
        f'_{verb}_v_n-{key}-s-haben_rel', f'_{phrase.split()[1].lower()}_n_rel')
    GOOD.extend([f'Er {finite} {phrase}, ihn zu sehen.',
                 f'Sie hat {phrase} {part}, zu gehen.'])
    BAD.extend([f'Er {finite} {phrase}, gehen.',
                f'Er {finite} {phrase}, zu regnen.',
                f'Er {finite} {phrase}, er geht.'])
    for pro in ('', ' es'):
        for frame in (f'Er {finite}{pro} {phrase}', f'Er hat{pro} {phrase} {part}'):
            CLAUSES[frame+', dass sie kommt.'] = f'{verb}-{key}-'+('correlate' if pro else 'clause')
    BAD.extend((f'Er {finite} ihn {phrase}, dass sie kommt.',
                f'Er {finite} {phrase} dass sie kommt.',
                f'Er {finite} es {phrase}, dass kommt sie.',
                f'Er {finite} {phrase}.'))
CLAUSES['Es wird in Betracht gezogen, dass er kommt.'] = 'ziehen-consideration-clause'
GOOD.extend(['Er zieht die Idee, dass er kommt, in Betracht.',
             'Sie zieht ihn in Betracht.', 'Er nimmt es in Kauf.',
             'Er zieht es in Betracht.', 'Er stellt es in Aussicht.'])
GOOD.extend(['Er nimmt in Kauf, gesehen zu werden.',
             'Er zieht in Betracht, gesehen zu werden.',
             'Man sollte in Betracht ziehen, zu gehen.',
             'Die Frau hat in Betracht gezogen, den Mann zu besuchen.',
             'Er nimmt in Kauf, Geld zu verlieren.'])
BAD.extend(['Er zieht den Mann in Betracht, zu kommen.', 'Er zieht in Kauf, zu gehen.',
            'Er nimmt in Kauf, zu werden.'])
SENTENCES = [*CONTROL, *ROLES, *GOOD, *BAD, *LITERAL, *CLAUSES]


def run(parse, ace, image):
    rows = parse(ace, image, SENTENCES, roots=SENTENCE_ROOTS, trees=True)
    for text, items in zip(SENTENCES, rows):
        if bool(items) != (text not in BAD):
            yield f'{text} Unexpected acceptability.'
        if text in ROLES and not any(linked(r, *ROLES[text]) for r in items):
            yield f'{text} Check nominal role {ROLES[text]}.'
        if text in CONTROL:
            pred, noun = CONTROL[text]
            if not any(linked(r, pred, 'ARG1', '_frau_n_rel') and
                       linked(r, pred, 'ARG2', noun) and
                       linked(r, '_kommen_v_n-sein_rel', 'ARG1', '_frau_n_rel') and
                       controls(r, pred, 'ARG3', '_kommen_v_n-sein_rel') for r in items):
                yield f'{text} Missing subject control or infinitival scope.'
        if text in CLAUSES:
            if not any(CLAUSES[text] in r and ' dass-comp ' in r for r in items):
                yield f'{text} No clausal object.'
            if any(' dass-mod ' in r or
                   ('es-expl-acc' in r and 'unpers-passiv-lrule' in r) for r in items):
                yield f'{text} Free adjunct or retained accusative.'
        if text in LITERAL and any(LITERAL[text] in r for r in items):
            yield f'{text} Unexpected fixed phrase with a plural head.'
