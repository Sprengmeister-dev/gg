"""Calendar and support-verb selection in subject, adjunct and passive contexts."""
from questions import linked

MONTHS = dict(zip('Januar Februar März April Mai Juni Juli August September Oktober November Dezember'.split(),
                  'Jan Feb Mar Apr May Jun Jul Aug Sep Oct Nov Dec'.split()))
DATES = {f'Er kommt im {name}.': f'CARG: "{tag}"' for name, tag in MONTHS.items()}
for season in ('Frühling', 'Sommer', 'Herbst', 'Winter'):
    DATES[f'Er kommt im {season}.'] = f'_{season.lower()}_n_rel'
FRAMES = {
    'Er kommt gegen Mittag.': ('_gegen_p_temp_rel', 'ARG2', '_Mittag_n_rel'),
    'Er kommt bis Mittag.': ('_bis_p_temp_rel', 'ARG2', '_Mittag_n_rel'),
    'Er kommt gegen Mitternacht.': ('_gegen_p_temp_rel', 'ARG2', '_mitternacht_n_rel'),
    'Er kommt bis Jahresende.': ('_bis_p_temp_rel', 'ARG2', '_jahresende_n_rel'),
    'Er kommt gegen Abend.': ('_gegen_p_temp_rel', 'ARG2', '_Abend_n_rel'),
    'Er kommt auf Nachfrage.': ('_auf_p_request_rel', 'ARG2', '_nachfrage_n_rel'),
    'Er kommt auf ausdrückliche Nachfrage.': ('_auf_p_request_rel', 'ARG2', '_nachfrage_n_rel'),
    'Er kommt auf eigene Initiative.': ('_auf_p_request_rel', 'ARG2', '_initiative_n_rel'),
    'Er arbeitet auf Dauer.': ('_auf_p_temp_rel', 'ARG2', '_dauer_n_rel'),
    'Er kam vor Ablauf der Frist.': ('_vor_p_time_rel', 'ARG2', '_ablauf_n_rel'),
    'Er kommt zu Wort.': ('_kommen_v_n-speech-zu-sein_rel', 'ARG2', '_wort_n_rel'),
    'Er hat sich zu Wort gemeldet.': ('_melden_v_n-speech-zu-refl-haben_rel', 'ARG2', '_wort_n_rel'),
    'Er nimmt die Maschine außer Betrieb.': ('_nehmen_v_n-a-deactivation-haben_rel', 'ARG3', '_betrieb_n_rel'),
    'Er hat den Motor in Betrieb genommen.': ('_nehmen_v_n-a-activation-haben_rel', 'ARG3', '_betrieb_n_rel'),
    'Die defekte Heizungsanlage wurde außer Betrieb genommen.':
        ('_nehmen_v_n-a-deactivation-haben_rel', 'ARG3', '_betrieb_n_rel'),
    'Die Maschine geht in Betrieb.': ('_gehen_v_n-activation-sein_rel', 'ARG2', '_betrieb_n_rel'),
    'Er setzt die Maschine außer Betrieb.': ('_setzen_v_n-a-deactivation-haben_rel', 'ARG3', '_betrieb_n_rel'),
    'Die Maschine geht außer Betrieb.': ('_gehen_v_n-deactivation-sein_rel', 'ARG2', '_betrieb_n_rel'),
    'Die Maschinen gingen außer Betrieb.': ('_gehen_v_n-deactivation-sein_rel', 'ARG2', '_betrieb_n_rel'),
    'Die Maschine ist außer Betrieb gegangen.': ('_gehen_v_n-deactivation-sein_rel', 'ARG2', '_betrieb_n_rel'),
    'Die Maschine ist in Betrieb.': ('_in_p_state_rel', 'ARG2', '_betrieb_n_rel'),
    'Die Maschine ist außer Betrieb.': ('_außer_p_state_rel', 'ARG2', '_betrieb_n_rel'),
    'Die Frau ist in Gefahr.': ('_in_p_state_rel', 'ARG2', '_gefahr_n_rel'),
    'Er bringt die Frau in Gefahr.': ('_bringen_v_n-a-danger-haben_rel', 'ARG3', '_gefahr_n_rel'),
    'Sie gerät in Gefahr.': ('_geraten_v_n-danger-sein_rel', 'ARG2', '_gefahr_n_rel'),
}
CONTROLS = [
    'Die Winter sind kalt.', 'Das Ende des Winters ist kalt.', 'Der März ist kalt.',
    'Das Ende des Märzes ist kalt.', 'Anfang März kommt er.', 'Er kommt Ende März.',
    'Er kommt Ende der Woche.', 'Er kommt Mitte März.', 'Er kommt bis Ende März.',
    'Sie melden sich zu Wort.', 'Er meldete sich zu Wort.', 'Sie lässt ihn zu Wort kommen.',
    'Im März kommt er.', 'Im März 2023 kommt er.', 'Die Maschinen sind in Betrieb.',
    'Er kommt bis Monatsende.', 'Er kommt gegen Morgen.', 'Er kommt gegen Jahresende.',
    'Er kommt bis Mitternacht.', 'Er kommt bis Jahresanfang.', 'Er kommt bis Wochenbeginn.',
    'Der Film geht zu Ende.', 'Der Film ist zu Ende.', 'Er kommt am Mittag.',
]
INVALID = [
    'Die Winter ist kalt.', 'Die März ist kalt.', 'Das März ist kalt.',
    'Er kommt auf ausdrücklicher Nachfrage.', 'Er kommt auf eigener Initiative.',
    'Er bringt dem Mann in Gefahr.', 'Er nimmt der Maschine in Betrieb.',
    'Die Maschinen ist in Betrieb.', 'Er meldet ihn zu Wort.', 'Er meldet zu Wort.',
    'Er läuft bis Haus.', 'Er kommt bis Mitte.', 'Er kommt bis Anfang.',
]
SENTENCES = [*DATES, *FRAMES, *CONTROLS, *INVALID]


def check(rows):
    for text, readings in zip(SENTENCES, rows):
        if bool(readings) != (text not in INVALID):
            yield f'{text} Unexpected acceptability.'
        if text in FRAMES and not any(linked(r, *FRAMES[text]) for r in readings):
            yield f'{text} Missing PP argument.'
        if text in DATES and not any(DATES[text] in r and linked(
                r, '_in_p_loc_rel', 'ARG2', 'mofy_rel' if DATES[text].startswith('CARG') else DATES[text])
                for r in readings):
            yield f'{text} Missing calendar interpretation.'
