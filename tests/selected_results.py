"""Test lexical selection independently of accidental locative readings."""
from coord_root import SENTENCE_ROOTS
from questions import linked

ROLES = {}
for verb, finite, participle, group, complements in [
        ('nehmen', 'nimmt', 'genommen', 'receipt', {'Empfang': 'empfang'}),
        ('nehmen', 'nimmt', 'genommen', 'custody',
         {'Haft': 'haft_n_custody', 'Gewahrsam': 'gewahrsam', 'Verwahrung': 'verwahrung', 'Obhut': 'obhut'}),
        ('nehmen', 'nimmt', 'genommen', 'protection', {'Schutz': 'schutz'}),
        ('ziehen', 'zieht', 'gezogen', 'safekeeping', {'Sicherheit': 'sicherheit'}),
        ('bringen', 'bringt', 'gebracht', 'safekeeping', {'Sicherheit': 'sicherheit'}),
        ('versetzen', 'versetzt', 'versetzt', 'surprise', {'Erstaunen': 'erstaunen', 'Staunen': 'staunen'})]:
    for word, noun in complements.items():
        predicate = f'_{verb}_v_n-a-{group}-haben_rel'
        for frame in (f'Er {finite} den Mann in {word}.', f'Den Mann {finite} er in {word}.',
                      f'Er hat den Mann in {word} {participle}.', f'Der Mann wird in {word} {participle}.'):
            ROLES[frame] = (predicate, f'_{noun}_rel' if '_n_' in noun else f'_{noun}_n_rel')
EXCHANGE = {f'Er liefert das Paket gegen {noun}.': f'_{noun.lower()}_n_rel'
            for noun in 'Pfand Kaution Bezahlung Entgelt Gebühr Aufpreis Spende'.split()}
STATES = {
    'Das Land war unter schwedischer Herrschaft.': 'herrschaft',
    'Die Stadt stand unter fremder Verwaltung.': 'verwaltung',
    'Der Mann steht unter Vormundschaft.': 'vormundschaft',
    'Die Akten sind unter Verschluss.': 'verschluss',
    'Die Frau ist unter Narkose.': 'narkose',
    'Das Land war unter fremder Besatzung.': 'besatzung',
    'Das Kind ist unter fremder Obhut.': 'obhut',
}
BAD = ['Er nimmt ihm in Empfang.', 'Er nimmt das Paket gegen dem Pfand in Empfang.',
       'Er ist unter fremde Herrschaft.', 'Er ist unter Regierung.', 'Er ist unter fremden Verwaltung.',
       'Er nimmt den Mann gegen Kaution in Haft', 'Er gibt den Mann in Erstaunen.']
OTHER = ['Er schläft in Empfang.', 'Er versetzt den Mann in Empfang.',
         'Er nimmt den Mann in Staunen.', 'Er nimmt den Mann im Empfang.',
         'Er nimmt den Mann in Empfänge.', 'Er nimmt den Mann in den Empfang.']
NOUNS = {
    'Eine Winde fehlt.': ('winde-winch', 'winde-bindweed'),
    'Die Winden fehlen.': ('winde-winch', 'winde-bindweed'),
    'Der Wind weht.': ('wind',),
    'Er arbeitet mit einer Winde.': ('winde-winch',),
    'Sie liest eine Aussendung.': ('aussendung',),
    'Die Aussendungen fehlen.': ('aussendung',),
    'Der Unterhalter kommt.': ('unterhalter',),
    'Er hilft den Unterhaltern.': ('unterhalter',),
    'Die Jeans passt.': ('jeans',), 'Die Jeans passen.': ('jeans',),
    'Die Rhythmik ist wichtig.': ('rhythmik',), 'Anstand ist wichtig.': ('anstand',),
}
BAD.extend(['Der Winde fehlt.', 'Er hilft der Unterhalter.', 'Die Jeans fehlt',
            'Die Winden schläft.', 'Er kauft einen Jeans.', 'Das Aussendung fehlt.'])
TIME_CONTROLS = ['Er fährt zu Freunden.', 'Sie fährt zu den Abenden.',
                 'Sie fährt zu langen Abenden.', 'An vielen Morgen schläft er.']
SENTENCES = [*ROLES, *EXCHANGE, *STATES, *BAD, *OTHER, *NOUNS, *TIME_CONTROLS]


def run(parse, ace, image):
    for text, rows in zip(SENTENCES, parse(ace, image, SENTENCES, roots=SENTENCE_ROOTS, trees=True)):
        if text in BAD:
            if rows:
                yield f'{text} Unexpected analysis.'
        elif text in NOUNS:
            for sense in NOUNS[text]:
                if not any(f'_{sense}_n_rel' in row for row in rows):
                    yield f'{text} Missing {sense}.'
        elif text in TIME_CONTROLS:
            if not rows:
                yield f'{text} Lost ordinary PP.'
        elif text in OTHER:
            if any(any(pred in r for pred, _ in ROLES.values()) for r in rows):
                yield f'{text} Wrong support frame.'
        elif text in ROLES:
            pred, noun = ROLES[text]
            if not any(linked(r, pred, 'ARG2', '_mann_n_rel') and linked(r, pred, 'ARG3', noun)
                       for r in rows):
                yield f'{text} Missing patient or result.'
        else:
            pred, noun = (('_gegen_p_exchange_rel', EXCHANGE[text]) if text in EXCHANGE else
                          ('_unter_p_state_rel', f'_{STATES[text]}_n_rel'))
            if not any(linked(r, pred, 'ARG2', noun) for r in rows):
                yield f'{text} Missing prepositional relation.'
