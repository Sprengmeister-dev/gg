"""Dictionary compound heads, polysemy and indeclinable place modifiers."""
from compounds import linked as compound
from questions import linked

HEADS = {
    'Der Panzerkutscher schläft.': ('kutscher', 'panzer'),
    'Die Panzerkutscher schlafen.': ('kutscher', 'panzer'),
    'Er hilft den Panzerkutschern.': ('kutscher', 'panzer'),
    'Er hilft den Stadtkutschern.': ('kutscher', 'stadt'),
    'Der Buchkutscher schläft.': ('kutscher', 'buch'),
    'Die Panzerkutscherin schläft.': ('kutscherin', 'panzer'),
    'Die Panzerkutscherinnen schlafen.': ('kutscherin', 'panzer'),
    'Der Schuhkutscher schläft.': ('kutscher', 'schuh'),
}
WORDS = {
    'Das Teil fehlt.': '_teil_n_piece_rel',
    'Der Teil fehlt.': '_teil_n_rel',
    'Der Bestandteil fehlt.': '_bestandteil_n_rel',
    'Das Ersatzteil fehlt.': '_ersatzteil_n_rel',
    'Der Ersatzteil fehlt.': '_ersatzteil_n_rel',
    'Das Haarteil ist für mich schließlich eine Prothese.': '_haarteil_n_rel',
    'Die Haarteile fehlen.': '_haarteil_n_rel',
    'Er isst einen Hamburger.': '_hamburger_n_food_rel',
    'Der Hamburger schläft.': '_hamburger_n_person_rel',
    'Er hilft den Hamburgern.': '_hamburger_n_person_rel',
    'Die Hamburgers sind teuer.': '_hamburger_n_food_rel',
    'Er hilft den Schweizern.': '_schweizer_n_rel',
    'Die Schweizer schlafen.': '_schweizer_n_rel',
    'Das Buch des Schweizers fehlt.': '_schweizer_n_rel',
}
PLACES = 'Berliner Hamburger Dresdner Münchner Münchener Pariser Heidenheimer Ratinger Helmstedter Wunsiedler Kasseler Dubliner Rostocker Schweizer'.split()
GEOGRAPHY = ('Aadorfer Fröndenberger Lüdenscheider Trierer Istanbuler Dortmunder '
             'Brandenburger Erfurter Innsbrucker Klagenfurter Meraner Pößnecker '
             'Luzerner Kirchdorfer Weimarer Kremser Oberriexinger Aargauer '
             'Delmenhorster Züricher Darmstädter Schutterwälder').split()
PLACES.extend(GEOGRAPHY)
ATTR = {f'Die {w} Zeitung erscheint.': w.lower() for w in PLACES}
# Preserve the predicate spelling in the original GG lexicon.
ATTR['Die Münchner Zeitung erscheint.'] = 'Münchner'
ATTR['Die Heidenheimer Zeitungen erscheinen.'] = 'heidenheimer'
ATTR['Er liest die Heidenheimer Zeitung.'] = 'heidenheimer'
NEG = ['Die berliner Zeitung erscheint.', 'Die hamburger Zeitung erscheint.',
       'Die amsterdamer Zeitung erscheint.', 'Er liest die schweizer Zeitung.',
       'Die dresdner Zeitung erscheint.', 'Er liest die dresdnere Zeitung.',
       'Das Heidenheimere Haus ist alt.', 'Er ist dresdner.', 'Er arbeitet dresdner.',
       'Das Bestandteil fehlt.', 'Der Haarteil fehlt.', 'Das Stadtteil fehlt.',
       'Er hilft den Panzerkutscher.', 'Der Panzerkutschers schläft.',
       'Er hilft den panzerkutschern.', 'Er kennt den PanzerKutscher.']
NEG.extend(['Die lüdenscheider Zeitung erscheint.', 'Die dortmunder Zeitung erscheint.',
            'Die Dortmunderin Zeitung erscheint.', 'Die Zeitung erscheint lüdenscheider.'])
CONTROLS = ['Der Trainer schläft.', 'Werner schläft.', 'Rainer kommt.',
            'Er besucht die Fröndenberger Straße.', 'Er kommt aus einer Lüdenscheider Schule.',
            'Die Lüdenscheider Zeitungen erscheinen.', 'Er kennt die Schweizer Banken.', 'Er sieht die Datenbanken.',
            'Die Banken fehlen.', 'Er wohnt in einem Dresdner Haus.',
            'In den achtziger Jahren schlief er.',
            'Der Panzerkutscher, der mich kennt, schläft.',
            'Wir waren die letzten Panzerkutscher vor Feierabend.']
FAMILY = ['Timm Kehler schläft.', 'Er kennt Timm Kehler.', 'Er hilft Tim Kehler.',
          'Herr Kehler schläft.']
NEG.extend(['Er kennt Timm kehler.', 'Berlin Kehler schläft.', 'Kehler schläft.',
            'Barack Kehler schläft.', 'Der kehler Mann schläft.'])
CONTROLS.extend(['Der Kehler Mann schläft.', 'Die Kehler schlafen.', 'Er kennt die Kehler.'])
SENTENCES = FAMILY + list(HEADS) + list(WORDS) + list(ATTR) + NEG + CONTROLS


def check(rows):
    for text, rs in zip(SENTENCES, rows):
        if text in NEG:
            if rs:
                yield f'{text} Unexpected analysis.'
        elif not rs:
            yield f'{text} Missing analysis.'
        elif any('"_en_n_rel"' in r for r in rs):
            yield f'{text} A surface ending was interpreted as a noun.'
        elif text in FAMILY:
            if len(rs) != 1 or 'geo-kehler-bound ' not in rs[0] or 'CARG: "Kehler"' not in rs[0]:
                yield f'{text} Missing or duplicated bound surname.'
        elif text in HEADS:
            if len(rs) != 1 or 'nx-dict-' not in rs[0] or not compound(rs[0], HEADS[text]):
                yield f'{text} Check inflection order, punctuation and compound arguments.'
        elif text in WORDS and not any(f'"{WORDS[text]}"' in r for r in rs):
            yield f'{text} Missing nominal meaning {WORDS[text]}.'
        elif text in ATTR:
            # Wiktionary distinguishes the city and the canton, or the city
            # and the historical republic. Check each sense exactly once.
            preds = {
                'weimarer': ['weimarer-w664d9777c8', 'weimarer-we4610f89ae'],
                'züricher': ['züricher-w831d9ec9dc', 'züricher-wb30e7c1223'],
            }.get(ATTR[text], [ATTR[text]])
            counts = [sum(linked(r, f'_{pred}_a_rel', 'ARG1', '_zeitung_n_rel')
                          for r in rs) for pred in preds]
            if not all(counts):
                yield f'{text} Missing attachment to Zeitung.'
            if text.split()[1] in GEOGRAPHY and (sum(counts) != len(preds)
                                                  or len(rs) != len(preds)):
                yield f'{text} Duplicate geographical attachment.'
        elif 'Panzerkutscher' in text and any('named_rel' in r for r in rs):
            yield f'{text} Unexpected fallback to a proper name.'
