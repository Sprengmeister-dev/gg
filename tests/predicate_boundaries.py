"""Check structural predictions for copulas, report contents and quantified names."""
from coord_root import SENTENCE_ROOTS
from questions import linked


PLANETS = 'Merkur Venus Mars Jupiter Saturn Uranus Neptun Pluto'.split()
NAMES = {pattern.format(name): name for name in PLANETS for pattern in (
    'Der Planet {} ist groß.', 'Ich kenne den Planeten {}.',
    'Er ist am Planeten {} vorbeigeflogen.', 'Die Oberfläche des Planeten {} ist rot.',
)}
COPULAS = [f'{s} ist {location} {role} {part}.' for s, role in (
    ('Er', 'Lehrer'), ('Sie', 'Ärztin')) for location in
    ('im Garten', 'in Berlin', 'zum ersten Mal') for part in ('geworden', 'gewesen')]
REPORTS = [f'{adv} hat die Ministerin Anna Müller {part}, dass er kommt.'
           for adv in ('Gestern', 'Heute', 'Morgen') for part in
           ('angekündigt', 'behauptet', 'betont', 'bekanntgegeben')]
CONTENTS = {
    'Sie hat den Plan angekündigt, dass er kommt.': '_plan_n_rel',
    'Sie hat die Entscheidung getroffen, dass er kommt.': '_entscheidung_n_rel',
    'Sie hat die Notwendigkeit betont, dass er kommt.': '_notwendigkeit_n_rel',
}
RESULTS = [
    'Sie hat den Besuch so laut angekündigt, dass alle ihn hören.',
    'Gestern hat sie den Besuch so laut angekündigt, dass alle ihn hören.',
    'So laut hat sie den Besuch angekündigt, dass alle ihn hören.',
]
TITLES = {
    'Die Raumsonde „Voyager 2“ fliegt.': '_raumsonde_n_rel',
    'Das Schiff „Die Sonne“ kommt.': '_schiff_n_rel',
    'Er spricht vom Schiff „Die Sonne“.': '_schiff_n_rel',
    'Er spricht zum Thema „Wir kommen“.': '_thema_n_rel',
    'Er spricht zu dem Thema „Wir kommen“.': '_thema_n_rel',
    'Er spricht zum Thema „Wer kommt?“.': '_thema_n_rel',
    'Das Postulat „Wer kommt?“ ist wichtig.': '_postulat_n_rel',
    'Das Thema „Wir helfen“ ist wichtig.': '_thema_n_rel',
    'Er liest das Postulat „Wer kommt?“.': '_postulat_n_rel',
    'Der Film „Wer kommt?“ beginnt.': '_film_n_rel',
    'Sie liest im Buch „Der Mann“.': '_buch_n_rel',
    'Die Frage „Wer kommt?“ ist gut.': '_frage_n_rel',
    'Beginnt der Film „Wer kommt?“?': '_film_n_rel',
    'Beginnt der Film „Wir kommen“?': '_film_n_rel',
}
KEEP = ['Er ist verletzt Weltmeister geworden.', 'Er ist verletzt Lehrer.',
        'Er ist verletzt im Garten.', 'Die Venus ist schön.', 'Der Mars ist rot.',
        'Er lebt am Fluss Rhein.', 'Sie hat den Besuch angekündigt.',
        'Sie betont die Notwendigkeit, dass wir kommen.',
        'Der Wunsch, dass er kommt, bleibt.', 'Er hat den Wunsch, dass er kommt.',
        'Er spricht zum Thema Bildung.', 'Sie hat eine Entscheidung getroffen.']
BAD = ['Die Planet Venus ist groß.', 'Ich sehe den Planet Mars.',
       'Ich kenne dem Planeten Neptun.', 'Der Planet Neptun sind groß.',
       'Er spricht zur Thema „Wir kommen“.', 'Peter „Ich komme.“',
       'Der Film „Wer kommt?» beginnt.', 'Der Film „Wer kommt? beginnt.',
       'Der Film „Wer kommt?“ beginnen.', 'Der Mann „Wer kommt?“ schläft.', 'Er spricht zum Thema „Wir kommen».',
       'Er hat im Garten Lehrer geworden.', 'Er hat im Garten Lehrer gewesen.',
       'Gestern hat sie den Besuch angekündigt, dass er kommt.',
       'Er hat den Besuch angekündigt, dass er kommt.',
       'Gestern hat die Ministerin Anna Müller angekündigt, dass er kommen.']
SENTENCES = [*NAMES, *COPULAS, *REPORTS, *CONTENTS, *RESULTS, *TITLES, *KEEP, *BAD]


def run(parse, ace, image):
    rows = parse(ace, image, SENTENCES, roots=SENTENCE_ROOTS, trees=True)
    for text, items in zip(SENTENCES, rows):
        if bool(items) != (text not in BAD):
            yield f'{text} Unexpected acceptability.'
            continue
        if text in NAMES:
            if not any(f'CARG: "{NAMES[text]}"' in r
                       and linked(r, 'appos_rel', 'ARG1', '_planet_n_rel')
                       and linked(r, 'appos_rel', 'ARG2', 'named_rel') for r in items):
                yield f'{text} Missing apposition.'
        if text in COPULAS or 'vorbeigeflogen' in text:
            if any(' sein-aux-gen ' not in r or ' participle-secondary-predication-lrule ' in r
                   for r in items):
                yield f'{text} False copular attachment.'
        if text in REPORTS and any(' haben-aux-gen ' not in r or ' dass-comp ' not in r
                                   or ' dass-mod ' in r or ' enge-apposition-rule ' not in r
                                   for r in items):
            yield f'{text} Incorrect report frame.'
        if text in RESULTS and not any(' dass-mod ' in r for r in items):
            yield f'{text} Lost result reading.'
        if text in CONTENTS and not any(linked(r, 'nominal_content_rel', 'ARG1', CONTENTS[text])
                                        for r in items):
            yield f'{text} Missing nominal content.'
        if text in TITLES and not any(linked(r, 'title_rel', 'ARG1', TITLES[text]) for r in items):
            yield f'{text} Missing named host.'
        if 'Film „' in text and text in TITLES:
            matrix = 'ques' if text.endswith('?') else 'prop'
            inner = 'ques' if 'Wer' in text else 'prop'
            if not any('SF: ' + matrix in r.split('RELS:')[0]
                       and 'SF: ' + inner in r.split('_kommen_v_')[-1].split(' ]')[0]
                       and linked(r, 'title_rel', 'ARG2', '_kommen_v_n-sein_rel')
                       for r in items):
                yield f'{text} Lost embedded or matrix force.'
        if 'Voyager' in text and any('poss_rel' in r or 'title_rel' not in r for r in items):
            yield f'{text} Serial number recast as a possessor.'
