"""Static locations versus spatial goals with two-way prepositions."""
from coord_root import SENTENCE_ROOTS

PAIRS = ('in der Stadt|in die Stadt', 'auf dem Land|auf das Land',
         'an der Straße|an die Straße', 'neben dem Haus|neben das Haus',
         'unter der Brücke|unter die Brücke', 'vor der Stadt|vor die Stadt',
         'hinter dem Haus|hinter das Haus', 'zwischen den Häusern|zwischen die Häuser',
         'über einem Laden|über einen Laden', 'im Haus|ins Haus', 'am Meer|ans Meer')
GOOD = ['Er wohnt ' + p.split('|')[0] + '.' for p in PAIRS]
BAD = ['Er wohnt ' + p.split('|')[1] + '.' for p in PAIRS]
BAD += ['Er lebt in die Stadt.', 'Er schläft in die Stadt.', 'Er lebt in ein Dorf.']
STATIC = ['Er wohnt in Berlin.', 'Peter hat in Berlin gewohnt.', 'Er lebt in Berlin.',
          'Er übernachtet in Berlin.', 'Er schläft in München.', 'Er lebt in New York.']
KEEP = [
    'Er läuft in die Stadt.', 'Er läuft in der Stadt.', 'Er fährt in die Stadt.',
    'Er fliegt in die Stadt.', 'Er ist ins Haus gelaufen.', 'Er zieht in die Stadt.',
    'Er wohnt in der Stadt und fährt in den Wald.', 'Er wohnt in den Bergen.',
    'Er sieht in die Stadt.', 'Er blickt in die Stadt.', 'Der Baum ragt in die Straße.',
    'Die Reise in die Stadt war schön.', 'Er lebt von der Arbeit.', 'Er lebt in Angst.',
    'Er lebt in den Tag hinein.', 'Er schläft bis in die Nacht.',
    'Er wohnt über den Winter im Haus.', 'Er schläft in der Stadt.',
    'Er wohnt in der Stadt, in die er gestern gefahren ist.', 'Er arbeitet sich in das Thema ein.',
]
# With the definite article, den Laden is also dative plural of Lade.
# Keep the ambiguous string as a separate guard on all analyses.
HOMOGRAPH = 'Er wohnt über den Laden.'
SHOP = 'Er wohnt über dem Laden.'
SENTENCES = [HOMOGRAPH, SHOP, *GOOD, *BAD, *STATIC, *KEEP, 'Er läuft in Berlin.']


def run(parse, ace, image):
    rows = parse(ace, image, SENTENCES, roots=SENTENCE_ROOTS, trees=True)
    for text, items in zip(SENTENCES, rows):
        if bool(items) != (text not in BAD):
            yield f'{text} Unexpected acceptability.'
        if text == HOMOGRAPH and any(
                '_ueber_p_loc_rel' not in r or '_lade-w' not in r or 'NUM: pl' not in r
                or '_ueber_p_dir_rel' in r or '_laden-n_n_rel' in r for r in items):
            yield f'{text} Expected only locative dative plural.'
        if text == SHOP and not any('_laden-n_n_rel' in r and '_ueber_p_loc_rel' in r
                                    for r in items):
            yield f'{text} Missing locative singular.'
        if text in STATIC and (len(items) != 1 or '_in_p_loc_rel' not in items[0]):
            yield f'{text} Expected exactly one location.'
        if text == 'Er läuft in Berlin.' and not all(
                any(pred in r for r in items) for pred in ('_in_p_loc_rel', '_in_p_dir_rel')):
            yield f'{text} Missing source of ambiguity with motion.'
