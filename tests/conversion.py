"""Test productive verb-to-noun conversion independently of the old word list."""

from infinitives import event_link
from questions import linked


# Require all roles in ONE reading. Other readings can be genuine adjuncts.
READING = {
    'Das Teilnehmen der Kinder ist gut.':
        ('_teil+nehmen_v_n-haben_rel', {'ARG1': '_kind_n_rel'}, ' inf-subject-genitive '),
    'Das Teilnehmen an der Wahl ist gut.':
        ('_teil+nehmen_v_n-an-haben_rel', {'ARG2': '_wahl_n_rel'}, ' convert-pp '),
    'Das schnelle Lesen des Buches durch den Mann ist gut.':
        ('_lesen_v_n-a-haben_rel', {'ARG1': '_mann_n_rel', 'ARG2': '_buch_n_rel'},
         ' inf-genitive-agent '),
    'Das lange Warten der Kinder auf den Bus ist gut.':
        ('_warten_v_n-auf-haben_rel', {'ARG1': '_kind_n_rel', 'ARG2': '_bus_n_rel'},
         '_auf_p_sel_rel'),
    'Das lange Schlafen des Kindes ist gut.':
        ('_schlafen_v_n-haben_rel', {'ARG1': '_kind_n_rel'}, ' inf-subject-genitive '),
    'Das Warten der Kinder auf den Bus ist gut.':
        ('_warten_v_n-auf-haben_rel', {'ARG1': '_kind_n_rel', 'ARG2': '_bus_n_rel'},
         '_auf_p_sel_rel'),
    'Das Vertrauen der Kinder auf den Mann ist gut.':
        ('_vertrauen_v_n-auf-haben_rel', {'ARG1': '_kind_n_rel', 'ARG2': '_mann_n_rel'},
         '_auf_p_sel_rel'),
    'Das Lesen des Buches durch den Mann ist gut.':
        ('_lesen_v_n-a-haben_rel', {'ARG1': '_mann_n_rel', 'ARG2': '_buch_n_rel'},
         ' inf-genitive-agent '),
    'Das Lesen durch den Mann ist gut.':
        ('_lesen_v_n-a-haben_rel', {'ARG1': '_mann_n_rel'}, ' inf-agent '),
    'Das Programmieren der Software durch die Frau ist gut.':
        ('_programmieren_v_n-a-haben_rel', {'ARG1': '_frau_n_rel', 'ARG2': '_software_n_rel'},
         ' inf-object-genitive '),
    'Das Schlafen des Kindes ist gut.':
        ('_schlafen_v_n-haben_rel', {'ARG1': '_kind_n_rel'}, ' inf-subject-genitive '),
    'Das Aufstehen des Kindes ist gut.':
        ('_auf+stehen_v_n-sein_rel', {'ARG1': '_kind_n_rel'}, ' inf-subject-genitive '),
    'Das Sichwaschen des Kindes ist gut.':
        ('_waschen_v_n-a-haben_rel', {'ARG1': '_kind_n_rel', 'ARG2': '_kind_n_rel'},
         ' convert-self_infl_rule '),
    'Das Warten auf den Bus ist gut.':
        ('_warten_v_n-auf-haben_rel', {'ARG2': '_bus_n_rel'}, '_auf_p_sel_rel'),
    'Das Nachdenken über den Mann ist gut.':
        ('_nach+denken_v_n-über-haben_rel', {'ARG2': '_mann_n_rel'}, '_ueber_p_sel_rel'),
    'Das Reden mit der Frau ist gut.':
        ('_reden_v_n-mit-haben_rel', {'ARG2': '_frau_n_rel'}, '_mit_p_sel_rel'),
    'Das Sichfreuen auf den Mann ist gut.':
        ('_freuen_v_n-refl-auf-über-haben_rel', {'ARG2': '_mann_n_rel'}, '_auf_p_sel_rel'),
    'Das Sichunterhalten über den Mann ist gut.':
        ('_unterhalten_v_n-refl-über-haben_rel', {'ARG2': '_mann_n_rel'}, '_ueber_p_sel_rel'),
}
FORMS = {
    'Das Feststellen ist gut.': 'feststellen',
    'Das Zeitungslesen ist gut.': 'lesen',
    'Das Sicheinwählen ist gut.': 'einwählen',
    'Das Sichausruhen ist gut.': 'ausruhen',
    'Das Sichunterhalten ist gut.': 'unterhalten',
    'Das Mitliefern ist gut.': 'mitliefern',
    'Die Zeit des Aufstehens ist gut.': 'aufstehen',
    'Die Zeit des Lesens ist gut.': 'lesen',
    'Das Feiern ist gut.': 'feiern',
    'Das Leeren ist gut.': 'leeren',
}
LEXICAL = {
    'Teilnehmen kann jeder.': ('_teil+nehmen_v_n-haben_rel', None),
    'Er nimmt teil.': ('_teil+nehmen_v_n-haben_rel', None),
    'Er nimmt an der Wahl teil.': ('_teil+nehmen_v_n-an-haben_rel', None),
    'Er hat teilgenommen.': ('_teil+nehmen_v_n-haben_rel', None),
    # Keep unrelated lower-case lexical edges when filtering compounds.
    'Leider gab es lange Wartezeiten.': ('_geben_v_a-expl-haben_rel', None),
    'Er glaubt, dass er schläft.': ('_glauben_v_n-h-haben_rel', None),
    'Das Schreiben ist gut.': ('_schreiben_n_rel', 'schreiben'),
    'Das Essen ist gut.': ('_essen_n_rel', 'essen'),
    'Das Können ist gut.': ('_können_n_rel', 'können'),
    'Das Sein ist gut.': ('_sein_n_existence_rel', None),
    'Das Vermögen ist gut.': ('_vermögen_n_rel', None),
    'Er besitzt ein Schreiben.': ('_schreiben_n_rel', None),
    'Das Buch des Mannes ist gut.': ('poss_rel', None),
    'Er muss das Buch mitliefern.': ('_mit+liefern_v_n-a-haben_rel', None),
    'Er muss das Glas leeren.': ('_leeren_v_n-a-haben_rel', None),
    'Er muss feiern.': ('_feiern_v_n-haben_rel', None),
}
# Names and circumstantial PPs are independent. Reject the offending analysis.
EXCLUDE = {
    'Das lange Schlafen des Kindes durch den Mann ist gut.': '_durch_p_sel_rel',
    'Das Mitlieferen ist gut.': 'nominalization_rel',
    'Das Sichschlafen ist gut.': 'nominalization_rel',
    'Das Warten auf dem Bus ist gut.': '_auf_p_sel_rel',
    'Das Schlafen des Kindes durch die Frau ist gut.': '_durch_p_sel_rel',
    'Das Schlafen durch den Mann ist gut.': '_durch_p_sel_rel',
}
NEGATIVE = [
    'Er nimmt die Wahl teil.', 'Das teilnehmen ist gut.',
    'Das Gelesen ist gut.', 'Das Gegessen ist gut.', 'Die Lesens sind gut.',
    'Das feststellen ist gut.', 'Das zeitungslesen ist gut.',
    'Das Feieren ist gut.', 'Das Aufstehens ist gut.', 'Das Schlafen den Mann ist gut.',
    'Das Lesen des Buches durch dem Mann ist gut.', 'Er muss das Buch mitlieferen.',
    'Er muss feieren.',
]
DOUBLE = 'Das Lesen des Buches durch den Mann durch die Frau ist gut.'
SENTENCES = [*READING, *FORMS, *LEXICAL, *EXCLUDE, *NEGATIVE, DOUBLE]


def check(rows):
    for text, rs in zip(SENTENCES, rows):
        if text in NEGATIVE and rs:
            yield f'{text} Unexpected parse.'
        if text in EXCLUDE and any(EXCLUDE[text] in r for r in rs):
            yield f'{text} Unexpected {EXCLUDE[text]}.'
        if text in READING:
            verb, roles, marker = READING[text]
            if not any(marker in r and event_link(r, verb.split('_v_')[0][1:].replace('+', ''))
                       and all(linked(r, verb, slot, noun) for slot, noun in roles.items())
                       for r in rs):
                yield f'{text} Missing {marker} or incorrect argument structure.'
        if text in FORMS and not any(event_link(r, FORMS[text]) for r in rs):
            yield f'{text} Missing event.'
        if text in LEXICAL:
            sense, lemma = LEXICAL[text]
            if not any(sense in r and 'nominalization_rel' not in r for r in rs):
                yield f'{text} Missing lexical sense.'
            if lemma and not any(event_link(r, lemma) for r in rs):
                yield f'{text} Missing productive sense.'
        if text in ('Das Feststellen ist gut.', 'Teilnehmen kann jeder.') and any('compound_rel' in r for r in rs):
            yield f'{text} Split off the particle as a noun.'
        if text == 'Das Zeitungslesen ist gut.' and not any(
                'compound_rel' in r and '_zeitung_n_rel' in r and event_link(r, 'lesen') for r in rs):
            yield f'{text} Lost genuine compound.'
        for r in rs:
            mrs = r.partition(' ; ')[0]
            if mrs.count('_durch_p_sel_rel') > 1 or (
                    ' inf-subject-genitive ' in r and '_durch_p_sel_rel' in mrs):
                yield f'{text} Agent bound twice.'
            if ' inf-genitive-agent ' in r and ' inf-object-genitive ' not in r:
                yield f'{text} Agent without an object genitive.'
