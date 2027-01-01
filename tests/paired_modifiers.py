"""Compound predicates and German agreement on the right edge."""
from coord_root import SENTENCE_ROOTS
from questions import linked

# Each group exercises attributive case, weak and strong endings,
# plural forms and predication with a plausible head.
GROUPS = [
    (['blau-grün', 'schwarz-rot', 'rot-weiß', 'gelb-blau'], {
        'Das {}e Bild ist schön.': 'bild',
        'Er sieht den {}en Ball.': 'ball',
        'Er spielt mit der {}en Fahne.': 'fahne',
        'Er sieht {}e Fahnen.': 'fahne',
        'Das Bild ist {}.': 'bild',
    }),
    (['deutsch-polnisch', 'deutsch-französisch', 'türkisch-syrisch',
      'belarussisch-vietnamesisch', 'österreichisch-ungarisch'], {
        'Das {}e Projekt ist wichtig.': 'projekt',
        'Er kennt den {}en Vertrag.': 'vertrag',
        'Er spricht von der {}en Zusammenarbeit.': 'zusammenarbeit',
        'Sie planen {}e Projekte.': 'projekt',
        'Das Projekt ist {}.': 'projekt',
    }),
    (['öffentlich-rechtlich'], {
        'Das {}e Fernsehen ist teuer.': 'fernsehen',
        'Er kennt den {}en Sender.': 'sender',
        'Er arbeitet beim {}en Rundfunk.': 'rundfunk',
        'Sie kennen {}e Sender.': 'sender',
        'Der Sender ist {}.': 'sender',
    }),
    (['chemisch-synthetisch'], {
        'Das {}e Mittel ist teuer.': 'mittel',
        'Er kauft den {}en Dünger.': 'duenger',
        'Er arbeitet mit dem {}en Mittel.': 'mittel',
        'Sie kaufen {}e Mittel.': 'mittel',
        'Der Dünger ist {}.': 'duenger',
    }),
    (['tragisch-komisch'], {
        'Das {}e Ende überrascht ihn.': 'ende',
        'Er kennt den {}en Film.': 'film',
        'Er spricht von der {}en Geschichte.': 'geschichte',
        'Sie sehen {}e Filme.': 'film',
        'Der Film ist {}.': 'film',
    }),
]
GOOD = {template.format(stem): (stem, noun)
        for stems, cases in GROUPS for stem in stems for template, noun in cases.items()}
GOOD.update({'Schwarz-rote Fahnen sind schön.': ('schwarz-rot', 'fahne'),
             'Deutsch-französische Bücher sind gut.': ('deutsch-französisch', 'buch'),
             'Er liest ein deutsch-französisches Buch.': ('deutsch-französisch', 'buch')})
KEEP = ['Die rot-grüne Regierung kommt.', 'Das Bild ist schwarz-weiß.',
        'Die deutsche Regierung kommt.', 'Das Buch ist rot.',
        'Er sieht den kleinen Mann.', 'Der kleine Mann schläft.']
WRONG = ['Das ' + form + ' Buch ist gut.' for form in (
    'deutsch-französischen', 'deutsch-französisch', 'DeUtSch-französische',
    'Deutsch-französische', 'deutsch-Französische', 'deutsche-französische',
    'deutsch- französische', 'deutsch-rote', 'grün-französische', 'paaradjektive',
    'schwarz-rotee', 'schwarz--rote', 'rote-grüne', 'bunt-dänische',
    'weiß-blaueste', 'chemisch-lutherische', 'deutsch-flumpfige')]
BAD = ['Das blau-rote Buch ist gut', 'Der schwarz-rote Mann schlafen.',
       'Der rot-weißen Mann schläft.', 'Er hilft den blau-grüne Frau.']
SENTENCES = [*GOOD, *KEEP, *WRONG, *BAD]


def run(parse, ace, image):
    rows = parse(ace, image, SENTENCES, roots=SENTENCE_ROOTS, trees=True)
    for text, readings in zip(SENTENCES, rows):
        new = [r for r in readings if ' paired-adjective-' in r]
        if text in GOOD:
            stem, noun = GOOD[text]
            if not any(linked(r, f'_{stem}_a_rel', 'ARG1', f'_{noun}_n_rel') for r in new):
                yield f'Check single predicate or nominal argument: {text}'
        elif new:
            yield f'Check spelling, class or duplicate: {text}'
        elif text in KEEP and not readings:
            yield f'Existing adjective lost: {text}'
        elif text not in KEEP and readings:
            yield f'Check grammar: {text}'
