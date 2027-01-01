"""Alternations within paradigms, lexical ambiguity and PP government."""
EXPECTED = {
    'Er braucht Nothilfe.': ('_nothilfe_n_rel',),
    'Er nimmt Safran.': ('_safran-wd408666405_n_rel',),
    'Er braucht Pfeffer.': ('_pfeffer_n_rel',),
    'Er braucht Salz.': ('_salz_n_rel',),
    'Er nimmt Kreuzkümmel.': ('_kreuzkümmel-w005e5eafc9_n_rel',),
    'Sie kauft Paprikapulver.': ('_paprikapulver_n_rel',),
    'Er kritisiert schlechtes Verhalten.': ('_verhalten_n_rel',),
    'Er fehlt wegen unsportlichen Verhaltens.': ('_verhalten_n_rel',),
    'Er verzichtet auf Feuerwerk.': ('_feuerwerk_n_rel',),
    'Er kritisiert moderne Kriegsführung.': ('_kriegsführung_n_rel',),
    'Das Geld fehlt für Straßenbau.': ('_strassenbau_n_rel',),
    'Ein digitaler Euro ist teuer.': ('_euro_n_currency_system_rel',),
    'Der Dollar ist stark.': ('_dollar_n_currency_system_rel',),
    'Er geht über dutzende Meter.': ('_dutzende_q_rel',),
    'Das Team spielt gut.': ('_team_n_rel', 'NUM: sg'),
    'Die Teams spielen gut.': ('_team_n_rel', 'NUM: pl'),
    'Er hilft dem Team.': ('_team_n_rel',),
    'Die Arbeit des Teams ist gut.': ('_team_n_rel',),
    'Das Forschungsteam schläft.': ('_forschungsteam_n_rel',),
    'Die Forschungsteams schlafen.': ('_forschungsteam_n_rel',),
    'Die Abwärtstrends sind klar.': ('_abwärtstrend_n_rel',),
    'Die Trends sind klar.': ('_trend_n_rel',),
    'Das Funktionsprinzip ist klar.': ('_funktionsprinzip_n_rel',),
    'Die Funktionsprinzipien sind klar.': ('_funktionsprinzip_n_rel',),
    'Die Grundprinzipien sind klar.': ('_grundprinzip_n_rel',),
    'Der Zusammenbau ist gut.': ('_zusammenbau_n_rel',),
    'Der Leistungswille ist groß.': ('_leistungswille_n_rel',),
    'Das Korpus ist groß.': ('_korpus_n_rel',),
    'Die Korpora sind groß.': ('_korpus_n_rel',),
    'Weihnachten ist schön.': ('_weihnachten_n_rel',),
    'Ostern ist schön.': ('_ostern_n_rel',),
    'Das Team der Ukraine gewinnt.': ('_team_n_rel', 'CARG: "Ukraine"', 'GEND: f'),
    'Er lebt in der Ukraine.': ('CARG: "Ukraine"', 'GEND: f'),
    'Die Ukraine ist groß.': ('CARG: "Ukraine"', 'GEND: f'),
    'Er ist stark.': ('_stark_a_rel',),
    'Er ist stärker als Peter.': ('_stark_a_rel', 'comp_rel'),
    'Er läuft stärker als Peter.': ('_stark_a_rel', 'comp_rel'),
    'Das Messer ist scharf.': ('_scharf_a_rel',),
    'Er ist scharf auf Geld.': ('_scharf_a_auf_rel',),
    'Er ist ärger als Peter.': ('_arg_a_rel', 'comp_rel'),
    'Die untere Tür ist offen.': ('_unter_a_rel',),
    'Die unteren Türen sind offen.': ('_unter_a_rel',),
    'Die obere Tür ist offen.': ('_ober_a_rel',),
    'Er wohnt unterhalb der Brücke.': ('_unterhalb_p_rel',),
    'Er wohnt oberhalb der Brücke.': ('_oberhalb_p_rel',),
    'Er wohnt unterhalb des Hauses.': ('_unterhalb_p_rel',),
    'Vonseiten der Regierung kommt Hilfe.': ('_vonseiten_p_rel',),
    'Aufseiten des Vereins herrscht Ruhe.': ('_aufseiten_p_rel',),
    'Er spricht mit allem Respekt.': ('_all_q_rel', '_respekt_n_rel'),
    'Er spricht mit allem Verständnis.': ('_all_q_rel', '_verständnis_n_rel'),
    'Er ist mit allem zufrieden.': ('_all_q_rel', '_thing_x_rel'),
    'Bei aller Liebe ist das falsch.': ('_all_q_rel', '_liebe_n_rel'),
    'Alles ist gut.': ('_all_q_rel',),
    'Alle Menschen schlafen.': ('_all_q_rel',),
    'Vor allem hilft er.': ('_vor-allem_a_rel',),
    'Die Lehrer arbeiten.': ('_lehrer_n_rel',),
    'Er arbeitet mit den Lehrern.': ('_lehrer_n_rel',),
    'Das DVD-Audio ist neu.': ('_audio_n_rel', 'compound_rel', '_dvd_n_rel'),
    'Die Staatsgemäldesammlungen fehlen.': ('_gemäldesammlung_n_rel', 'compound_rel'),
}
for base, comp, sup in [
    ('stark', 'stärker', 'stärkst'), ('arg', 'ärger', 'ärgst'),
    ('scharf', 'schärfer', 'schärfst'), ('lang', 'länger', 'längst'),
    ('schwarz', 'schwärzer', 'schwärzest'), ('hart', 'härter', 'härtest'),
]:
    pred = f'_{base}_a_rel'
    for pattern in ['Er ist {}.', 'Der {}e Mann schläft.']:
        EXPECTED[pattern.format(comp)] = (pred, 'comp_rel')
    for pattern in ['Er ist am {}en.', 'Der {}e Mann schläft.']:
        EXPECTED[pattern.format(sup)] = (pred, 'super_rel')

for base in ['dutzend', 'hundert', 'tausend', 'zehntausend', 'hunderttausend']:
    quantity, nominal = f'_{base}e_q_rel', f'_{base}e_n_rel'
    EXPECTED[f'{base.title()}e Kinder spielen.'] = (quantity, '_kind_n_rel')
    EXPECTED[f'{base.title()}e von Kindern spielen.'] = (nominal, '_von_p_rel')
    for stem in [base, base.title()]:
        EXPECTED[f'Er sieht {stem}e kleine Kinder.'] = (quantity, '_klein_a_rel')
        EXPECTED[f'Er hilft {stem}en kleinen Kindern.'] = (quantity, '_kind_n_rel')
        EXPECTED[f'Er sieht {stem}e.'] = (nominal,)
        EXPECTED[f'Er hilft {stem}en.'] = (nominal,)
        EXPECTED[f'Er sieht {stem}e von Kindern.'] = (nominal, '_von_p_rel')

EXPECTED['Hunderttausende Geflüchtete schlafen.'] = ('_hunderttausende_q_rel', '_flüchten_v_n-sein_rel')
EXPECTED['Zehntausende Menschen schlafen.'] = ('_zehntausende_q_rel', '_mensch_n_rel')
REJECT = [
    'Hunderttausende Menschen schläft.', 'Hunderttausende Mann schläft.',
    'Er hilft Hunderttausende Menschen.', 'Zehntausenden Frauen schlafen.',
    'Die Funktionsprinzips sind klar.', 'Die Zusammenbaus sind gut.',
    'Das Teams schläft.', 'Das Team schlafen.', 'Die Team schlafen.',
    'Der Team schläft.', 'Die Teame schlafen.', 'Die Prinzipien ist klar.',
    'Der Ukraine ist groß.', 'Das Ukraine ist groß.', 'Das Team ist gut',
    'Der Mann ist groß',
    'Er ist starker als Peter.', 'Er läuft starker.', 'Der starkere Mann schläft.',
    'Der starkste Mann schläft.', 'Er ist arger.', 'Die untere Tür sind offen.',
    'Er wohnt oberhalb den Mann.', 'Vonseiten den Mann kommt Hilfe.',
    'Er spricht mit allem Mann.', 'Er hilft allm.', 'Er hat allem.',
    'Er fehlt wegen unsportlichem Verhaltens.', 'Er braucht medizinischen Nothilfe.',
    'Ein digitale Euro ist teuer.', 'Er sieht dutzende Mann.', 'Er hilft dutzende Kindern.',
    'Hunderte Kinder spielt.', 'Hunderten Kinder spielen.', 'Hunderte Kind spielt.',
    'Hunderte kleinen Kinder spielen.', 'Er hilft hunderte Kinder.',
    'Sie sieht hunderten Kinder.', 'Die Lehreren schlafen.',
    'Das DVD-audio ist neu.', 'Das dvd-Audio ist neu.', 'Die DVD-Audio ist neu.',
]
# A plain attributive -er is not a comparative adverb. Without
# this distinction the modifier can escape the case of the first noun.
for stem in 'arm dumm groß hart jung kalt krank kurz lang schwach schwarz warm'.split():
    comparative = stem.translate(str.maketrans('aou', 'äöü')) + 'er'
    EXPECTED[f'Er spricht {comparative}.'] = ('comp_rel',)
    EXPECTED[f'Ein {stem}er Mann schläft.'] = ('_mann_n_rel',)
    REJECT.extend([f'Er spricht {stem}er.', f'Er sieht {stem}er Mann, Vater und Kind.'])
EXPECTED['Er sieht jungen Mann, Vater und Kind.'] = ('_jung_a_rel', '_mann_n_rel', 'implicit_coord_rel')
EXPECTED['Er sieht jüngeren Mann, Vater und Kind.'] = ('_jung_a_rel', 'comp_rel', 'implicit_coord_rel')
REJECT.append('Er sieht jungeren Mann, Vater und Kind.')

CONTROLS = ['Hundert Kinder spielen.', 'Tausend Kinder spielen.',
            'Er wohnt oberhalb von Berlin.', 'Er ist mit allen zufrieden.']
SENTENCES = list(EXPECTED) + REJECT + CONTROLS


def check(rows):
    for text, readings in zip(SENTENCES, rows):
        if text in REJECT:
            if readings:
                yield f'{text} Unexpected acceptance.'
            continue
        if not readings:
            yield f'{text} Missing analysis.'
        elif not any(all((p if ": " in p else f'"{p}"') in r for p in EXPECTED.get(text, ())) for r in readings):
            yield f'{text} Missing predicates {EXPECTED[text]}.'
        if any('"_en_n_rel"' in r or '"_stärker_a_rel"' in r for r in readings):
            yield f'{text} Wrong independent lexical analysis.'
