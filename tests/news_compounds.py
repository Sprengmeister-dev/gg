"""Require an ordinary right head, a single compound link and balanced quotes."""
from coord_root import SENTENCE_ROOTS
from questions import linked

ROOMS = 'Bauchraum Euroraum Hohlraum Hubraum Klassenraum Lebensraum Ostseeraum Raum Schengen-Raum'.split()
ACCEPT = [f'Der {n} ist groß.' for n in ROOMS] + [
    'Die Tür des Schengen-Raums ist groß.', 'Die Tür des Schengen-Raumes ist groß.',
    'Die Tür des LNG-Beschleunigungsgesetzes ist groß.', 'Der Durchsuchungsbericht ist gut.',
    'Er kauft das „Faust“-Buch.', 'Er kauft das „Der Mann“-Buch.']
QUOTED = ['Der „Tatort“-Zuschauer schläft.', 'Er hilft den „Tatort“-Zuschauern.']
REJECT = [f'{a} {n} ist groß.' for n in ROOMS for a in ('Das', 'Die')] + [
    'Das „Tatort“-Zuschauer schläft.', 'Der „Tatort“-Zuschauer schlafen.',
    'Er hilft den „Tatort“-Zuschauer.', 'Der „Tatort“-zuschauer schläft.',
    'Der „Tatort“ -Zuschauer schläft.', 'Der „Tatort-Zuschauer schläft.',
    'Der „Tatort«-Zuschauer schläft.', 'Der -Zuschauer schläft.',
    'Der „Tatort“-Frau schläft.']
COMPOSED = {
    'Er kennt drei Wohnheimplätze.': ('platz', 'wohnheim'),
    'Er hilft den drei Wohnheimplätzen.': ('platz', 'wohnheim'),
    'Er kennt drei Boomdekaden.': ('dekade', 'boom'),
    'Er kennt drei Schneefallgebiete.': ('gebiet', 'schneefall'),
    'Er kennt sechs Ortswehren.': ('wehr_n_fire_service', 'ort'),
}
PROPERTIES = {
    f'Er kennt drei {form}{noun}.': ('_'+adj+'_a_rel', '_'+head+'_n_rel')
    for form, adj in [('Einzel', 'einzeln'), ('Doppel', 'doppelt')]
    for noun, head in [('partien', 'partie'), ('projekte', 'projekt')]
}
STORED = 'Er kennt drei Einzelprojekte.'
del PROPERTIES[STORED]
ACCEPT.extend([STORED, 'Die Einzelpartien fehlen.', 'Die Wehr kommt.', 'Die Wehren kommen.',
               'Das Wehr ist groß.', 'Er kennt vier Goldmedaillen.', 'Er kennt zwei Feuerwehrsprecher.'])
REJECT.extend(['Er kennt drei Einzelsprojekte.', 'Er kennt drei Doppelsprojekte.',
               'Er hilft den drei Wohnheimplätze.', 'Er kennt drei Boomjahren.',
               'Der Einzelpartien fehlen.', 'Die Einzelpartien fehlt.'])
SENTENCES = ACCEPT + QUOTED + REJECT + list(COMPOSED) + list(PROPERTIES)


def run(parse, ace, image):
    rows = parse(ace, image, SENTENCES, roots=SENTENCE_ROOTS, trees=True)
    for text, readings in zip(SENTENCES, rows):
        if bool(readings) != (text not in REJECT):
            yield f'{text} Unexpected reading count {len(readings)}.'
        for r in readings:
            if text == STORED and ('_einzelprojekt_n_rel' not in r or ' nn-einzel_infl_rule ' in r):
                yield f'{text} Stored whole word lost.'
            if text in COMPOSED:
                head, left = COMPOSED[text]
                head_pred = f'_{head}_rel' if '_n_' in head else f'_{head}_n_rel'
                if not (linked(r, 'compound_rel', 'ARG1', head_pred)
                        and linked(r, 'compound_rel', 'ARG2', f'_{left}_n_rel')):
                    yield f'{text} Missing nominal constituents.'
            if text in PROPERTIES:
                pred, head = PROPERTIES[text]
                if 'compound_rel' in r or not linked(r, pred, 'ARG1', head):
                    yield f'{text} Incorrect referent of property.'
            if text in QUOTED and not (' quoted-compound ' in r and ' quoted-before-punct ' not in r
                    and r.count('compound_rel') == 1
                    and linked(r, 'compound_rel', 'ARG1', '_zuschauer_n_rel')
                    and linked(r, 'compound_rel', 'ARG2', '_Tatort_n_rel')):
                yield f'{text} Check head, title and punctuation.'
            if 'Schengen-' in text and (' complex-nn ' not in r or '_raum_n_rel' not in r):
                yield f'{text} Wrong head.'
            if 'LNG-' in text and not (' nn-beschleunigungs_infl_rule ' in r and
                                      r.count('compound_rel') == 2):
                yield f'{text} Missing productive join.'
            if 'Durchsuchungsbericht' in text and 'compound_rel' in r:
                yield f'{text} Missing lexical priority.'
