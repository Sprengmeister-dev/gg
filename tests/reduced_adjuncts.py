"""Attribution, implicit modal conditions and the source interpretation of nach."""
from coord_root import SENTENCE_ROOTS
from coord_series import predicates
from fronted_sources import reported

REPORTS = {
    f'Wie {part}{comma} schläft der Mann.': f'_{predicate}_v_n-h-haben_rel'
    for part, predicate in [
        ('gesagt', 'sagen'), ('berichtet', 'berichten'), ('erwartet', 'erwarten'),
        ('vermeldet', 'vermelden'), ('bereits berichtet', 'berichten'),
        ('von der Polizei berichtet', 'berichten'),
    ] for comma in ['', ',']
}
CONDITIONS = [f'{link} {adj}{comma} kommt er.' for link in ('Wenn', 'Falls')
              for adj in ('möglich', 'nötig', 'erforderlich', 'notwendig')
              for comma in ('', ',')]
SOURCE = {
    f'{phrase} nach schläft der Mann.': f'_{noun}_n_rel'
    for phrase, noun in [('Meiner Meinung', 'meinung'), ('Seiner Ansicht', 'ansicht'),
                         ('Unserer Auffassung', 'auffassung'), ('Meinem Eindruck', 'eindruck'),
                         ('Ihrer eigenen Aussage', 'aussage'), ('Seinen Angaben', 'angabe'),
                         ('Unserer Einschätzung', 'einschätzung'), ('Dem Gesetz', 'gesetz'),
                         ('Dem Anschein', 'anschein'), ('Dem Bericht', 'bericht'),
                         ('Der Meinung der Frau', 'meinung')]
}
TRANSFER = [f'Er hat ihm {part}, dass er kommt.'
            for part in ('angeboten', 'ausgerichtet', 'vorgeschrieben', 'mitgeteilt')]
CONTROLS = [
    *TRANSFER, 'Sie hat der Polizei mitgeteilt, dass er kommt.',
    'Er hat der Frau die Nachricht mitgeteilt.', 'Er teilt den Kuchen mit ihr.',
    'Er hat den Plan so laut mitgeteilt, dass alle ihn hören.',
    'Er teilt den Kuchen so, dass alle etwas bekommen.',
    'Wie der Polizei mitgeteilt, schläft der Mann.', 'Wie ihm mitgeteilt, schläft der Mann.',
    'Wie dem Mann gesagt, schläft sie.', 'Wie der Polizei berichtet, schläft der Mann.',
    'Er teilt dem Mann mit, dass sie kommt.', 'Er hat ihm mitgeteilt, dass sie kommt.',
    'Er hat ihm zugetraut, dass er kommt.', 'Er hat ihm nachgesagt, dass er kommt.',
    'Wie angekündigt, schläft der Mann.', 'Wie befürchtet schläft der Mann.',
    'Wie schon angekündigt, schläft der Mann.', 'Wie vereinbart, schläft der Mann.',
    'Wie er berichtet, schläft der Mann.', 'Wie es heißt, schläft der Mann.',
    'Wenn möglich, sollte er kommen.', 'Wenn möglich, hilft er der Frau.',
    'Wenn es möglich ist, kommt er.', 'Wenn er kommt, schläft sie.',
    'Der Polizei zufolge schläft der Mann.', 'Nach seiner Ansicht ist er krank.',
    'Er ist meiner Meinung nach krank.', 'Nach dem Essen schläft der Mann.',
    'Sie geht nach Berlin.', 'Er fragt nach dem Mann.', 'Er ist wie gesagt krank.',
]
BAD = [
    *(s.replace(' ihm ', ' ihn ') for s in TRANSFER),
    'Er teilt den Mann mit, dass sie kommt.', 'Er teilt ihn mit, dass sie kommt.',
    'Sie hat die Polizei mitgeteilt, dass er kommt.',
    'Wie die Polizei mitgeteilt, schläft der Mann.', 'Wie ihn mitgeteilt, schläft der Mann.',
    'Wie den Mann gesagt, schläft sie.', 'Wie er mitgeteilt, schläft der Mann.',
    'Wie die Polizei mitgeteilt kommt er.', 'Er hat ihn zugetraut, dass er kommt.',
    'Er hat ihn nachgesagt, dass er kommt.',
    'Wie er erwartet schläft der Mann.', 'Wie er berichtet schläft der Mann.',
    'Wie die Polizei berichtet schläft der Mann.', 'Wie er gesagt, schläft der Mann.',
    'Wie er gesagt schläft der Mann.', 'Wie gesagt, der Mann schläft.',
    'Wie gesagt: schläft der Mann.', 'Wie gesagt; schläft der Mann.',
    'Wie sagen, schläft der Mann.', 'Wie geschlafen, schläft der Mann.',
    'Wie getanzt, schläft der Mann.', 'Wie geöffnet, schläft der Mann.',
    'Wie gefragt, schläft der Mann.', 'Wie erwartet, schlafen der Mann.',
    'Wie erwartet, schläft den Mann.', 'Wenn möglich, hilft er die Frau.',
    'Wenn möglich, die Frau kommt.', 'Wenn möglich: kommt er.', 'Wenn möglich; kommt er.',
    'Wenn, möglich, kommt er.', 'Wenn möglicher, kommt er.', 'Wenn möglich, kommen er.',
    'Wenn möglich kommt.', 'Wenn möglich kommt er', 'Wenn schlafen, kommt er.',
    'Wenn geschlafen, kommt er.', 'Wenn teuer kommt er.', 'Weil möglich kommt er.',
    'Wenn er nötig, kommt er.', 'Wenn er kommt schläft sie.', 'Wenn es möglich ist kommt er.',
    'Die Meinung nach schläft der Mann.', 'Meine Meinung nach schläft der Mann.',
    'Meinen Meinung nach schläft der Mann.', 'Meiner Meinung nach schlafen der Mann.',
    'Dem Tisch nach schläft der Mann.', 'Dem Mann nach schläft der Mann.',
    'Der Frau nach schläft der Mann.', 'Ihm nach schläft der Mann.',
    'Meiner Meinung nach, schläft der Mann.',
]
SENTENCES = [*REPORTS, *CONDITIONS, *SOURCE, *CONTROLS, *BAD]


def associated(text, r):
    if text in REPORTS:
        return ' reduced-attribution ' in r and reported(r, REPORTS[text])
    eps = {p['name']: p for p in predicates(r)}
    if text in SOURCE:
        source = eps.get('_nach_p_basis_rel', {})
        return bool(source and source['ARG1'] == eps['_schlafen_v_n-haben_rel']['ARG0']
                    and source['ARG2'] == eps.get(SOURCE[text], {}).get('ARG0'))
    linker, adj = text.lower().replace(',', '').split()[:2]
    cond = eps.get(f'_{linker}_x_rel', {})
    prop = eps.get(f'_{adj}_a_rel', {})
    event = eps.get('_kommen_v_n-sein_rel', {}).get('ARG0')
    pro = eps.get('condition_anaphora_rel', {})
    return bool(cond and prop and event and pro and cond['ARG1'] == pro['ARG1'] == event
                and prop['ARG1'] == pro['ARG0'] and f"{cond['ARG2']} qeq {prop['LBL']}" in r)


def run(parse, ace, image):
    rows = parse(ace, image, SENTENCES, roots=SENTENCE_ROOTS, trees=True)
    for text, readings in zip(SENTENCES, rows):
        if text in BAD:
            if readings:
                yield f'Unlicensed reduction or source in {text}'
        elif not readings:
            yield f'Missing adjunct in {text}'
        elif text not in CONTROLS and not any(associated(text, r) for r in readings):
            yield f'Missing source or condition link in {text}'
        elif text.startswith(('Wie er ', 'Wie es ')) and any(' reduced-attribution ' in r for r in readings):
            yield f'Finite source reanalysed as participle in {text}'
