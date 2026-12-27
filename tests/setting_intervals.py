"""Relative days restrict a day part, which in turn locates a noun or grounds P."""
from coord_root import SENTENCE_ROOTS
from day_part import DAYS, PARTS
from questions import linked

INTERVALS = {
    frame.format(day, part): (day, part, link)
    for day in DAYS for part in PARTS
    for frame, link in [
        ('Die Sitzung {} {} war wichtig.', 'unspec_mod_rel'),
        ('Die Sitzung von {} {} war wichtig.', '_von_p_rel'),
    ]
}
INTERVALS.update({
    'Seit gestern Abend schläft er.': ('gestern', 'Abend', '_seit_p_setting_rel'),
    'Das Spiel für heute Nachmittag fällt aus.': ('heute', 'Nachmittag', '_für_p_setting_rel'),
    'Ab morgen Mittag arbeitet sie.': ('morgen', 'Mittag', '_ab_p_setting_rel'),
    'Bis morgen Abend bleibt er.': ('morgen', 'Abend', '_bis_p_setting_rel'),
})
SETTINGS = {
    'Die Entscheidung damals war richtig.': ('damals', 'entscheidung'),
    'Die Menschen weltweit sind müde.': ('weltweit', 'mensch'),
    'Die Kinder hierzulande spielen heute.': ('hierzulande', 'kind'),
    'Das Buch da ist gut.': ('da', 'buch'),
    'Die Situation heute ist schwierig.': ('heute', 'situation'),
}
ACCEPT = ['Er ist da.', 'Ich bin müde, da er schläft.', 'Die Kinder da oben spielen.',
          'Von morgen Abend an schläft er.', 'Er kommt heute Abend.',
          'Die Sitzung heute Morgen wurde abgesagt.', 'Seine Rede gestern Abend war kurz.']
BAD = [
    'Das Spiel heute Abend gestern war gut.', 'Das Spiel gestern gestern war gut.',
    'Die Sitzung gestern Abend waren wichtig.', 'Die Männer gestern Abend kamen.',
    'Die Kinder da dort spielen.', 'Die Kinder hierzulande hierzulande spielen.',
    'Der Mann morgen kommt.', 'Die Sitzung vorhin Abend war kurz.',
    'Das Spiel von heute Abende war gut.', 'Das Spiel für gestern abend fällt aus.',
    'Das Spiel von heute, Abend war gut.', 'Die Sitzung gestern, Abend war gut.',
    'Das Spiel gestern Abende war gut.', 'Die Sitzung neulich Mittag war wichtig.',
    'Die Sitzung heute Woche war wichtig.', 'Die Sitzung gestern abend war wichtig.',
]
SENTENCES = [*INTERVALS, *SETTINGS, *ACCEPT, *BAD]


def run(parse, ace, image):
    rows = parse(ace, image, SENTENCES, roots=SENTENCE_ROOTS, trees=True)
    for text, readings in zip(SENTENCES, rows):
        if bool(readings) == (text in BAD):
            yield f'{text} Unexpected reading count {len(readings)}.'
        if text in SETTINGS:
            word, noun = SETTINGS[text]
            if not any(' n-setting ' in r and linked(r, f'_{word}_a_rel', 'ARG1', f'_{noun}_n_rel')
                       for r in readings):
                yield f'{text} Wrong host for the setting.'
        if text in INTERVALS:
            day, part, link = INTERVALS[text]
            target = f'_{part}_n_rel'
            if not any(' day-interval ' in r and linked(r, f'_{day}_a_rel', 'ARG1', target)
                       and linked(r, link, 'ARG2', target)
                       and (not text.startswith('Die Sitzung ') or
                            linked(r, link, 'ARG1', '_sitzung_n_rel'))
                       for r in readings):
                yield f'{text} Missing or misattached interval.'
