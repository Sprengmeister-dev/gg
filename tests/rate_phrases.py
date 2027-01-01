"""Counted units, conditions, accompaniment and government in complex Ps."""
from coord_root import SENTENCE_ROOTS
from questions import linked

RATIOS = {
    f'Er zahlt drei Euro {prep} 100 {unit}.': (relation, '_kilometer_n_rel')
    for prep, relation in [('je', '_je_p_rate_rel'), ('pro', '_pro_p_rel')]
    for unit in ('Kilometer', 'Kilometern')
}
RATIOS.update({
    'Er zahlt drei Euro je zehn Liter.': ('_je_p_rate_rel', '_liter_n_rel'),
    'Er zahlt drei Euro pro zehn Liter.': ('_pro_p_rel', '_liter_n_rel'),
    'Er zahlt drei Euro je zwei Kinder.': ('_je_p_rate_rel', '_kind_n_rel'),
    'Er zahlt drei Euro je zwei Kindern.': ('_je_p_rate_rel', '_kind_n_rel'),
})
DATA = ['Drei Sekunden je 512 Bit sind erforderlich.',
        'Drei Sekunden je 512 Bits sind erforderlich.',
        'Im Anschluss seien durchschnittlich weitere 30 Sekunden je 512 Bit an abgegriffenen Daten erforderlich.']
TARGETS = {
    'Er zahlt zehn Euro je Aktie.': ('_je_p_rate_rel', '_aktie_n_rel'),
    'Der Preis je Aktie ist hoch.': ('_je_p_rate_rel', '_aktie_n_rel'),
    'Er zahlt zehn Euro je Kind.': ('_je_p_rate_rel', '_kind_n_rel'),
    'Er zahlt zehn Euro je Person.': ('_je_p_rate_rel', '_person-n_n_rel'),
    'Er zahlt zehn Euro je Woche.': ('_je_p_rate_rel', '_woche_n_rel'),
    'Er kommt je nach Wetter.': ('_je+nach_p_condition_rel', '_wetter_n_rel'),
    'Er kommt je nach dem Wetter.': ('_je+nach_p_condition_rel', '_wetter_n_rel'),
    'Er kommt je nach der Lage.': ('_je+nach_p_condition_rel', '_lage_n_rel'),
    'Er kommt je nach Bedarf.': ('_je+nach_p_condition_rel', '_bedarf_n_rel'),
    'Er kommt je nach Größe.': ('_je+nach_p_condition_rel', '_größe_n_rel'),
    'Er kommt in Begleitung der Frau.': ('_in+begleitung_p_rel', '_frau_n_rel'),
    'Er kommt in Begleitung von Freunden.': ('_in+begleitung_p_rel', '_freund_n_rel'),
    'Er arbeitet in Einklang mit dem Gesetz.': ('_in+einklang+mit_p_rel', '_gesetz_n_rel'),
    'Er kommt in Zusammenhang mit der Arbeit.': ('_in+zusammenhang+mit_p_rel', '_arbeit_n_rel'),
}
GOOD = ['Die 512 Bit fehlen.', 'Die drei Bit fehlen.', 'Die Bits fehlen.',
        'Er hat ein Bit.', 'Er hat zwei Bit.', 'Er hat zwei Bits.',
        'Er hat 512 Byte.', 'Er hat 512 Bytes.', 'Er hat 512 Gigabyte.',
        'Je nach Bedarf kommen sie.', 'Er kommt je nach Alter.',
        'Er kommt je nach den Umständen.', 'Er bezahlt je drei Euro.',
        'Er arbeitet im Einklang mit dem Gesetz.', 'Er zahlt zehn Euro pro Woche.',
        'Er bringt die Frau mit dem Unfall in Zusammenhang.']
BAD = [
    'Die Bit fehlen.', 'Er hat Bit.', 'Er hat 512 bit.',
    'Er zahlt drei Euro je den Metern.', 'Er zahlt drei Euro je die zehn Kinder.',
    'Er zahlt drei Euro je Kinder.', 'Er zahlt drei Euro je je zehn Meter.',
    'Er zahlt drei Euro je 100.',
    'Er zahlt zehn Euro je die Aktie.', 'Er zahlt zehn Euro je dem Mann.',
    'Er kommt je nach der Mann.', 'Er kommt je nach den Mann.',
    'Er kommt je Nach dem Wetter.', 'Er kommt je nach dem.',
    'Er arbeitet in Einklang mit den Mann.', 'Er kommt in begleitung der Frau.',
    'Er kommt in Begleitung den Mann.', 'Er kommt in Begleitung von den Mann.',
    'Er kommt in zusammenhang mit der Arbeit.', 'Er kommt in Zusammenhang Mit der Arbeit.',
    'Er kommt in Zusammenhang mit die Arbeit.',
]
SENTENCES = [*RATIOS, *DATA, *TARGETS, *GOOD, *BAD]


def run(parse, ace, image):
    rows = parse(ace, image, SENTENCES, roots=SENTENCE_ROOTS, trees=True)
    for text, readings in zip(SENTENCES, rows):
        if text in BAD:
            if readings:
                yield f'Unexpected analysis: {text}'
        elif text in RATIOS or text in DATA:
            if text in DATA:
                prep, unit, numerator = '_je_p_rate_rel', '_bit_n_rel', '_sekunde_n_rel'
            else:
                prep, unit = RATIOS[text]
                numerator = '_euro_n_currency_rel'
            if not any(linked(r, prep, 'ARG1', numerator) and linked(r, prep, 'ARG2', unit)
                       and 'counted-denominator ' in r for r in readings):
                yield f'Missing relation between the two quantities: {text}'
            if any(' n-mod-gen-np ' in r for r in readings):
                yield f'Unmarked quantity parsed as a genitive: {text}'
            if any(' generic_year ' in r or ' duration-subject ' in r for r in readings):
                yield f'Quantity analyzed as a year or a duration content: {text}'
        elif text in TARGETS:
            prep, noun = TARGETS[text]
            selected = [r for r in readings if prep in r]
            if not selected or not all(linked(r, prep, 'ARG2', noun) for r in selected):
                yield f'Missing or incorrect complement of {prep}: {text}'
        elif not readings:
            yield f'Lost control: {text}'
