"""The matrix case is independent of the citation case. Keep balanced delimiters."""
from coord_root import SENTENCE_ROOTS
from questions import linked

NOMINAL = {
    'Er liest den Roman „Der alte Mann“.': ('roman', 'mann'),
    'Er liest das Buch „Die Kinder“.': ('buch', 'kind'),
    'Er sieht den Film „Die Vögel“.': ('film', 'vogel'),
    'Er sieht den Film "Der Mann".': ('film', 'mann'),
    'Der Film „Der Mann im Garten“ kommt.': ('film', 'mann'),
}
CITED = {
    'Die Zeitung „Bild“ berichtet darüber.': ('zeitung', 'bild'),
    'Laut der Zeitung „Bild“ schläft er.': ('zeitung', 'bild'),
    'Der Film „Haus“ kommt.': ('film', 'haus'),
    'Er liest das Buch „Altes Haus“.': ('buch', 'haus'),
    'Er liest den Roman „Kleiner Mann“.': ('roman', 'mann'),
    'Der Roman „Hund“ ist gut.': ('roman', 'hund'),
}
FINITE = ['Der Film „Ich komme“ beginnt.', 'Der Titel „Ich komme“ ist gut.',
          'Das Motto „Wir helfen“ ist gut.',
          'Der Dokumentarfilm "Halt im Paradies" kommt.',
          'Der Dokumentarfilm „Halt im Paradies“, ein Auftragswerk, kommt.',
          'Er kennt den Film „Halt im Paradies“.', 'Der Film „Er schläft“ kommt.',
          'Kennst du den Roman „Wo warst du, Adam?“?']
BAD = ['Der Mann „Ich komme“ schläft.', 'Die Frau „Er schläft“ kommt.',
       'Der Tisch „Wir helfen“ ist gut.',
       'Der Roman „Hundes“ ist gut.', 'Der Roman „Hunden“ ist gut.',
       'Er liest den Roman „Kleinen Mann“.', 'Der Mann „Haus“ kommt.',
       'Er liest den Roman Haus.', 'Er liest „Buch“.', 'Er liest Buch.',
       'Er liest den Roman „Kleiner Mann“ „Große Frau“.', 'Er liest das Buch „Dem Mann“.',
       'Er liest das Buch „Der Mann".', 'Er liest das Buch „Der Mann.',
       'Er liest den Roman „Den alten Mann“.', 'Er sieht den Mann „Der Film“.',
       'Er sieht den Film „Die Mann“.', 'Er sieht den Film „Die Vögel».' ,
       'Er sieht dem Film „Die Vögel“.', 'Der Film „Die Vögel“ kommen.',
       'Er liest das Buch „Die Kinder“ „Der Mann“.']
ORDINARY = ['Die Fotos und Filme sind schön.', 'Die Bücher und Fotos sind gut.',
            'Er sieht die Fotos und Filme.', 'Er liest die Bücher und Zeitschriften.']
SENTENCES = [*NOMINAL, *CITED, *FINITE, *BAD, *ORDINARY]


def run(parse, ace, image):
    rows = parse(ace, image, SENTENCES, roots=SENTENCE_ROOTS, trees=True)
    for text, readings in zip(SENTENCES, rows):
        if text in BAD:
            if readings:
                yield f'{text} Unlicensed quotation or agreement.'
        elif text in ORDINARY:
            if not readings or any('title_rel' in r for r in readings):
                yield f'{text} Ordinary coordination lost or construed as a title.'
        elif text in NOMINAL or text in CITED:
            host, title = (CITED if text in CITED else NOMINAL)[text]
            rule = ' cited-nominal ' if text in CITED else ' nominal-work-title '
            if text == 'Der Film „Haus“ kommt.' and len(readings) != 1:
                yield f'{text} Expected a single unpunctuated closing quote.'
            if not any(rule in r and
                       linked(r, 'title_rel', 'ARG1', f'_{host}_n_rel') and
                       linked(r, 'title_rel', 'ARG2', f'_{title}_n_rel') for r in readings):
                yield f'{text} Missing link between work and title.'
        elif not any(' title-apposition ' in r for r in readings):
            yield f'{text} Missing sentence title.'
