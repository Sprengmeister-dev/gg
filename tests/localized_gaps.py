"""Regression cases for the chart-localized nominal and PP gaps."""
from pnc import quantified
from questions import linked
from infinitives import event_link


# The lexical analysis must bear the new relation. A generic name is not enough.
WORDS = {
    'Er ist ein Nachkomme.': '_nachkomme_n_rel',
    'Ein großes Lob ist gut.': '_lob_n_rel',
    'Die Mitfahrt ist gut.': '_mitfahrt_n_rel',
    'Der Einbau ist gut.': '_einbau_n_rel',
    'Das Aussehen ist gut.': '_aussehen_n_rel',
    'Das Können ist wichtig.': '_können_n_rel',
    'Er muss schmunzeln.': '_schmunzeln_v_n-haben_rel',
    'Er schmunzelt.': '_schmunzeln_v_n-haben_rel',
    'Der Apfel-Kuchen ist gut.': 'compound_rel',
    'Die Online-Zeit der Nutzer ist gut.': 'compound_rel',
    'Die CPU ist neu.': '_cpu_n_rel',
    'Die CPUs sind neu.': '_cpu_n_rel',
    'Die NASA ist gut.': 'CARG: "NASA"',
    'Er wohnt in Erlangen.': 'CARG: "Erlangen"',
    'Er kennt Mac OS.': 'CARG: "Mac OS"',
    'Er kennt Mac OS X.': 'CARG: "Mac OS"',
    'Die TU ist gut.': 'CARG: "TU"',
    'Er arbeitet zu Hause.': '_zuhause_a_rel',
    'Sie ist zu Hause.': '_zuhause_a_rel',
    'Er ist zuhause.': '_zuhause_a_rel',
    'Er arbeitet in erster Linie.': '_in+erster+linie_a_rel',
    'Er zahlt eine Summe in Höhe von zehn Euro.': '_in+höhe+von_p_rel',
    'Er arbeitet nach Beginn.': '_nach_p_rel',
    'Er arbeitet in der Zukunft.': '_zukunft_n_rel',
}
for form, stem in (
    ('Fällen','fall'),('Bällen','ball'),('Spielen','spiel'),('Zielen','ziel'),
    ('Gärten','garten'),('Lehrern','lehrer'),('Müttern','mutter'),('Brüdern','bruder'),
    ('Töchtern','tochter'),('Titeln','titel'),('Kindern','kind'),('Büchern','buch'),
    ('Mädchen','mädchen'),('Vätern','vater')):
    WORDS[f'Er arbeitet mit den {form}.'] = f'_{stem}_n_rel'

EVENTS = ('Ausspionieren', 'Programmieren', 'Einwählen', 'Eingreifen', 'Anbieten',
          'Bieten', 'Aufgeben', 'Erleben', 'Eingehen', 'Wohlfühlen', 'Schmunzeln',
          'Anlegen', 'Ziehen')
for event in EVENTS:
    WORDS[f'Er hat Zeit zum {event}.'] = event.lower()

BARE = {
    'Er arbeitet in Zukunft.': ('in_p_time','zukunft'),
    'In naher Zukunft arbeitet er.': ('in_p_time','zukunft'),
    'Ich glaube, dass er in Zukunft arbeitet.': ('in_p_time','zukunft'),
    'Er arbeitet zu Beginn der Woche.': ('zu_p_time','beginn'),
    'Er arbeitet zu Anfang.': ('zu_p_time','anfang'),
    'Er arbeitet vor Ende der Woche.': ('vor_p_time','ende'),
    'Er arbeitet seit Beginn der Woche.': ('seit_p_time','beginn'),
    'Er arbeitet bei Beginn der Sitzung.': ('bei_p_time','beginn'),
    'Er arbeitet vor Publikum.': ('vor_p_audience','publikum'),
    'Er arbeitet auf Knopfdruck.': ('auf_p_trigger','knopfdruck'),
    'Er arbeitet unter Berücksichtigung der Regeln.': ('unter_p_means','berücksichtigung'),
    'Er arbeitet auf internationaler Ebene.': ('auf_p_domain','ebene'),
    'Er arbeitet auf freier Strecke.': ('auf_p_loc','strecke'),
    'Er arbeitet in angenehmer Umgebung.': ('in_p_circumstance','umgebung'),
    'Er arbeitet in vollem Umfang.': ('in_p_extent','umfang'),
}

BAD = [
    'Er arbeitet mit den Fälle.', 'Er arbeitet mit den Lehreren.',
    'Er arbeitet mit den Spieln.', 'Er arbeitet mit den Mütteren.',
    'Er arbeitet mit den Fällenen.', 'Er arbeitet mit den Lehrer.',
    'Er arbeitet zu hause.', 'Er arbeitet in erster Linien.',
    'Er arbeitet in Höhe von einen Euro.', 'Er arbeitet in Höhe.',
    'Er arbeitet in nahen Zukunft.', 'Er arbeitet zu Publikum.',
    'Er arbeitet in Umfang.', 'Er arbeitet in Umgebung.', 'Er arbeitet auf Ebene.',
    'Er arbeitet auf internationalem Ebene.', 'Er arbeitet unter Berücksichtigung.',
    'Er arbeitet auf Knopf.', 'Er arbeitet in Tisch.',
    'Das Programmieren sind gut.', 'Das programmieren ist gut.',
    'Der Programmieren ist gut.', 'Das Programmierens ist gut.',
    'Die Cpu ist neu.', 'Die Cpus sind neu.', 'Das CPU ist neu.',
]
# The dimensional restriction targets the measure construction, not the
# independent locative noun or a different, legitimate reading of the string.
CUSTODY = ('Gefängnis Arrest Haft Knast Hausarrest Jugendarrest Stubenarrest '
           'Zuchthaus Jugendhaft Einzelhaft Strafhaft Beugehaft Ordnungshaft '
           'Auslieferungshaft Abschiebehaft Ersatzfreiheitsstrafe Freiheitsstrafe '
           'Haftstrafe Jugendstrafe Untersuchungshaft Gewahrsam Polizeigewahrsam').split()
UNITS = [('Jahren','jahr'),('Monaten','monat'),('Wochen','woche'),
         ('Tagen','tag'),('Stunden','stunde')]
MEASURE = {}
for i,noun in enumerate(CUSTODY):
    unit, stem = UNITS[i%len(UNITS)]
    key = f'_{noun.lower()}_n_custody_rel'
    MEASURE[f'Er spricht von drei {unit} {noun}.'] = (key, f'_{stem}_n_rel')
    # Fronting ensures one constituent. With 'spricht von ...' ACE can
    # also license an independent direct object following the PP.
    BAD.append(f'Nach drei Litern {noun} schläft er.')
WORDS.update({'Er ist im Gefängnis.':'_gefängnis_n_rel',
              'Er ist im Knast.':'_knast_n_rel',
              'Er spricht von drei Jahren Arbeit.':'_arbeit_n_rel',
              'Er arbeitet seit drei Jahren.':'_jahr_n_rel'})
MEASURE.update({
    'Er bekam zwei Jahre Knast.': ('_knast_n_custody_rel','_jahr_n_rel'),
    'Er bekam 3 Monate Haft.': ('_haft_n_custody_rel','_monat_n_rel'),
    'Er bekam ein Jahr Haft.': ('_haft_n_custody_rel','_jahr_n_rel'),
    'Er bekam mehrere Wochen Arrest.': ('_arrest_n_custody_rel','_woche_n_rel'),
    'Er bekam drei Jahre Knast.': ('_knast_n_custody_rel','_jahr_n_rel'),
    'Er bekam zwei Wochen Arrest.': ('_arrest_n_custody_rel','_woche_n_rel'),
    'Er bekam einen Monat Haft.': ('_haft_n_custody_rel','_monat_n_rel'),
    'Er hat drei Jahre Gefängnis bekommen.': ('_gefängnis_n_custody_rel','_jahr_n_rel'),
    'Nach drei Monaten Gewahrsam schläft er.': ('_gewahrsam_n_custody_rel','_monat_n_rel'),
    'Nach drei Wochen Einzelhaft schläft er.': ('_einzelhaft_n_custody_rel','_woche_n_rel'),
})
OTHER = [f'Er spricht von drei Litern {word}.' for word in CUSTODY]
SUPPORT = {}
for key, role, head, texts in (
    ('stellen_v_n-a-d-billing-haben','ARG3','rechnung',[
        'Er stellt ihm die Kosten in Rechnung.', 'Er stellt dem Kunden die Kosten in Rechnung.',
        'Dem Kunden stellt er die Kosten in Rechnung.',
        'Die Kosten stellt er dem Kunden in Rechnung.',
        'Er stellt die Kosten dem Kunden in Rechnung.',
        'Er hat dem Kunden die Kosten in Rechnung gestellt.',
        'Die Kosten werden dem Kunden in Rechnung gestellt.',
        'Ich glaube, dass er dem Kunden die Kosten in Rechnung stellt.']),
    ('bleiben_v_n-d-memory-sein','ARG3','erinnerung',[
        'Er bleibt uns in Erinnerung.', 'Er bleibt dem Kunden in Erinnerung.',
        'Er ist ihr in Erinnerung geblieben.']),
    ('stellen_v_n-a-billing-haben','ARG3','rechnung',[
        'Er stellt die Kosten in Rechnung.', 'Er hat die Kosten in Rechnung gestellt.',
        'Die Kosten werden in Rechnung gestellt.',
        'Ich glaube, dass er die Kosten in Rechnung stellt.']),
    ('stellen_v_n-a-penalty-haben','ARG3','strafe',['Er stellt die Tat unter Strafe.']),
    ('nehmen_v_n-a-acceptance-haben','ARG3','kauf',[
        'Er nimmt das in Kauf.', 'Er hat das in Kauf genommen.', 'In Kauf nimmt er das.']),
    ('werfen_v_n-a-overboard-haben','ARG3','bord',[
        'Er wirft das über Bord.', 'Er hat das über Bord geworfen.']),
    ('gehen_v_n-overboard-sein','ARG2','bord',['Er geht über Bord.']),
    ('gehen_v_n-heel-sein','ARG2','fuß',['Er geht bei Fuß.', 'Er ist bei Fuß gegangen.']),
    ('gehen_v_n-completion-sein','ARG2','ende',['Der Film geht zu Ende.']),
    ('kommen_v_n-conflict-sein','ARG2','konflikt',['Er kommt mit ihm in Konflikt.']),
    ('bleiben_v_n-memory-sein','ARG2','erinnerung',[
        'Er bleibt in Erinnerung.', 'Er bleibt in guter Erinnerung.']),
    ('essen_v_n-meal-haben','ARG2','Abend',['Er isst zu Abend.', 'Er hat zu Abend gegessen.']),
    ('essen_v_n-meal-haben','ARG2','Morgen',['Er isst zu Morgen.', 'Er hat zu Morgen gegessen.']),
    ('essen_v_n-meal-haben','ARG2','Mittag',['Er isst zu Mittag.']),
    ('in_p_state','ARG2','behandlung',['Er ist in Behandlung.', 'Er ist in ärztlicher Behandlung.']),
    ('zu_p_result','ARG2','ende',['Der Film ist zu Ende.']),
):
    for sentence in texts:
        SUPPORT[sentence] = ('_'+key+'_rel', role, '_'+head+'_n_rel')
BAD.extend(['Er arbeitet '+pp+'.' for pp in
            ('in Rechnung','in Kauf','bei Fuß','über Bord','unter Strafe')])
BAD.extend(['Er stellt das in Kauf.', 'Er nimmt das in Rechnung.', 'Er wirft das unter Strafe.',
            'Er stellt ihn die Kosten in Rechnung.', 'Er stellt ihm die Kosten unter Strafe.',
            'Er nimmt ihm die Kosten in Kauf.', 'Er bleibt ihn in Erinnerung.',
            'Er geht bei gutem Fuß.', 'Er stellt das in falsche Rechnung.',
            'Er isst zu Vormittag.', 'Er isst zu Nachmittag.', 'Er kennt of.'])
WORDS.update({'Er kennt World of Warcraft.':'CARG: "World of Warcraft"',
              'Er kennt die University of Florida.':'CARG: "University of Florida"',
              'Er kennt Heise Online.':'CARG: "Heise Online"',
              'Er kennt den Master of Arts.':'CARG: "Master of Arts"'})

SENTENCES = [*SUPPORT,*WORDS,*BARE,*BAD,*MEASURE,*OTHER]
assert len(SENTENCES)==len(set(SENTENCES))


def check(rows):
    for text, readings in zip(SENTENCES, rows):
        if text in BAD:
            if readings:
                yield f'{text} Unexpected acceptance.'
        elif text in OTHER:
            if any('_custody_rel' in r for r in readings):
                yield f'{text} Non-temporal measure selected a duration reading.'
        elif text in SUPPORT:
            key, role, noun = SUPPORT[text]
            if not any(linked(r,key,role,noun) and quantified(r,noun) for r in readings):
                yield f'{text} Missing selected nominal argument.'
            if 'zu Morgen' in text and any('_zu_p_rel' in r or 'empty-det-pl ' in r for r in readings):
                yield f'{text} Spurious directional or plural reading.'
            if 'Kunden' in text:
                dative = 'ARG4' if 'billing' in key else 'ARG2'
                if not any(linked(r,key,dative,'_kunde_n_rel') and
                           ('billing' not in key or linked(r,key,'ARG2','_kosten_n-n_rel'))
                           for r in readings):
                    yield f'{text} Wrong dative or theme.'
            if any('_haben_v_n-a-haben_rel' in r for r in readings):
                yield f'{text} Unexpected possessive reading.'
        elif text in MEASURE:
            key, unit = MEASURE[text]
            if text in ('Er bekam zwei Jahre Knast.', 'Er bekam 3 Monate Haft.') and len(readings)!=1:
                yield f'{text} Competing detached numeral.'
            if any(':00"' in r and key in r for r in readings):
                yield f'{text} Unexpected clock time.'
            if not any(linked(r,'unspec_mod_rel','ARG1',key) and
                       linked(r,'unspec_mod_rel','ARG2',unit) for r in readings):
                yield f'{text} Missing duration semantics.'
        elif text in WORDS:
            if text.startswith('Er ist im ') and any('_custody_rel' in r for r in readings):
                yield f'{text} Duration leaked into location.'
            if text.startswith('Er hat Zeit zum '):
                if not any(event_link(r, WORDS[text]) for r in readings):
                    yield f'{text} Missing event nominalization.'
            elif not any(WORDS[text] in r for r in readings):
                yield f'{text} Missing {WORDS[text]}.'
            if text in ('Er kennt Mac OS X.', 'Er arbeitet nach Beginn.') and len(readings)!=1:
                yield f'{text} Expected one reading.'
        else:
            prep, stem = BARE[text]
            noun = f'_{stem}_n_rel'
            if not any(linked(r, f'_{prep}_rel', 'ARG2', noun) and quantified(r,noun)
                       for r in readings):
                yield f'{text} Missing PP attachment or nominal quantifier.'
