"""GG 1314. Check force, links and valence in one reading of each minimal pair."""
import re

# An argument value names the predicate that must introduce its variable.
# Inputs here have only one occurrence of each selected predicate.
COMMANDS = {
    'Sieh ihn an!': ('_an+sehen_v_n-a-haben_rel', 'pron_n_rel', '_pron_n_ppro_rel'),
    'Sieh dir das an!': ('_an+sehen_v_n-a-drefl-haben_rel', 'pron_n_rel', '_pron_n_deictic_rel'),
    'Nun sieh mal einer das an!': ('_an+sehen_v_n-a-haben_rel', 'abstr_nom_rel', '_pron_n_deictic_rel'),
    'Das sieh dir mal an!': ('_an+sehen_v_n-a-drefl-haben_rel', 'pron_n_rel', '_pron_n_deictic_rel'),
    'Den Mann sieh an!': ('_an+sehen_v_n-a-haben_rel', 'pron_n_rel', '_mann_n_rel'),
    'Das lies mal!': ('_lesen_v_n-a-haben_rel', 'pron_rel', '_pron_n_deictic_rel'),
    'Nun gib mir das Buch!': ('_geben_v_n-a-d-haben_rel', 'pron_rel', '_buch_n_rel', '_pron_n_rel'),
    'Gib mir mal jemand einen Stift!': ('_geben_v_n-a-d-haben_rel', '_person_n_rel', '_stift_n_rel', '_pron_n_rel'),
    'Hilf mir mal einer!': ('_helfen_v_n-d-haben_rel', 'abstr_nom_rel', '_pron_n_rel'),
    'Hilf mir mal irgendjemand!': ('_helfen_v_n-d-haben_rel', '_person_n_rel', '_pron_n_rel'),
    'Hilf du mir!': ('_helfen_v_n-d-haben_rel', '_pron_n_ppro_rel', '_pron_n_rel'),
    'Steh auf!': ('_auf+stehen_v_n-sein_rel', 'pron_n_rel'),
    'Jetzt steh mal einer auf!': ('_auf+stehen_v_n-sein_rel', 'abstr_nom_rel'),
    'Steht alle auf!': ('_auf+stehen_v_n-sein_rel', 'abstr_nom_rel'),
    'Mach die Tür auf!': ('_auf+machen_v_n-a-haben_rel', 'pron_n_rel', '_tür_n_rel'),
    'Hört mir mal alle zu!': ('_zu+hören_v_n-d-haben_rel', 'abstr_nom_rel', '_pron_n_rel'),
    'Ruf mich an!': ('_an+rufen_v_n-a-haben_rel', 'pron_n_rel', '_pron_n_rel'),
    'Geh!': ('_gehen_v_n-sein_rel', 'pron_rel'),
    'Jetzt komm!': ('_kommen_v_n-sein_rel', 'pron_rel'),
    'Sieh zu!': ('_zu+sehen_v_n-haben_rel', 'pron_n_rel'),
    'Sieh ihm zu!': ('_zu+sehen_v_n-d-haben_rel', 'pron_n_rel', '_pron_n_ppro_rel'),
    'Sieh einer Frau zu!': ('_zu+sehen_v_n-d-haben_rel', 'pron_n_rel', '_frau_n_rel'),
    'Gib auf!': ('_auf+geben_v_n-haben_rel', 'pron_n_rel'),
    'Gib das Paket auf!': ('_auf+geben_v_n-a-haben_rel', 'pron_n_rel', '_paket_n_rel'),
}
SURPRISE = {
    'Nun sieh mal einer an!': 'sehen', 'Sieh mal einer an!': 'sehen',
    'Sieh einer an!': 'sehen', 'Sieh mal an!': 'sehen', 'Sieh an!': 'sehen',
    'Nun sieh mal an!': 'sehen', 'Nun sieh mal einer an.': 'sehen',
    'Nun schau mal einer an!': 'schauen', 'Schau mal an!': 'schauen',
    'Guck mal einer an!': 'gucken',
}
BLOCKED = [
    'Sieh mal einer an?', 'Sieh ihn an?', 'Nun sieht mal einer an.',
    'Er sieht an.', 'Er schaut an.', 'Sie guckt an.', 'Sieh du an!',
    'Hilf er mir!', 'Hilf mir der Mann!', 'Hilf mir keiner!', 'Hilf mir alle!',
    'Helft mir einer!', 'Steh alle auf!', 'Steh ihr auf!', 'Steht du auf!',
    'Sieh ihn zu!', 'Hör mich zu!', 'Er sieht den Mann zu.',
    'Den Mann hilf!', 'Den Mann sieh ihn an!', 'Dem Mann hilf ihm!',
]
# No command hidden inside an ordinary clause or a coordinated question.
ORDINARY = ['Peter kommt.', 'Maria ruft an.', 'Heute scheint er müde zu sein.',
            'Es lagert sich leicht im menschlichen Körper ein.',
            'Kommt ihr und geht ihr?', 'Er sieht dem Mann zu.', 'Die Frau sieht den Mann an.']
SENTENCES = [*COMMANDS, *SURPRISE, *BLOCKED, *ORDINARY, 'Komm und sieh!', 'Seht ihn an!', 'Das lest mal!']


def check(sentence, readings):
    if sentence in BLOCKED:
        return not readings
    if not readings:
        return False
    if sentence in ORDINARY:
        return all('MOOD: imp ' not in row and 'SF: surprise' not in row for row in readings)
    if sentence in ('Seht ihn an!', 'Das lest mal!'):
        # Imperative and indicative forms can coincide.
        return any('SF: comm' in row.partition('RELS:')[0] for row in readings)
    if len(readings) != 1:
        return False
    row = readings[0]
    if sentence == 'Komm und sieh!':
        return row.count('SF: comm') == 3
    head, _, body = row.partition('RELS:')
    index = re.search(r'INDEX: (e\d+)', head)[1]
    rel = {}
    # Remove inline variable properties before separating the predicates.
    body = re.sub(r' \[ [exiu] [^\]]*\]', '', body)
    for part in body.split(' [ '):
        predicate = re.match(r'"?([^"< ]+)"?<-?\d+:-?\d+>', part)
        if predicate:
            rel[predicate[1]] = dict(re.findall(r'(ARG\d): ([exihu]\d+)', part))
    surprise = sentence in SURPRISE
    if surprise:
        verb = '_an+' + SURPRISE[sentence] + '_v_surprise_rel'
        args = ['abstr_nom_rel' if 'einer' in sentence else 'pron_n_rel']
        if 'ARG2' in rel.get(verb, {}) or '_an_x_sel_rel' not in rel:
            return False
        if 'einer' in sentence and ('PERS: 3 NUM: sg GEND: m' not in row or 'pronoun_q_rel' in row):
            return False
    else:
        verb, *args = COMMANDS[sentence]
    force = 'surprise' if surprise else 'comm'
    if 'MOOD: imp ' not in head or 'SF: '+force+' ' not in head or rel.get(verb, {}).get('ARG0') != index:
        return False
    for n, arg in enumerate(args, 1):
        value = rel[verb].get('ARG'+str(n))
        if not value or rel.get(arg, {}).get('ARG0') != value:
            return False
    for name in ('_an_x_sel_rel', '_mal_a_rel', '_nun_a_rel'):
        if name in rel and rel[name].get('ARG1') != index:
            return False
    if sentence == 'Nun sieh mal einer an!':
        return {'_nun_a_rel', '_mal_a_rel', '_indef_q_rel'} <= rel.keys()
    return True
