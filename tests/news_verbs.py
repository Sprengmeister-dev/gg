"""Verb forms, argument realization, separability, and substance readings."""
from pathlib import Path
from questions import linked


PARADIGMS = {}
for row in (Path(__file__).with_suffix('.tsv')).read_text(encoding='utf8').splitlines():
    pred, *forms = row.split('\t')
    assert len(forms) >= 3 and pred.startswith('_')
    for text in forms:
        assert text not in PARADIGMS
        PARADIGMS[text] = pred

PARADIGMS['Der Stream beginnt.'] = '_stream_n_rel'
PARADIGMS['Die Streams beginnen.'] = '_stream_n_rel'

# The historical attachment.tsv records a gap for the regular transitive
# participle. Bound the current ambiguity and check the intended analysis
# independently. The two NPs have syncretic case and the PP can attach low.
HANG = 'Peter hat das Bild an die Wand gehängt.'
ATTACHMENT_COUNTS = {HANG: 8}

ROLES = {
    'Der Verlag hat das Buch herausgebracht.': ('_heraus+bringen_v_n-a-haben_rel', 'ARG2', '_buch_n_rel'),
    'Er sagt, dass sie das Buch herausbringt.': ('_heraus+bringen_v_n-a-haben_rel', 'ARG2', '_buch_n_rel'),
    'Er bringt das Buch heraus.': ('_heraus+bringen_v_n-a-haben_rel', 'ARG2', '_buch_n_rel'),
    'Das Buch wurde herausgebracht.': ('_heraus+bringen_v_n-a-haben_rel', 'ARG2', '_buch_n_rel'),
    'Er fordert das Geld zurück.': ('_zurück+fordern_v_n-a-haben_rel', 'ARG2', '_geld_n_rel'),
    'Er hat den Wein verkostet.': ('_verkosten_v_n-a-haben_rel', 'ARG2', '_wein_n_rel'),
    'Er hat den Mann interviewt.': ('_interviewen_v_n-a-haben_rel', 'ARG2', '_mann_n_rel'),
    'Er hat die Frau beglückwünscht.': ('_beglückwünschen_v_n-a-haben_rel', 'ARG2', '_frau_n_rel'),
    'Peter hängte das Bild an die Wand.': ('_hängen_v_n-a-haben_rel', 'ARG2', '_bild_n_rel'),
    'Er vertraut das Geld dem Mann an.': ('_an+vertrauen_v_n-a-d-haben_rel', 'ARG3', '_mann_n_rel'),
    'Er vertraut dem Mann das Geld an.': ('_an+vertrauen_v_n-a-d-haben_rel', 'ARG2', '_geld_n_rel'),
    'Er hat dem Mann das Geld anvertraut.': ('_an+vertrauen_v_n-a-d-haben_rel', 'ARG3', '_mann_n_rel'),
    'Er spricht der Frau das Geld zu.': ('_zu+sprechen_v_n-a-d-haben_rel', 'ARG3', '_frau_n_rel'),
    'Er fügt dem Mann einen Schaden zu.': ('_zu+fügen_v_n-a-d-haben_rel', 'ARG2', '_schaden_n_rel'),
    'Er sichert der Frau den Erfolg zu.': ('_zu+sichern_v_n-a-d-haben_rel', 'ARG3', '_frau_n_rel'),
    'Er lastet der Frau den Fehler an.': ('_an+lasten-w4994bb1c5f_v_n-a-d-haben_rel', 'ARG3', '_frau_n_rel'),
    'Er hat die Regel angewendet.': ('_an+wenden_v_n-a-haben_rel', 'ARG2', '_regel_n_rel'),
    'Er hat die Regel angewandt.': ('_an+wenden_v_n-a-haben_rel', 'ARG2', '_regel_n_rel'),
    'Er hängte den Mantel auf.': ('_auf+hängen_v_n-a-haben_rel', 'ARG2', '_mantel_n_rel'),
}
NAMES = {'Peter schreibt auf Twitter.': 'Twitter', 'Er benutzt Twitter.': 'Twitter',
         'Er sieht Nord Stream.': 'Nord Stream'}
CONTROLS = [
    HANG, 'Das Bild hat an der Wand gehangen.',
    'Die Bauern schlafen.', 'Er wohnt in Bayern.', 'Er wohnt in Baden.',
    'Das Kind ist in Bremen.', 'Der Ern ist alt.', 'Der En schläft.',
    'Er arbeitet mit den Lehrern.', 'Peter twittert.',
    'Er hat den Mantel aufgehängt.', 'Er hängte den Mantel an die Wand.',
    'Der Mantel hing an der Wand.', 'Der Mantel hat an der Wand gehangen.',
    'Er hat den Mantel an die Wand gehängt.', 'Er hat die Regel angewandt.',
    'Er vertraut es ihm an.', 'Er sichert das Geld zu.', 'Er lastet die Schuld an.',
    'Die Bank wurde überfallen.', 'Er sagt, dass er die Untersuchung anordnet.',
    'Er versucht, die Untersuchung anzuordnen.', 'Die Untersuchung wurde angeordnet.',
    'Er ist dem Verein beigetreten.', 'Er sagt, dass er den Hund anschreit.',
    'Peter sagt der Deutschen Presse-Agentur: „Ich schlafe.“',
    'Er sagt der Deutschen Presse-Agentur, dass er schläft.',
]
MATERIAL = {
    'Holz brennt.': 'holz', 'Er kauft Holz.': 'holz', 'Er arbeitet mit Holz.': 'holz',
    'Die Hölzer sind teuer.': 'holz', 'Er arbeitet mit den Hölzern.': 'holz',
    'Die Töpfe sind aus Ton.': 'ton-substance', 'Die Vase ist aus Bronze.': 'bronze-substance',
    'Die Töne sind laut.': 'ton', 'Die Steine sind teuer.': 'stein',
    'Das Hemd ist aus Seide.': 'seide', 'Er kauft Wolle.': 'wolle-substance',
    'Die Brücke ist aus Sandstein.': 'sandstein', 'Die Figur ist aus Plastik.': 'plastik-substance',
}
for noun in ('Beton Samt Pappe Stein Keramik Graphit Kork Granulat Stahlbeton '
             'Schaumstoff Pappmaché Kautschuk Cellulose').split():
    MATERIAL[f'Das Haus ist aus {noun}.'] = noun.lower()+'-substance'
for noun in ['Baumwolle', 'Leder', 'Asbest', 'Kunststoff']:
    MATERIAL[f'Er arbeitet mit {noun}.'] = noun.lower()
NEG = [
    'Er hat das Buch herausgebringt.', 'Er hat das Buch geherausbracht.',
    'Er herausbringt das Buch.', 'Er bringt dem Buch heraus.',
    'Er hat dem Mann interviewt.', 'Er hat interviewtet.', 'Er interviewt dem Mann.',
    'Er hat den Wein geverkostet.',
    'Er hat die Frau gebeglückwünscht.', 'Er hat den Preis gegalisiert.',
    'Er hat den Plan gesabotiert.', 'Er hat das Geld geumverteilt.',
    'Er hat ausgegerutscht.', 'Er hat ausgerutscht.',
    'Der Mann hat geeinnickt.', 'Er ist gejobbt.',
    'Er hat den Mann gesprintet.', 'Er ist die Frau interviewt.',
    'Peter hing das Bild an die Wand.', 'Peter hat das Bild an die Wand gehangen.',
    'Das Bild hat an der Wand gehängt.',
    'Er benutzt twitter.', 'Er sieht den stream.', 'Er sieht nord Stream.',
    'Er sieht Nord stream.', 'Er arbeitet mit den Holzern.', 'Er hilft den Lehreren.',
    'Er hat die Bank übergefallen.', 'Er überfallt die Bank.', 'Er überfallte die Bank.',
    'Er hat überfallen.', 'Er fiel die Bank über.', 'Er hat den Mann geumfahren.',
    'Er hat den Mann umgefahrt.', 'Er ist den Mann umgefahren.',
    'Er hat die Untersuchung geanordnet.', 'Er anordnet die Untersuchung.',
    'Er hing den Mantel auf.', 'Er hat den Mantel aufgehangen.',
    'Er hat dem Verein beigetreten.', 'Er tritt den Verein bei.',
    'Er hat den Film gestreamtet.', 'Er geduldet.', 'Er geduldet den Mann.',
    'Er hat geduldet.', 'Er hat eingeschritten.', 'Der Zug hat entgleist.',
    'Er hat das untergelassen.', 'Er hat den Hund angeschreit.',
    'Der Holz ist teuer.', 'Die Holz ist teuer.', 'Das Haus ist aus Stuhl.',
    'Das Haus ist aus Tisch.', 'Der Tisch ist aus Buch.', 'Das Haus ist aus Mann.',
    'Das Haus ist aus Holzern.', 'Er arbeitet mit den Hölzer.',
]
SENTENCES = list(dict.fromkeys([*PARADIGMS, *ROLES, *NAMES, *CONTROLS, *MATERIAL, *NEG]))


def check(rows):
    for text, readings in zip(SENTENCES, rows):
        if text in NEG:
            if readings:
                yield f'{text} Unexpected acceptance.'
            continue
        if not readings:
            yield f'{text} Missing analysis.'
            continue
        if text == HANG and not any(
                '"_haben_v_n-a-haben_rel"' not in r and
                linked(r, '_hängen_v_n-a-haben_rel', 'ARG2', '_bild_n_rel') and
                linked(r, '_an_p_dir_rel', 'ARG1', '_hängen_v_n-a-haben_rel') and
                linked(r, '_an_p_dir_rel', 'ARG2', '_wand_n_rel') for r in readings):
            yield f'{text} Missing perfect with object and goal.'
        if text in NAMES and not any(f'CARG: "{NAMES[text]}"' in r for r in readings):
            yield f'{text} Missing name {NAMES[text]}.'
        if text in PARADIGMS and not any(f'"{PARADIGMS[text]}"' in r for r in readings):
            yield f'{text} Missing verb sense {PARADIGMS[text]}.'
        if text in ROLES and not any(linked(r, *ROLES[text]) for r in readings):
            yield f'{text} Wrong argument realization.'
        if text in MATERIAL and not any(f'"_{MATERIAL[text]}_n_rel"' in r for r in readings):
            yield f'{text} Missing nominal reading.'
        if text in ('Er hat das Haus umfahren.', 'Er hat die Gefahr erahnt.',
                    'Er hat den Mann interviewt.', 'Er hat den Wein verkostet.',
                    'Er hat die Frau beglückwünscht.', 'Er hat den Lehrer geduzt.',
                    'Er hat die Stadt durchquert.') and any(
                '"_haben_v_n-a-haben_rel"' in r for r in readings):
            yield f'{text} Object state inferred without evidence.'
