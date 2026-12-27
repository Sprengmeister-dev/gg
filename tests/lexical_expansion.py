"""Check licensed signs, not just homonyms or a possible name analysis."""
POSITIVE = {
    '17.45 Uhr hatte ich bestellt.': ('clock-reading-lex','CARG: "17.45"'),
    'Um 17.45 Uhr schläft er.': ('clock-reading-lex','CARG: "17.45"'),
    'Er kommt um 09.05 Uhr.': ('clock-reading-lex','CARG: "09.05"'),
    'Er kommt um 23.59 Uhr.': ('clock-reading-lex','CARG: "23.59"'),
    'Das E-Auto ist neu.': ('nx-hyphen_infl_rule','_e-auto_n_rel'),
    'Die USB-Sticks sind neu.': ('nx-hyphen_infl_rule','_usb-stick_n_rel'),
    'Die höhere Mauer ist neu.': ('_hoch_a_rel','comp_rel'),
    'Die kürzeste Straße ist neu.': ('_kurz_a_rel','super_rel'),
    'Die neueste Version ist gut.': ('_neu_a_rel','super_rel'),
    'Die frühe Version ist neu.': ('_früh-w','adj-non-prd-le'),
    'Die Wirtschaft boomt.': ('_boomen_v_n-haben_rel',),
    'Die Polizei hört den Mann ab.': ('_ab+hören-w','_ab_x_sel_rel'),
    'Er hat den Mann abgewiesen.': ('_ab+weisen-w','perfective-non-fin-lrule'),
    'Er hat das Buch zurückgegeben.': ('_zurück+geben_v_n-a-haben_rel','perfective-non-fin-lrule'),
    'Er hat weitergearbeitet.': ('_weiter+arbeiten-w',),
    'Das kann lange dauern.': ('_dauern_v_n-haben_rel',),
    'Er hat mir den Text übermittelt.': ('_übermitteln_v_n-a-d-haben_rel',),
    'Das Gerät ist marktreif.': ('_marktreif_a_rel',),
    'Die algorithmische Lösung ist neu.': ('_algorithmisch_a_rel',),
    'Er schläft verständlicherweise.': ('_verständlicherweise_a_rel',),
    'Das Kind ist beschwerdefrei.': ('_beschwerdefrei_a_rel',),
    'Er hat 0 Kinder.': ('generic_number','CARG: "0"'),
    'Er kommt um 19:44 Uhr.': ('clock-reading-lex','CARG: "19:44"'),
    'Er kommt um 09:04.': ('clock-reading-lex','CARG: "09:04"'),
    'Der x86-Prozessor ist neu.': ('_x86_a_rel','_prozessor_n_rel'),
    'Die 0700-Nummer ist neu.': ('_0700_a_rel','_nummer_n_rel'),
}
UNIQUE = ['Der Mann saß im Garten.', 'Der Mann sass im Garten.',
          'Er besaß das Haus.', 'Er besass das Haus.']
NEGATIVE = ['Er kommt um 24.05 Uhr.', 'Er kommt um 9.60 Uhr.',
            'Er kommt um 29:75 Uhr.', 'Er kommt um Hans Uhr.',
            'Er kommt um 19:78 Uhr.', 'Er schläft verständicherweise.']
SENTENCES = [*POSITIVE,*UNIQUE,*NEGATIVE]


def check(rows):
    for text, readings in zip(SENTENCES,rows):
        if text in NEGATIVE:
            if readings:
                yield f'{text} Unexpected analysis.'
        elif text in UNIQUE:
            if len(readings)!=1:
                yield f'{text} Expected one reading, found {len(readings)}.'
        elif not any(all(marker in row for marker in POSITIVE[text]) for row in readings):
            yield f'{text} Missing {POSITIVE[text]}.'
