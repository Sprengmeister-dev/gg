"""Generate reviewed names with fixed internal spelling.

All forms are conventional names. The training check counts occurrences,
never infers article use, agreement, name status or a semantic sort.
"""
import argparse
from collections import Counter
from pathlib import Path
import re

if __package__:
    from .news_family_names import NEWS, ROOT, training, verify
else:
    from news_family_names import NEWS, ROOT, training, verify

TARGET = ROOT / 'fixed-names.tdl'
# Where the general news sample is sparse, a published name from the
# organisation or a public register supplies direct spelling evidence.
SOURCES = {
    'Viva con Agua': 'https://vivaconagua.org/impressum',
    'Tishman Speyer': 'https://www.tishmanspeyer.com/global-offices',
    'Bethesda Game Studios': 'https://bethesda.net/en-US/news/a-note-from-bethesda-game-studios',
    'Great Wall Motor': 'https://www.gwm-global.com/aboutGWM/',
    'Škoda Auto': 'https://cdn.skoda-storyboard.com/2026/03/Skoda_Auto-Annual_Report-2025_EN_e4de3be2.pdf',
    'AB InBev': 'https://www.ab-inbev.de/unternehmen',
    'RX Global': 'https://rxglobal.com/',
    'Special Olympics Deutschland': 'https://specialolympics.de/ueber-uns/organisation',
    'HSG Hunsrück': 'https://www.hsg-hunsrueck.de/',
    'RW Überacker': 'https://www.fussball.de/verein/sv-rot-weiss-ueberacker-bayern/-/id/00ES8GNHLS00000DVV0AG08LVUPGND5I',
    'Loch Ness': 'https://www.visitscotland.com/things-to-do/nature-outdoors/lochs/ness',
    'Schwanden': 'https://www.glarus-sued.ch/portraet/doerfer/schwanden.html/3763',
    'Gemini': 'https://gemini.google.com/',
    'Fortuna': 'https://datencenter.dfb.de/vereine/duesseldorfer-turn-und-sportverein-fortuna-1895-e-v',
}
# The determiner belongs to the noun phrase, not the stored spelling.
# Bare forms have no internal article. Retain the article requirement
# of a foreign name such as die Wall Street also after a preposition.
NAMES = {
    ('bare', 'c-s-n', 'institution'): (
        'Viva con Agua', 'Tishman Speyer', 'Bethesda Game Studios', 'Great Wall Motor',
        'Škoda Auto', 'AB InBev', 'RX Global', 'Special Olympics Deutschland',
        'RW Überacker', 'Fortuna',
        'Extinction Rebellion', 'SOS Méditerranée', 'Lufthansa Cargo', 'Barrick Gold', 'Team Kärnten', 'Legia Warschau', 'EWE',
        'Activision', 'Blizzard', 'Boeing', 'Ducati', 'Evonik', 'Foxconn',
        'Kia', 'Klarna', 'Mozilla', 'Nestlé', 'Prada', 'Reuters', 'Rewe',
        'Richemont', 'Signa', 'Suzuki', 'Tchibo', 'Tesla', 'Ubisoft', 'Xiaomi',
        'Zara', 'Arte', 'Sky', 'Netflix', 'Spotify', 'Vinted',
        'Red Bull', 'Aston Martin', 'Wien Energie', 'Real Madrid', 'Ajax Amsterdam',
        'Amazon Prime', 'Statistik Austria',
        'General Motors', 'Bayern München', 'Werder Bremen', 'Erzgebirge Aue',
        'Olympique Marseille', 'Athletic Bilbao', 'Tottenham Hotspur', 'Sporting Lissabon',
        'Red Bull Salzburg', 'Red Bull Racing', 'Air France', 'Air Berlin',
        'British Airways', 'United Airlines', 'American Airlines', 'Amnesty International',
        'Human Rights Watch', 'Fridays for Future', 'Save the Children', 'Brot für die Welt',
        'Black Lives Matter', 'Zeit Online'),
    ('bare', 'c-p-g', 'institution'): ('Ärzte ohne Grenzen', 'Reporter ohne Grenzen'),
    ('bare', 'c-s-n', 'situation'): ('Rock am Ring', 'Rock im Park'),
    ('bare', 'c-s-n', 'geo_location'): (
        'Schwanden', 'Loch Ness', 'Harth Pöllnitz', 'Bad Godesberg',
        'Costa Rica', 'Le Mans'),
    ('bare', 'c-s-n', 'abstract'): (
        'Gemini', 'Gran Turismo', 'Echo Show', 'Top Gun',
        'Apple TV+',
        'Disney Plus', 'Disney+', 'RTL+', 'WhatsApp', 'Discord', 'Instagram',
        'Pinterest', 'Telegram', 'Tiktok', 'Twitch', 'Elden Ring', 'Breaking Bad', 'Google Maps',
        'Social Media', 'Open Source', 'Big Data', 'Google Play', 'Google Chrome',
        'Microsoft Office', 'Microsoft Teams', 'Amazon Prime Video', 'Apple TV',
        'The Last of Us', 'House of the Dragon', 'Game of Thrones', 'Star Wars', 'Star Trek'),
    ('firm', 'c-s-f', 'institution'): ('Credit Suisse', 'DZ Bank', 'Ford Motor Company'),
    ('article', 'c-s-f', 'institution'): (
        'Autobahn GmbH', 'HSG Hunsrück', 'Royal Mail', 'HSG Wetzlar', 'FH Campus Wien', 'SPORT BILD', 'BILD',
        'Stiftung Warentest', 'Federal Reserve', 'IG Metall', 'Daily Mail',
        'New York Times', 'Financial Times', 'Washington Post', 'Welt am Sonntag',
        'Berliner Zeitung', 'Berliner Morgenpost', 'Bank of England', 'Bank of Japan',
        'Bank of America', 'University of California', 'University of Cambridge',
        'Harvard University', 'Johns Hopkins University', 'National Football League',
        'National Hockey League'),
    ('article', 'c-s-f', 'geo_location'): ('Wall Street', 'Downing Street', 'Bundesrepublik Deutschland'),
    ('article', 'c-s-f', 'situation'): (
        'Serie A', 'Major League Soccer',
        'Champions League', 'Europa League', 'Conference League', 'Nations League',
        'Premier League', 'Super League', 'UEFA Champions League', 'UEFA Europa League',
        'Champions Hockey League', 'Euro League', 'Tour de France', 'Tour de Suisse', 'Copa América'),
    ('article', 'c-s-m', 'situation'): ('Grand Prix', 'Super Bowl', 'Black Friday', 'Cyber Monday'),
    ('article', 'c-s-m', 'institution'): ('Supreme Court', 'Rassemblement National'),
    ('article', 'c-s-m', 'abstract'): ('Green Deal', 'Dow Jones', 'Google Play Store'),
    ('article', 'c-s-n', 'abstract'): ('World Wide Web',),
    ('article', 'c-s-n', 'institution'): ('Wall Street Journal', 'Bundesamt für Statistik',
                                         'Museum of Modern Art'),
    ('article', 'c-s-n', 'geo_location'): ('Silicon Valley', 'World Trade Center'),
    ('article', 'c-p-g', 'situation'): (
        'Australian Open', 'US Open', 'French Open', 'Special Olympics', 'German Open'),
    ('article', 'c-p-g', 'institution'): (
        'NEOS', 'Brooklyn Nets', 'Krefeld Pinguine',
        'Wiener Linien', 'Rolling Stones',
        'New England Patriots', 'Green Bay Packers', 'Chicago Bears', 'Los Angeles Rams',
        'Kansas City Chiefs', 'New York Rangers'),
}
TYPES = {'bare': 'proper-noun-le', 'firm': 'registered-company-le',
         'article': 'proper-noun-det-le'}


def evidence(texts):
    # Test every spelling at a shared onset, including a shorter name
    # nested in a longer one. Count distinct contexts once per spelling.
    names = {}
    for group in NAMES.values():
        for name in group:
            names.setdefault(name.split()[0], []).append(
                (name, re.compile(re.escape(name) + r'(?![+\w-])')))
    onset = re.compile(r'(?<![\w-])[^\W\d_][^\W\d_]*[+]?')
    seen = set()
    counts = Counter()
    for text in texts:
        matches = {name for m in onset.finditer(text)
                   for name, pattern in names.get(m[0], ()) if pattern.match(text, m.start())}
        if matches and text not in seen:
            counts.update(matches)
            seen.add(text)
    return counts


def spelling(token):
    if token in ('WhatsApp', 'InBev', 'GmbH'):
        return 'capitalized+irregular'
    if token.islower():
        return 'non_capitalized+lower'
    if token.isupper():
        return 'capitalized+upper'
    if token.istitle():
        return 'capitalized+lower'
    raise ValueError(token)


def trait(token):
    case = spelling(token)
    if token.endswith('+'):
        slot = '+CLASS plus_label_upper' if token.isupper() else '+CLASS plus_label_title'
    elif token in ('WhatsApp', 'InBev'):
        slot = '+CLASS mixed_service_string'
    else:
        slot = '+CLASS.+CASE ' + case
    return f'[ +TRAIT native_trait, {slot} ]'


def render():
    yield ';;; Generated by scripts/fixed_names.py. SPDX-License-Identifier: LGPLLR'
    seen = set()
    for (use, agreement, sort), names in NAMES.items():
        for name in names:
            key = name.lower().replace(' ', '-').replace('+', '-plus-sign')
            if key in seen or not re.fullmatch(r'[^\W\d_]+(?:-[^\W\d_]+)*', key):
                raise ValueError(name)
            seen.add(key)
            tokens = name.split()
            forms = '", "'.join(tokens)
            traits = ', '.join(trait(token) for token in tokens)
            yield f'''
fixed-{key} := {TYPES[use]} &
 [ MORPH.LIST.FIRST.STEM < "{forms}" >,
   SYNSEM.LKEYS [ KEYAGR {agreement}, KEYSORT {sort}, KEYTAG "{name}" ],
   TOKENS.+LIST < {traits} > ].'''


if __name__ == '__main__':
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('archive', type=Path)
    parser.add_argument('--write', action='store_true')
    args = parser.parse_args()
    verify(args.archive, NEWS)
    observations = evidence(training(args.archive))
    missing = [s for group in NAMES.values() for s in group if observations[s] < 3 and s not in SOURCES]
    if missing:
        parser.error('Check training attestations for '+', '.join(missing))
    updated = '\n'.join(render())+'\n'
    if args.write:
        TARGET.write_text(updated, encoding='utf8')
    elif TARGET.read_text(encoding='utf8') != updated:
        parser.error('Regenerate with --write')
    print(sum(map(len, NAMES.values())), 'reviewed designations including', len(SOURCES), 'documented names')
