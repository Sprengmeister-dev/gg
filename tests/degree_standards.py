"""Compare amounts or degrees against a subject or a separate situation."""
import re

from coord_root import SENTENCE_ROOTS
from questions import linked

SETTINGS = ['anderswo','bisher','bislang','daheim','damals','dort','draußen','drinnen',
            'früher','gestern','heuer','heute','hier','jetzt','morgen','nebenan',
            'vorgestern','vorher','zuvor']
CONTEXTS = {f'Er läuft schneller als {s}.': ('comparative-setting','comp_rel',s)
            for s in SETTINGS}
CONTEXTS.update({
    'Er spielt besser als gestern.': ('comparative-setting','comp_rel','gestern'),
    'Das Wetter ist schlechter als gestern.': ('comparative-setting','comp_rel','gestern'),
    'Die Zahl ist höher als bisher.': ('comparative-setting','comp_rel','bisher'),
    'Er verdient mehr als bisher.': ('more-setting','_mehr_a_rel','bisher'),
    'Er schläft weniger als gestern.': ('less-setting','_weniger_a_rel','gestern'),
    'Er liest heute mehr als gestern.': ('more-setting','_mehr_a_rel','gestern'),
})
SUBJECTS = {f'Er liest {word} als {person}.': (rule, f'_{word}_a_rel')
            for word, rule in [('mehr','more-subject'),('weniger','less-subject')]
            for person in ('ich','du','der Mann','die Frau')}
BAD = ['Er ist größer als klug.', 'Er ist größer als schnell.', 'Er ist größer als gerne.',
       'Er ist schneller als gestern als heute.', 'Er gilt als heute.', 'Er schläft als gestern.',
       'Er ist schneller, als gestern.', 'Er ist schnell als gestern.', 'Er läuft schneller als Gestern.',
       'Er schläft mehr als nur.', 'Er arbeitet mehr als.', 'Er läuft schneller als sehr.',
       'Er läuft schneller als besonders.', 'Er läuft mehr als heute als gestern.',
       'Er arbeitet mehr, als ich.', 'Er schläft mehr als mich.', 'Er schläft weniger als mir.']
CONTROL = ['Er arbeitet als solcher.', 'Er kennt ihn als solchen.', 'Er kommt als Erster.',
           'Er arbeitet als freier Mitarbeiter.', 'Er liest mehr.', 'Er liest weniger.', 'Er spielt heute besser als gestern.',
           'Er gilt als guter Freund.', 'Er arbeitet als Lehrer.', 'Er ist schneller als ich.']
SENTENCES = [*CONTEXTS,*SUBJECTS,*BAD,*CONTROL]


def subject(r, rule, pred):
    m = re.search(fr'"{pred}"<[^>]+> LBL: h\d+ .*?ARG2: (x\d+) ', r)
    return (m and ' '+rule+' ' in r and
            re.search(fr'_als_p_sel_rel<[^>]+> LBL: h\d+ [^<]*?ARG2: {m[1]} ', r))


def run(parse, ace, image):
    rows = parse(ace, image, SENTENCES, roots=SENTENCE_ROOTS, trees=True)
    for text, readings in zip(SENTENCES, rows):
        if bool(readings) != (text not in BAD):
            yield f'{text} Unexpected reading count {len(readings)}.'
        elif text in CONTEXTS:
            rule, pred, adverb = CONTEXTS[text]
            setting = 'drinnen_rel' if adverb == 'drinnen' else f'_{adverb}_a_rel'
            if not any(' '+rule+' ' in r and
                       linked(r, pred, 'ARG2', 'comparison_event_rel') and
                       linked(r, setting, 'ARG1', 'comparison_event_rel') and
                       linked(r, '_als_p_sel_rel', 'ARG1', pred) for r in readings):
                yield f'{text} Check comparison and context.'
        elif text in SUBJECTS and not any(subject(r, *SUBJECTS[text]) for r in readings):
            yield f'{text} Check comparison and nominal standard.'
