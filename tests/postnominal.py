"""Postnominal place information and agreement in institutional designations."""
from coord_root import SENTENCE_ROOTS
from questions import linked

PLACES = 'hier dort daheim draußen drüben nebenan oben innen auswärts anderswo zuhause'.split()
LOCATIVE = {f'Die Menschen {place} schlafen.': f'_{place}_a_rel' for place in PLACES}
LOCATIVE.update({'Die Menschen vor Ort schlafen.': '_vor-ort_a_rel',
                 'Die Menschen zu Hause schlafen.': '_zuhause_a_rel'})
CAMPUS = {f'{left} {name} {place}{end}.': rule
          for rule, nom, dat in [('campus-fu', 'Freie Universität', 'Freien Universität'),
                                 ('campus-th', 'Technische Hochschule', 'Technischen Hochschule'),
                                 ('campus-tu', 'Technische Universität', 'Technischen Universität')]
          for place in ('Berlin', 'München')
          for left, name, end in (('Die', nom, ' ist groß'), ('Er kennt die', nom, ''),
                                  ('Er hilft der', dat, ''), ('Er arbeitet an der', dat, ''))}
CORPORATE = {frame.format(f'{name} {form}'): 'company-'+form.lower()
             for name in ('Siemens', 'Müller') for form in ('AG', 'GmbH', 'KG')
             for frame in ('Die {} arbeitet.', 'Er kennt die {}.', 'Er hilft der {}.',
                           'Der Name der {} ist gut.')}
ACCEPT = ['Er ist vor Ort.', 'Er arbeitet vor Ort.', 'Der Mann im Zimmer hier schläft.',
          'Er hilft den Leuten dort.', 'Die Kinder dort sind müde.',
          'Die Leute hier oben schlafen.', 'Die Leute dort drüben schlafen.',
          'Die Freie Universität ist groß.', 'Die Universität Berlin ist groß.',
          'Die Deutsche Bank wächst.', 'Die AG arbeitet.', 'Er arbeitet bei Siemens.']
BAD = ['Die Kinder hier spielt.', 'Die Menschen vor ort schlafen.', 'Er ist vor ort.',
       'Die Menschen hier dort schlafen.', 'Die Menschen dort dort schlafen.',
       'Die Kinder hier oben dort schlafen.', 'Der Siemens AG arbeitet.',
       'Das Siemens AG arbeitet.', 'Die Siemens AG arbeiten.', 'Er hilft die Siemens AG.',
       'Die Kinder AG arbeitet.', 'Die Müller Stadt arbeitet.', 'Die Müller Frau arbeitet.',
       'Die Freie Universität Peter ist groß.', 'Die Freien Universität Berlin ist groß.',
       'Die Freie Universität Berlin sind groß.', 'Die Freie Universität Mann ist groß.']
BAD.extend(f'Die Kinder {a} schlafen.' for a in
           'müde klug krank hungrig freundlich wichtig blau sehr verletzt'.split())
SENTENCES = [*LOCATIVE, *CAMPUS, *CORPORATE, *ACCEPT, *BAD]


def run(parse, ace, image):
    rows = parse(ace, image, SENTENCES, roots=SENTENCE_ROOTS, trees=True)
    for text, rs in zip(SENTENCES, rows):
        if bool(rs) != (text not in BAD):
            yield f'{text} Unexpected reading count {len(rs)}.'
        if text in LOCATIVE and not any(' n-setting ' in r and
                linked(r, LOCATIVE[text], 'ARG1', '_mensch_n_rel') for r in rs):
            yield f'{text} Missing locative modifier of the noun.'
        rule = CAMPUS.get(text) or CORPORATE.get(text)
        if rule and not any(' '+rule+' ' in r and 'appos_rel' in r for r in rs):
            yield f'{text} Missing name relation.'
