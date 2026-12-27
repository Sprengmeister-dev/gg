"""Bare coordination. Keep group agreement, case and quantification local."""
import re
from pnc import quantified
from questions import linked

LINKS = {
    'Er sieht Mutter und Kinder.': ('mutter', 'kind', '_sehen_v_n-a-haben_rel', 'ARG2'),
    'Er sieht Kinder und Mutter.': ('kind', 'mutter', '_sehen_v_n-a-haben_rel', 'ARG2'),
    'Er hilft Mutter und Kindern.': ('mutter', 'kind', '_helfen_v_n-d-haben_rel', 'ARG2'),
    'Er hilft Kindern und Mutter.': ('kind', 'mutter', '_helfen_v_n-d-haben_rel', 'ARG2'),
    'Vater und Kinder schlafen.': ('vater', 'kind', '_schlafen_v_n-haben_rel', 'ARG1'),
    'Kinder und Vater schlafen.': ('kind', 'vater', '_schlafen_v_n-haben_rel', 'ARG1'),
    'Sie repariert Kette und Radkranz.': ('kette', 'kranz', '_reparieren_v_n-a-haben_rel', 'ARG2'),
    'Kette und Radkranz fehlen.': ('kette', 'kranz', '_fehlen_v_n-haben_rel', 'ARG1'),
    'Kind und Hund schlafen.': ('kind', 'hund', '_schlafen_v_n-haben_rel', 'ARG1'),
    'Er sieht Haus und Gartentor.': ('haus', 'tor', '_sehen_v_n-a-haben_rel', 'ARG2'),
    'Er sieht Kind und Hund.': ('kind', 'hund', '_sehen_v_n-a-haben_rel', 'ARG2'),
    'Vater und Mutter schlafen.': ('vater', 'mutter', '_schlafen_v_n-haben_rel', 'ARG1'),
    'Er bezahlt Lieferung und Aufbau.': ('lieferung', 'aufbau', '_bezahlen_v_n-a-haben_rel', 'ARG2'),
    'Er braucht Beratung und Belieferung.': ('beratung', 'belieferung', '_brauchen_v_n-a-haben_rel', 'ARG2'),
}
POSITIVE = [
    'Er lebt mit Frau und Kindern.', 'Er kommt mit Kindern und Frau.',
    'Er kommt mit Freunden und Familie.', 'Er kommt mit Familie und Freunden.',
    'Er wohnt bei Mutter und Kindern.', 'Er spricht mit Eltern und Kind.',
    'Er kommt mit Vater und Söhnen.', 'Er kommt mit Söhnen und Vater.',
    'Er sieht Eltern und Kind.', 'Er prüft Herz und Nieren.',
    'Er sorgt für Kind und Hund.', 'Er kommt mit Kind und Hund.', 'Mann und Frau schlafen.',
    'Er hilft Vater und Sohn.', 'Er sieht Mutter und Tochter.', 'Mutter und Kind schlafen.',
    'Sie hilft Mann und Jungen.', 'Er hilft Jungen und Mutter.', 'Er verkauft Haus und Garten.',
    'Sie wird von Mann und Frau gesehen.', 'Der Besuch von Vater und Mutter ist schön.',
    'Er schläft mit Frau und Kind.', 'Der Preis für Lieferung und Aufbau ist hoch.',
    'Hund und Katze schlafen.', 'Buch und Stift liegen hier.', 'Er geht mit Kind und Kegel.',
]
NEGATIVE = [
    'Mutter und Kinder schläft.', 'Mutter und Kinder schlaft.',
    'Er lebt mit Frau und Kinder.', 'Er kommt mit Kinder und Frau.',
    'Er hilft Mutter und Kinder.', 'Er hilft Kinder und Mutter.',
    'Er sieht Mutter und Kindern.', 'Er sieht Kindern und Mutter.',
    'Er hilft Kindern und Junge.', 'Er hilft Junge und Kindern.',
    'Kind und Hund schläft.', 'Vater und Mutter schläft.', 'Hund schläft.', 'Vater schläft.',
    'Er sieht Hund.', 'Er sieht den Hund und Katze.', 'Er sieht Hund und die Katze.',
    'Er sieht Vater und den Sohn.', 'Er sieht die Mutter und Sohn.', 'Er sieht Junge und Hund.',
    'Er hilft Mutter und Junge.', 'Er hilft Junge und Mutter.', 'Sie hilft Mann und Junge.',
    'Er spielt mit Junge und Hund.', 'Hund, und Katze schlafen.', 'Die Lieferung und Aufbau sind teuer.',
]
# These have ordinary analyses. Count them too, so bare pairs cannot shadow them.
CONTROL = {
    'Mütter und Kinder schlafen.': 1, 'Er hilft Müttern und Kindern.': 1,
    'Er kommt mit Kindern und Eltern.': 1, 'Er liest Bücher und Zeitungen.': 1,
    'Er kommt mit Kindern und einer Frau.': 1,
    'Er sieht den Hund und die Katze.': 1, 'Die Beratung und der Aufbau sind teuer.': 1,
    'Er braucht die Beratung und die Belieferung.': 2, 'Er braucht Hilfe und Beratung.': 2,
    'Er braucht Beratung und Hilfe.': 2, 'Er trinkt Wasser und Wein.': 2,
    'Männer und Frauen schlafen.': 1, 'Er sah Frauen, Männer und Kinder.': 2,
    'Die Mutter und der Sohn schlafen.': 1, 'Er ist Vater.': 1, 'Sie ist Mutter.': 1,
    'Er ist Lehrer und Vater.': 2,
}
SENTENCES = list(LINKS) + POSITIVE + NEGATIVE + list(CONTROL)


def paired(mrs, left, right, verb, slot):
    coord = '_und_coord_rel'
    names = [f'_{left}_n_rel', f'_{right}_n_rel', coord]
    if not linked(mrs, verb, slot, coord) or not all(quantified(mrs, n) for n in names):
        return False
    indices = [re.search(re.escape(n) + r'"<[^>]+> LBL: h\d+ ARG0: (x\d+)', mrs)[1] for n in names]
    left_index, right_index, group = indices
    # The number feature is printed at the first mention of the group,
    # sometimes on the verb rather than the conjunction.
    return (len(set(indices)) == 3 and
            re.search(rf'\b{group} \[ x [^]]*NUM: pl\b', mrs) and
            re.search(rf'"{coord}"<[^>]+> LBL: h\d+ ARG0: {group}\b[^>]*?'
                      rf'L-INDEX: {left_index}\b[^>]*?R-INDEX: {right_index}\b', mrs, re.I))


def check(rows):
    for text, readings in zip(SENTENCES, rows):
        pair = [r for r in readings if ' und-bare-pair ' in r]
        if text in CONTROL:
            if pair or len(readings) != CONTROL[text]:
                yield f'{text} Expected {CONTROL[text]} ordinary readings, got {len(readings)} ({len(pair)} pairs).'
        elif text in NEGATIVE:
            if readings:
                yield f'{text} Unexpected analysis.'
        elif not pair:
            yield f'{text} Missing bare pair.'
        elif text in LINKS and not all(paired(r.split(' ; ')[0], *LINKS[text]) for r in pair):
            yield f'{text} Check conjunct indices, group agreement and quantifier scope.'
