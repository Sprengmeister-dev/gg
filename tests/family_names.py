"""Initial surnames, regular possessives, Herr as a noun and an honorific."""
from coord_root import SENTENCE_ROOTS
from proper_names import named_arguments
from questions import linked

NAMES = {f'{n} schläft.': n for n in ('Biden', 'Selenskyj', 'Sunak', 'Musk', 'Kimmich', 'Nagelsmann', 'Thunberg')}
NAMES.update({'Sané spielt.': 'Sané', 'Babler kommt.': 'Babler', 'Rangnick kommt.': 'Rangnick',
              'Faeser lacht.': 'Faeser', 'Biden hat gestern geschlafen.': 'Biden'})
ROLES = {
    'Biden sieht den Mann.': ('_sehen_v_n-a-haben_rel', 'ARG1'),
    'Biden sieht der Mann.': ('_sehen_v_n-a-haben_rel', 'ARG2'),
    'Bidens Frau schläft.': ('poss_rel', 'ARG2'),
    'Bidens Rede ist interessant.': ('poss_rel', 'ARG2'),
}
NOUN = [
    'Die Herren schlafen.', 'Die Herren sind müde.', 'Herren schlafen.',
    'Ich sehe die Herren.', 'Ich helfe den Herren.', 'Die Kinder der Herren schlafen.',
    'Ich sehe den Herrn.', 'Ich helfe dem Herrn.', 'Die Kinder des Herrn schlafen.',
]
TITLE = [
    'Herr Müller schläft.', 'Ich sehe Herrn Müller.', 'Ich helfe Herrn Müller.',
    'Herrn Müller kenne ich.', 'Herrn Müller helfe ich.', 'Das Haus von Herrn Müller ist groß.',
    'Herr Doktor Luger schläft.', 'Er kennt Herrn Doktor Luger.', 'Er hilft Herrn Doktor Luger.',
    'Herr Biden kennt ihn.', 'Herrn Biden kennt er.', 'Er sieht Herrn Biden.',
]
KEEP = [
    'Er kennt Biden.', 'Joe Biden schläft.', 'Herr Biden schläft.', 'Präsident Biden schläft.',
    'Biden und Musk schlafen.', 'Er spricht mit Biden.', 'Biden wurde heute gesehen.',
    'Biden schläft, und Musk arbeitet.', 'Der Mann, den Biden kennt, schläft.',
    'Die Damen und Herren schlafen.', 'Ich kenne den Herrn Müller.', 'Frau Müller kennt ihn.',
    'Müller schläft.', 'Peter schläft.', 'Peter Müller schläft.', 'Heute schläft er.',
    'Freitagabend kommt er.', 'Anfang März kommt er.', 'Dienstag schläft er.',
]
BAD = [
    'Biden schlafen.', 'Biden sehen den Mann.', 'biden schläft.', 'musk schläft.',
    'Er sieht biden.', 'Bidens schläft.', 'Sunaks schläft.', 'Biden Frau schläft.',
    'Nicht schläft.', 'Tears schläft.', 'Live schläft.', 'Blorfinger schläft.',
    'Qxzfantel schläft.', 'Blorfinger Qxzfantel schläft.', 'Der Herren schläft.',
    'Der Herrn schläft.', 'Die Herren schläft.', 'Herren schläft.', 'Das Herren schläft.',
    'Die Herr schlafen.', 'Die Herrn schlafen.', 'Ich sehe Herr Müller.',
    'Ich helfe Herr Müller.', 'Herrn Müller schläft.', 'Herrn Biden kennt ihn.',
]
SENTENCES = [*NAMES, *ROLES, *NOUN, *TITLE, *KEEP, *BAD]


def run(parse, ace, image):
    rows = parse(ace, image, SENTENCES, roots=SENTENCE_ROOTS, trees=True)
    for text, items in zip(SENTENCES, rows):
        if bool(items) != (text not in BAD):
            yield f'{text} Unexpected acceptability'
        elif text in NAMES:
            if (len(items) != 1 or 'news-family-' not in items[0]
                    or set(named_arguments(items[0])) != {NAMES[text]}):
                yield f'{text} Missing lexical name or additional reading'
        elif text in ROLES:
            rel, role = ROLES[text]
            if not all('Biden' in named_arguments(r) and linked(r, rel, role, 'named_rel')
                       and (rel != 'poss_rel' or 'px-poss_infl_rule' in r) for r in items):
                yield f'{text} Unlinked name or missing genitive suffix'
        elif text in NOUN and not all('herr_cn-n ' in r and not named_arguments(r) for r in items):
            yield f'{text} Noun reinterpreted as name'
        elif text in TITLE and not all('titel-name-rule ' in r and
                                       ('herrn_ti-n ' if 'Herrn' in text else 'herr_ti-n ') in r
                                       for r in items):
            yield f'{text} Title reinterpreted as name'
