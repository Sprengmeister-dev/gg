"""Compare amounts or degrees against a subject or a separate situation."""
import re

from coord_root import SENTENCE_ROOTS
from questions import linked
from coord_series import predicates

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
PHRASES = {
    'Er ist größer als vor zwei Jahren.': 'vor',
    'Die Preise sind höher als vor zwei Jahren.': 'vor',
    'Er arbeitet mehr als vor zwei Jahren.': 'vor',
    'Er ist schneller als im Mai.': 'in',
    'Er läuft schneller als auf dem Platz.': 'auf',
    'Er läuft schneller als mit dem Rad.': 'mit',
    'Er läuft schneller als vor einem Jahr.': 'vor',
    'Er läuft schneller als in Berlin.': 'in',
}
BAD.extend(['Er läuft schneller als vor zwei Jahr.', 'Er läuft schnell als in dem Garten.',
            'Er läuft schneller als vor dem Jahr als gestern.', 'Er läuft schneller als vor.',
            'Er läuft schneller, als im Mai.', 'Er läuft schneller als mit den Mann.'])
EXPECTATIONS = {
    'Er ist schneller als erwartet.': 'erwarten',
    'Er lief schneller als erwartet.': 'erwarten',
    'Er ist schneller als geplant.': 'planen',
    'Er hat schneller als geplant gearbeitet.': 'planen',
    'Er ist schneller als gedacht.': 'denken',
    'Er ist schneller als gehofft.': 'hoffen-dass',
    'Er ist schneller als angekündigt.': 'an+kündigen',
    'Er lief schneller als angenommen.': 'an+nehmen',
    'Er ist heute langsamer als befürchtet.': 'befürchten',
    'Er war schneller als vermutet.': 'vermuten',
    'Er arbeitet mehr als erwartet.': 'erwarten',
}
BAD.extend(f'Er ist schneller als {word}.' for word in (
    'geschlafen', 'gekauft', 'trinken', 'denken', 'vergessen', 'gefunden', 'gesehen', 'gewusst',
    'gefragt', 'getötet', 'auf den Tisch', 'in das Haus'))
BAD.extend(['Er ist müde als erwartet.', 'Er läuft schneller als er dachte.'])
PERIOD = ['Er ist größer als letztes Jahr.', 'Er lief langsamer als letzten Monat.',
          'Er arbeitet mehr als letzte Woche.']
DISTANCES = ['Er läuft mehr als 100 Meter.', 'Nach mehr als 100 Metern schlief er.']
SENTENCES = [*PERIOD,*DISTANCES,*CONTEXTS,*SUBJECTS,*PHRASES,*EXPECTATIONS,*BAD,*CONTROL]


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
        elif text in PERIOD:
            if not any(' als-setting-period ' in r and
                       linked(r, 'unspec_temp_rel', 'ARG1', 'comparison_event_rel') for r in readings):
                yield f'{text} Missing temporal comparison.'
        elif text in DISTANCES:
            if not any(' more-than-cardinal ' in r for r in readings) or any(
                    'comparison_event_rel' in r for r in readings):
                yield f'{text} Quantity threshold read as a second event.'
        elif text in EXPECTATIONS:
            if not readings or not all(expectation(r, EXPECTATIONS[text]) for r in readings):
                yield f'{text} Missing or incorrectly scoped projected comparison.'
        elif text in PHRASES:
            if not any(' als-setting-pp ' in r and
                       linked(r, '_als_p_sel_rel', 'ARG2', 'comparison_event_rel') and
                       linked(r, '_mehr_a_rel' if 'mehr' in text else 'comp_rel',
                              'ARG2', 'comparison_event_rel') and
                       any(ep['name'].startswith('_'+PHRASES[text]+'_p_') and
                           linked(r, ep['name'], 'ARG1', 'comparison_event_rel')
                           for ep in predicates(r)) for r in readings):
                yield f'{text} PP does not restrict the comparison event.'
        elif text in SUBJECTS and not any(subject(r, *SUBJECTS[text]) for r in readings):
            yield f'{text} Check comparison and nominal standard.'


def expectation(row, verb):
    eps = {ep['name']: ep for ep in predicates(row)}
    projected = eps.get('comparison_event_rel', {})
    degree = eps.get('comp_rel', eps.get('_mehr_a_rel', {}))
    attitude = eps.get(f'_{verb}_v_n-h-haben_rel', {})
    return (' als-setting-participle ' in row and projected and degree and attitude
            and projected['ARG0'] == degree.get('ARG2') == eps['_als_p_sel_rel']['ARG2']
            and projected['LBL'] == attitude.get('ARG2') != degree['LBL']
            and attitude['LBL'] == degree['LBL'])
