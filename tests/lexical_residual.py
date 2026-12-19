"""Exercise typed entries, inflection and selection beyond the development examples."""
from questions import linked

POSITIVE = {
    'Die 17-jährige Frau schläft.': ('duration-adj-lex', '_17-jährig_a_rel'),
    'Die 17-jährigen Frauen schlafen.': ('duration-adj-lex', '_17-jährig_a_rel'),
    'Ein 40-jähriger Mann schläft.': ('_40-jährig_a_rel',),
    'Der Mann hat ein 17-jähriges Kind.': ('_17-jährig_a_rel',),
    'Die 125jährige Frau schläft.': ('_125-jährig_a_rel',),
    'Die 12-monatige Katze schläft.': ('_12-monatig_a_rel',),
    'Die 3-wöchige Reise ist teuer.': ('_3-wöchig_a_rel',),
    'Eine 20-prozentige Lösung ist neu.': ('_20-prozentig_a_rel',),
    'Der 91. Mann schläft.': ('generic_ordinal',),
    'Der 32-Bit-Prozessor ist neu.': ('_32-Bit_a_rel', '_prozessor_n_rel'),
    'Das 2-Euro-Stück ist neu.': ('_2-Euro_a_rel', '_stück_n_rel'),
    'Der 3,5-Zoll-Monitor ist neu.': ('_3,5-Zoll_a_rel', '_monitor_n_rel'),
    'Die Ausgabe 3/97 ist neu.': ('CARG: "3/97"',),
    'Das Jahr 2001/2002 ist gut.': ('CARG: "2001/2002"',),
    'Er hat 100 €.': ('_euro_n_currency_rel', 'CARG: "100"'),
    'Er hat 250g.': ('_gramm_n_rel', 'CARG: "250"'),
    'Er hat 2 kg.': ('_kilogramm_n_rel', 'CARG: "2"'),
    'Er läuft 5 km.': ('_kilometer_n_rel',),
    'Die wedelnde Katze schläft.': ('_wedeln_v_n-haben_rel', 'participle-bse-rule'),
    'Die dudelnde Frau schläft.': ('_dudeln_v_n-haben_rel', 'participle-bse-rule'),
    'Der gebissene Mann schläft.': ('_beißen_v_n-a-haben_rel',),
    'Der angelaufene Film ist gut.': ('_an+laufen_v_n-sein_rel',),
    'Er hat den Boden abgeschliffen.': ('_ab+schleifen_v_n-a-haben_rel',),
    'Er hat die Software designt.': ('_designen_v_n-a-haben_rel',),
    'Der designte Tisch ist neu.': ('_designen_v_n-a-haben_rel',),
    'Der Mann wurde belauscht.': ('_belauschen_v_n-a-haben_rel',),
    'Er hat den Mann belauscht.': ('_belauschen_v_n-a-haben_rel',),
    'Er hat sich vorgekämpft.': ('_vor+kämpfen_v_n-refl-haben_rel',),
    'Er hat sich die Geschichte zusammengereimt.': ('_zusammen+reimen_v_n-a-drefl-haben_rel',),
    'Die Frau ist vorbeigeschlichen.': ('_vorbei+schleichen_v_n-sein_rel',),
    'Er mutmaßt, dass der Mann schläft.': ('_mutmaßen_v_n-h-haben_rel',),
    'Die Mikroroboter schlafen.': ('_mikroroboter_n_rel',),
    'Die Einkäuferinnen schlafen.': ('_einkäuferin_n_rel',),
    'Die Vorabinformationen sind neu.': ('_vorabinformation_n_rel',),
    'Die Ärzte-Homepages sind neu.': ('_ärzte-homepage_n_rel',),
    'Herr Dr. Sieben schläft.': ('_doktor_a_rel', 'CARG: "Sieben"'),
    'Frau Dr. Sieben schläft.': ('_frau_doktor_a_rel', 'CARG: "Sieben"'),
    'Sieben Kinder schlafen.': ('card_rel', 'CARG: "7"', '_kind_n_rel'),
    'Macworld Expo :': ('CARG: "Macworld Expo"',),
    'MacWorld Expo :': ('CARG: "Macworld Expo"',),
    'Die Schmerzen kehren wieder.': ('_wieder+kehren_v_n-sein_rel',),
    'Der wiederkehrende Mann schläft.': ('_wieder+kehren_v_n-sein_rel',),
    'Das ist tipptopp.': ('_tipptopp_a_rel',),
    'Das ist perfekt.': ('_perfekt_a_rel',),
    'Er schläft des Öfteren.': ('_öfters_a_rel',),
    'Dr. Peter schläft.': ('_doktor_a_rel', 'CARG: "Peter"'),
    'St. Peter schläft.': ('_sankt_a_rel', 'CARG: "Peter"'),
    "Er liest c't.": ("CARG: \"c't\"",),
    'T-Online ist neu.': ('CARG: "T-Online"',),
    "Er gibt's zu.": ('_zu+geben_v_n-a-haben_rel', '_pron_n_ppro_rel'),
    "Ich fand 's gut.": ('_finden_v_n-a-haben_rel',),
    'Er schläft...': ('punct_ellipsis_orule',),
    'Er schläft :-).': ('punct_emoticon_orule',),
    'Er schläft ;-)': ('punct_emoticon_orule',),
}
NEGATIVE = [
    'Die 17-jährigen Frau schläft.', 'Die 17-jährige Frauen schlafen.',
    'Die 17-jährigen Frauen schläft.', 'Der 53jähriger Mann schläft.',
    'Der 17-jährig Mann schläft.', 'Die 17-glörpsige Frau schläft.',
    'Die ziffernadjektive Frau schläft.', 'Die würkliche Frau schläft.',
    'Das ist würklich gut.', 'Das ist professionel.', 'Das ist häftig.',
    'Er hat die Firma lahmegelegt.', 'Er hat die Software gedesignt.',
    'Er hat dem Mann belauscht.', 'Er hat den Mann vorgekämpft.',
    'Er schiebt den Mann den Brief unter.', 'Er schiebt dem Mann dem Kind unter.',
    'Er schiebt der Frau unter.', 'Er hat den Mann das Buch untergeschoben.',
    'Er hat die Geschichte zusammengereimt.', 'Er schläft des öfteren.',
    'Das ist tiptop.', 'Die Dr. Frau schläft.', 'Die St. Frau schläft.',
    'Er schläft....', 'Er schläft :-)).', 'Er schläft :-) und sie liest.',
]
# The existing medial name guess can independently cover a capitalised noun.
# Reject the wrong inflection of the target lemma even in that setting.
FORBIDDEN = {
    'Die Mikroroböter schlafen.': '_mikroroboter_n_rel',
    'Die Einkäuferinen schlafen.': '_einkäuferin_n_rel',
    'Er schiebt den Brief unter.': '_unter+schieben_v_n-a-d-haben_rel',
    'Er liegt 2/10 zurück.': 'CARG: "2/10"',
}
ROLES = {
    **{s: ('unter+schieben', 'brief') for s in [
        'Er schiebt der Frau den Brief unter.', 'Er schiebt den Brief der Frau unter.',
        'Der Frau schiebt er den Brief unter.', 'Den Brief schiebt er der Frau unter.',
        'Er hat der Frau den Brief untergeschoben.',
        'Ich weiß, dass er der Frau den Brief unterschiebt.',
    ]},
    'Er verlangt der Frau den Brief ab.': ('ab+verlangen', 'brief'),
    'Er schlägt der Frau den Plan vor.': ('vor+schlagen', 'plan'),
    'Er schlägt den Plan der Frau vor.': ('vor+schlagen', 'plan'),
}
UNIQUE = {'Herr Dr. Sieben schläft.', 'Frau Dr. Sieben schläft.',
          'Sieben Kinder schlafen.', 'Die 17-jährige Frau schläft.', 'Die 17-jährigen Frauen schlafen.',
          'Er hat den Mann belauscht.', 'Er schiebt der Frau den Brief unter.',
          'Er schlägt der Frau den Plan vor.', 'Er verlangt der Frau den Brief ab.'}
SENTENCES = [*POSITIVE, *NEGATIVE, *FORBIDDEN, *ROLES]


def check(rows):
    for text, readings in zip(SENTENCES, rows):
        if text in UNIQUE and len(readings) != 1:
            yield f'{text} Expected exactly one reading, got {len(readings)}.'
        if text in NEGATIVE and readings:
            yield f'{text} Unexpected analysis.'
        if text in POSITIVE and not any(all(m in r for m in POSITIVE[text]) for r in readings):
            yield f'{text} Missing {POSITIVE[text]}.'
        if text in FORBIDDEN and any(FORBIDDEN[text] in r for r in readings):
            yield f'{text} Unexpected {FORBIDDEN[text]}.'
        if text in ROLES:
            verb, theme = ROLES[text]
            pred = f'_{verb}_v_n-a-d-haben_rel'
            selected = [r for r in readings if pred in r]
            if not selected or not all(linked(r, pred, 'ARG2', f'_{theme}_n_rel') and
                                       linked(r, pred, 'ARG3', '_frau_n_rel') for r in selected):
                yield f'{text} Missing or reversed theme and dative.'
