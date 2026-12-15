"""Bare role nouns and intervening complements in the verbal bracket."""

from coord_series import predicates

CONTROL = [
    'Er ist verletzt Weltmeister geworden.',
    'Er war verletzt Weltmeister geworden.',
    'Er wird verletzt Weltmeister werden.',
    'Er ist verletzt Weltmeister gewesen.',
    'Ich glaube, dass er verletzt Weltmeister geworden ist.',
    'Er ist verletzt Lehrer geworden.',
]
SINGULAR = [
    'Er ist Weltmeister geworden.', 'Er ist gestern Weltmeister geworden.',
    'Er ist heute Vater geworden.', 'Sie ist Mutter geworden.',
    'Sie ist verletzt Weltmeisterin geworden.', 'Er ist Arzt.', 'Peter wurde Arzt.',
    'Arzt ist er geworden.', 'Maria ist Ärztin geworden.',
    'Ich bin Lehrer.', 'Du bist Lehrer.', 'Er ist Lehrer.', 'Er war Lehrer.',
    'Er ist gestern Lehrer gewesen.', 'Er wird morgen Lehrer werden.',
]
PLURAL = ['Wir sind Lehrer.', 'Ihr seid Lehrer.', 'Wir sind Weltmeister geworden.',
          'Lehrer schlafen.', 'Er hat Lehrer gesehen.']
POSITION = ['Er hat gestern den Mann gesehen.', 'Er hat den Mann gestern gesehen.',
            'Gestern hat er den Mann gesehen.', 'Er ist gestern im Garten gewesen.',
            'Er hat gestern die Frau getroffen.', 'Er hat gestern gearbeitet.']
OTHER = ['Er ist verletzt worden.', 'Er ist müde geworden.', 'Er ist ein guter Lehrer.',
         'Er hat einen Lehrer gesehen.', 'Er arbeitet als Lehrer.', 'Er ist der Vater.',
         'Er ist verletzt Weltmeister geworden, oder?']
NEGATIVE = ['Er ist Weltmeister worden.', 'Er ist Lehrer worden.', 'Er ist müde worden.',
            'Er hat Weltmeister geworden.', 'Arzt schläft.', 'Lehrer schläft.',
            'Er sieht Arzt.', 'Er hat Arzt gesehen.', 'Arzt.']
SENTENCES = CONTROL + SINGULAR + PLURAL + POSITION + OTHER + NEGATIVE


def controlled(row):
    eps = {p['name']: p for p in predicates(row)}
    cop = eps.get('_werden_v_id_rel') or eps.get('_sein_v_id-sein_rel')
    role = eps.get('_weltmeister_n_rel') or eps.get('_lehrer_n_rel')
    injury = eps.get('_verletzen_v_n-a-haben_rel')
    if not all((cop, role, injury)):
        return False
    return (cop['ARG1'] == injury['ARG2'] == eps['parg_d_rel']['ARG2']
            and cop['ARG2'] == role['ARG0']
            and any(p['name'] == '_pron_n_ppro_rel' and p['ARG0'] == cop['ARG1']
                    for p in predicates(row)))


def check(rows):
    errors = []
    for s, rr in zip(SENTENCES, rows):
        if s in NEGATIVE:
            if rr:
                errors.append(f'{s} Unexpected bare argument or auxiliary form.')
            continue
        if not rr:
            errors.append(f'{s} Missing reading.')
            continue
        if s in CONTROL and (len(rr) != 1 or not controlled(rr[0])):
            errors.append(f'{s} Expected a single controlled reading.')
        if s in CONTROL + SINGULAR and not any(
                ' empty-det-sg ' in r and 'NUM: pl' not in r.partition(' ; ')[0] for r in rr):
            errors.append(f'{s} Missing bare singular.')
        if s in PLURAL and not any(' empty-det-pl ' in r for r in rr):
            errors.append(f'{s} Missing bare plural.')
        if s in POSITION and len(rr) != 1:
            errors.append(f'{s} Expected one attachment, found {len(rr)}.')
    return errors
