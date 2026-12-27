"""A derived place modifier and its head in the label of a destination."""
from coord_root import SENTENCE_ROOTS

LABELS = [
    'Er fährt in Richtung Berliner Straße.', 'Er fährt in Richtung Berliner Platz.',
    'Er geht Richtung Kirchdorfer Straße.',
    'Er fährt Richtung Berliner Flughafen.',
    'Er geht in Richtung Münchner Bahnhof.',
]
CONTROL = ['Das deutsche und Schweizer Team spielt.', 'Die Schweizer und deutschen Männer kommen.',
           'Er lebt am deutschen und Schweizer Ufer.', 'Er wohnt am Schweizer und deutschen Ufer.',
           'Die deutschen und Berliner Kinder schlafen.', 'Die Münchner und Berliner Kinder schlafen.',
           'Er fährt in Richtung der Berliner Straße.', 'Er fährt in Richtung Berlin.',
           'Er fährt Richtung Straße.', 'Die Berliner Straße ist lang.']
OTHER = ['Er fährt in Richtung ganz alter Straße.', 'Er fährt in Richtung zwei Straßen.']
BAD = ['Er fährt in Richtung alter Mann.', 'Er geht in Richtung Berliner Mann.',
       'Er fährt in Richtung großer Straße.', 'Er fährt in Richtung alten Bahnhof.',
       'Er fährt in Richtung gestern Straße.']
SENTENCES = LABELS + CONTROL + OTHER + BAD


def run(parse, ace, image):
    for t, rs in zip(SENTENCES, parse(ace, image, SENTENCES, roots=SENTENCE_ROOTS, trees=True)):
        if t not in OTHER and bool(rs) != (t not in BAD):
            yield f'{t} Unexpected acceptability.'
        if any('direction-qualified ' in r for r in rs) != (t in LABELS):
            yield f'{t} Check derived label analysis.'
