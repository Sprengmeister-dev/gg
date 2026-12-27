"""Contrast sets for weak stems, modified bare NPs and measure expressions."""
from pnc import quantified
from questions import linked

PP = {
    'Er lebt in einsamer Natur.': ('_in_p_loc_rel', '_einsam_a_rel', '_natur_n_rel'),
    'Sie kämpft für geistiges Eigentum.': ('_fuer_p_sel_rel', '_geistig_a_rel', '_eigentum_n_rel'),
    'Sie arbeitet bei laufendem Motor.': ('_bei_p_condition_rel', '_laufend_a_rel', '_motor_n_rel'),
    'Er schläft bei laufender Maschine.': ('_bei_p_condition_rel', '_laufend_a_rel', '_maschine_n_rel'),
    'Der Wagen steht wegen kaputter Lichtmaschine.': ('_wegen_p_rel', '_kaputt_a_rel', '_maschine_n_rel'),
    'Er arbeitet wegen defekter Heizung.': ('_wegen_p_rel', '_defekt_a_rel', '_heizung_n_rel'),
    'Er schläft wegen defekten Motors.': ('_wegen_p_rel', '_defekt_a_rel', '_motor_n_rel'),
    'Er spart durch Senkung der Kosten.': ('_durch_p_rel', None, '_senkung_n_rel'),
}
MONEY = {
    'Er zahlt einen Euro.': ('euro', None, None),
    'Er zahlt mehr als drei Euro.': ('euro', 'mehr', None),
    'Er zahlt weniger als drei Euro.': ('euro', 'weniger', None),
    'Er zahlt mehr als 100 Dollar.': ('dollar', 'mehr', None),
    'Er zahlt mehr als eine Milliarde Dollar.': ('dollar', 'mehr', 'milliarde'),
    'Er zahlt drei Millionen Euro.': ('euro', None, 'million'),
    'Er zahlt mehrere Millionen Euro.': ('euro', None, 'million'),
    'Er zahlt eine Billion Dollar.': ('dollar', None, 'Billion'),
}
COORD = [
    'Ein kluger und netter Mann schläft.', 'Ein kluger, netter Mann schläft.',
    'Ein kluger, netter und schöner Mann schläft.', 'Die alten und müden Männer schlafen.',
]
POSITIVE = [
    'Er arbeitet seit vorigem Jahr.', 'Er arbeitet seit voriger Woche.',
    'Er spart durch gezielte Senkung der Kosten.', 'Er spart durch den Umbau.',
    'Er vertuschte den Fall.', 'Er hat den Fall vertuscht.', 'Die vertuschten Fälle sind bekannt.',
    'Er will den Fall vertuschen.', 'Er beleidigte den Mann.', 'Er hat den Mann beleidigt.',
    'Der Staat hat den Vertrag ratifiziert.', 'Sie rehabilitierte den Mann.',
    'Er triumphierte.', 'Er hat triumphiert.', 'Er vereitelte den Plan.',
    'Er titulierte den Mann.', 'Die Bienen schwirrten.', 'Die Bienen sind geschwirrt.',
    'Er hat das Verfahren institutionalisiert.', 'Drei Millionen Euro fehlen.',
    'Eine Million Euro fehlt.', 'Er zahlt Geldstrafen von mehr als einer Milliarde Dollar.',
    'Er gibt den Kindern drei Millionen Euro.', 'Er zahlt tausend Euro.',
]
NEGATIVE = [
    'Er lebt in großem Haus.', 'Sie kämpft für geistigem Eigentum.',
    'Er arbeitet seit vorigen Jahr.', 'Er arbeitet seit voriger Tür.',
    'Er arbeitet wegen Heizung.', 'Sie arbeitet bei Motor.', 'Sie arbeitet bei teurem Motor.',
    'Er schläft bei schlafendem Motor.', 'Er schläft wegen laufendem Motor.',
    'Er arbeitet bei Motor des Mannes.', 'Er schläft bei laufender Motor.',
    'Er spart durch Senkung.', 'Er hat den Fall gevertuscht.', 'Er hat den Mann gebeleidigt.',
    'Er hat getriumphiert.', 'Er vertuschten die Fälle.', 'Die vertuschte Fälle sind bekannt.',
    'Drei Millionen Euro fehlt.', 'Eine Million Euro fehlen.', 'Er zahlt eine Euro.',
    'Er zahlt ein Euro.', 'Er zahlt ein Dollar.', 'Er zahlt Million Euro.',
    'Er zahlt zwei Million Euro.', 'Er zahlt drei Euros.', 'Er zahlt zwei Millionen Dollars.',
    'Er zahlt drei, Millionen Euro.', 'Er zahlt mehr als Euro.', 'Er zahlt mehr als als drei Euro.', 'Er zahlt mehr als, drei Euro.',
    'Er zahlt mehr, als drei Euro.', 'Er zahlt zwei Millionen Euro Euro.',
    'Er zahlt mehr als mehr als zwei Euro.', 'Er zahlt eine Millionen Euro.',
]
# Commas may allow an independent apposition analysis.
EXCLUDE = {'Er zahlt drei Millionen, Euro.': 'million-currency',
           'Er schläft bei laufendem, Motor.': 'operating-bei-'}
SENTENCES = [*PP, *MONEY, *COORD, *POSITIVE, *NEGATIVE, *EXCLUDE]
assert len(SENTENCES) == len(set(SENTENCES))


def check(rows):
    for text, readings in zip(SENTENCES, rows):
        if text in NEGATIVE:
            if readings:
                yield f'{text} Unexpected reading.'
        elif text in EXCLUDE:
            if any(EXCLUDE[text] in r for r in readings):
                yield f'{text} Unlicensed construction across punctuation.'
        elif not readings:
            yield f'{text} No reading.'
        elif text in COORD:
            if len(readings) != 1:
                yield f'{text} Expected a single coordinated modifier.'
        elif text in PP:
            prep, adj, noun = PP[text]
            if not any(quantified(r, noun) and linked(r, prep, 'ARG2', noun)
                       and (not adj or linked(r, adj, 'ARG1', noun)) for r in readings):
                yield f'{text} Missing quantified, linked PP complement.'
            if prep == '_bei_p_condition_rel' and len(readings) != 1:
                yield f'{text} Spurious participle alternative.'
        elif text in MONEY:
            if len(readings) != 1:
                yield f'{text} Unexpected ambiguity in the amount.'
            unit, bound, scale = MONEY[text]
            noun = f'_{unit}_n_currency_rel'
            for r in readings:
                if not linked(r, '_zahlen_v_n-a-haben_rel', 'ARG2', noun):
                    yield f'{text} Missing currency object.'
                if bound and not linked(r, f'_{bound}+als_a_rel', 'ARG1', noun):
                    yield f'{text} Missing amount threshold.'
                if scale and not (quantified(r, noun)
                                  and linked(r, 'unspec_mod_rel', 'ARG1', noun)
                                  and linked(r, 'unspec_mod_rel', 'ARG2', f'_{scale}_n_rel')):
                    yield f'{text} Missing scale relation or quantifier.'
