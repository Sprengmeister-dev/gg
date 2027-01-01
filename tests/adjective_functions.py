"""The argument of an uninflected adjective can be an entity or an event."""
import re

from coord_root import SENTENCE_ROOTS

STATES = {
    'Der Motor ist startklar.': 'startklar',
    'Der Himmel ist dunkelgrau.': 'dunkelgrau',
    'Die Veranstaltung ist glamourös.': 'glamourös',
    'Die Entscheidung ist sinnhaft.': 'sinnhaft',
    'Die Stadt ist mondän.': 'mondän',
    'Die Grenze ist undurchlässig.': 'undurchlässig',
    'Die Regel ist rekursiv.': 'rekursiv',
    'Die Straße ist einspurig.': 'einspurig',
    'Der Jubel ist frenetisch.': 'frenetisch',
    'Die Stimmung ist bombig.': 'bombig',
    'Der Fahrer ist alkoholisiert.': 'alkoholisiert',
    'Der Mann ist ungläubig.': 'ungläubig',
    'Das Tier ist jagdbar.': 'jagdbar',
    'Die Männer sind uneinig.': 'uneinig',
    'Der Mann ist enthaltsam.': 'enthaltsam',
    'Die Musik ist schauerlich.': 'schauerlich',
    'Die Übung ist akrobatisch.': 'akrobatisch',
    'Die Lage ist beklemmend.': 'beklemmend',
    'Die Stadt ist klimaneutral.': 'klimaneutral',
    'Der Fahrer ist schwerverletzt.': 'schwerverletzt',
    'Der Angriff war unprovoziert.': 'unprovoziert',
    'Der Motor ist unverwüstlich.': 'unverwüstlich',
    'Die Männer sind verhandlungsbereit.': 'verhandlungsbereit',
    'Der Zug ist vollbesetzt.': 'vollbesetzt',
}
EVENTS = {
    'Er lebt enthaltsam.': 'enthaltsam',
    'Sie feiern frenetisch.': 'frenetisch',
    'Sie feiern gebührend.': 'gebührend',
    'Er wird ärztlich behandelt.': 'ärztlich',
    'Die Straße wird aufwendig saniert.': 'aufwendig',
    'Das Haus wird umfangreich saniert.': 'umfangreich',
    'Die Männer arbeiten rekursiv.': 'rekursiv',
    'Der Verkehr wird einspurig geführt.': 'einspurig',
    'Er wurde rechtskräftig verurteilt.': 'rechtskräftig',
    'Österreichweit steigen die Preise.': 'österreichweit',
    'Sie spielt dreist.': 'dreist',
    'Die Frau singt schauerlich.': 'schauerlich',
}
BAD = ['Der Zug ist vollbesetzterem.', 'Er lebt enthaltsame.',
       'Sie feiern gebührendem.', 'Der Motor ist startklaren.',
       'Der Fahrer ist alkoholisierten.', 'Die Grenze ist undurchlässigen.',
       'Er lebt Enthaltsam.', 'Sie feiern gebührend']
NO_EVENT = ['Er schläft verhandlungsbereit.', 'Er schläft alkoholisiert.',
            'Er schläft schwerverletzt.', 'Er schläft startklar.']
SENTENCES = list(STATES) + list(EVENTS) + BAD + NO_EVENT


def argument(row, stem, kind):
    match = re.search(rf'_{stem}_a_rel"?<[^>]+> LBL: h\d+ ARG1: ({kind}\d+)\b', row)
    if not match:
        return False
    target = '_v_' if kind == 'e' else '_n_'
    return any(target in name and re.search(rf'\bARG0: {match[1]}\b', body)
               for name, body in re.findall(r'\[ "?([^"< ]+)"?<[^>]*> LBL: (.*?)(?=  \[ | > HCONS:)', row))


def run(parse, ace, image):
    rows = parse(ace, image, SENTENCES, roots=SENTENCE_ROOTS)
    for text, readings in zip(SENTENCES, rows):
        if text in BAD:
            if readings:
                yield f'Unexpected inflection or punctuation in {text}'
        elif text in NO_EVENT:
            if any(argument(row, text.split()[-1][:-1], 'e') for row in readings):
                yield f'Participant state used as a manner adverb in {text}'
        else:
            stem = STATES.get(text) or EVENTS[text]
            kind = 'x' if text in STATES else 'e'
            if not any(argument(row, stem, kind) for row in readings):
                yield f'Missing {kind} argument for {stem} in {text}'
