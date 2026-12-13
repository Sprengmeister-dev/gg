"""Case contrasts in native ACE output. Check all trees, including low ranks."""

# attachment.tsv is a historical experiment. Four trees in each sentence
# used the noun Gefahren for the lower-case participle.
ATTACHMENT_COUNTS = {
    'Peter ist mit dem Zug nach Berlin gefahren.': 31,
    'Peter wird mit dem Zug nach Berlin gefahren sein.': 31,
}

PARTICLE = ('Lest das mal!', 'Lest das mal.')
NOUN = ('Lest das Mal!', 'Lest das Mal.')
POSITIVE = {
    'Der Mann schläft.': '_mann_n_rel',
    'Peter sieht die Frau.': '_frau_n_rel',
    'Lest das Buch!': '_buch_n_rel',
    'Die Gefahren sind groß.': '_gefahr_n_rel',
    'Der Mann ist gefahren.': '_fahren_v_',
    'Er kommt morgen.': '_morgen_a_rel',
    'Am Morgen schläft er.': '_Morgen_n_rel',
    'Er ist ernst.': '_ernst_a_rel',
    'Er ist Ernst.': 'CARG: "Ernst"',
    'Ich gehe nach Hause.': '_gehen_v_',
    'Der alte Mann schläft.': '_alt_a_rel',
    'Der Alte schläft.': '_alt_a_rel',
    'Das Lesen ist schön.': '_lesen_n_rel',
    'Er lernt Deutsch.': '_deutsch-n_n_rel',
    'Alte Männer schlafen.': '_schlafen_v_',
    'Er hat Recht.': '_rechthaben_v_',
    'Er hat recht.': '_rechthaben_v_',
    'Sie ruft ihn an.': '_an+rufen_v_',
    'Wie geht es Ihnen?': 'SF: ques',
    'Ist das Ihr Buch?': '_buch_n_rel',
    'Ich sehe Dich.': '_sehen_v_',
    'Ich sehe Sie.': '_sehen_v_',
    'Ich sehe sie.': '_sehen_v_',
    'Er fragt: „Kommst du?“': 'SF: ques',
    '„Der Mann schläft.“': '_mann_n_rel',
    'Er sagt „Hallo“.': 'Hallo',
    'Er ist bei eBay.': 'CARG: "eBay"',
    'Die USA sind groß.': 'CARG: "USA"',
}
NEGATIVE = (
    'der Mann schläft.', 'Der mann schläft.', 'Der Mann Schläft.',
    'Der MaNn schläft.', 'DER Mann schläft.', 'peter schläft.',
    'Heute schläft peter.', 'Peter sieht Die Frau.', 'Peter sieht die frau.',
    'lest das mal!', 'Lest Das mal!', 'Lest das MAL!', 'Lest das buch!',
    'Er kommt Morgen.', 'Am morgen schläft er.', 'Ich gehe nach hause.',
    'Der Alte Mann schläft.', 'Das lesen ist schön.', 'Sie ruft ihn An.',
    'Ich sehe Ihn.', 'Ich freue Mich.', 'Heute schläft Sie.',
    'Er fragt: „kommst du?“', '„der Mann schläft.“', 'Die Usa sind groß.',
    'Er ist bei Ebay.', 'Peter Und Maria schlafen.', 'Er hört Zu.',
)
SENTENCES = (*PARTICLE, *NOUN, *POSITIVE, *NEGATIVE)


def check(sentence, rows):
    if sentence in NEGATIVE:
        return not rows
    if not rows:
        return False
    if sentence in PARTICLE:
        commands = [r for r in rows if 'SF: comm' in r.split('RELS:')[0]]
        return (len(rows) == 2 and len(commands) == 1
                and 'PERS: 2 NUM: pl' in commands[0]
                and all('"_mal_a_rel"' in r and '_pron_n_deictic_rel' in r
                        and '_mal-n_n_rel' not in r for r in rows))
    if sentence in NOUN:
        return all('"_mal-n_n_rel"' in r and '_mal_a_rel' not in r for r in rows)
    if sentence == 'Ich gehe nach Hause.':
        # Both the lexical adverb and the compositional PP must survive.
        return (any('_nach-hause_a_rel' in r for r in rows)
                and any('_nach_p_rel' in r and '_haus_n_rel' in r for r in rows))
    if sentence in ('Ich sehe Sie.', 'Ich sehe sie.'):
        feminine = any('PERS: 3 NUM: sg GEND: f' in r for r in rows)
        if feminine != (' sie.' in sentence):
            return False
    return all(POSITIVE[sentence] in r for r in rows)
