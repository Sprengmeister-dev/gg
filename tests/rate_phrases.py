"""Counted units, conditions, accompaniment and government in complex Ps."""
from coord_root import SENTENCE_ROOTS
from questions import linked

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
GOOD = ['Je nach Bedarf kommen sie.', 'Er kommt je nach Alter.',
        'Er kommt je nach den Umständen.', 'Er bezahlt je drei Euro.',
        'Er arbeitet im Einklang mit dem Gesetz.', 'Er zahlt zehn Euro pro Woche.',
        'Er bringt die Frau mit dem Unfall in Zusammenhang.']
BAD = [
    'Er zahlt zehn Euro je die Aktie.', 'Er zahlt zehn Euro je dem Mann.',
    'Er kommt je nach der Mann.', 'Er kommt je nach den Mann.',
    'Er kommt je Nach dem Wetter.', 'Er kommt je nach dem.',
    'Er arbeitet in Einklang mit den Mann.', 'Er kommt in begleitung der Frau.',
    'Er kommt in Begleitung den Mann.', 'Er kommt in Begleitung von den Mann.',
    'Er kommt in zusammenhang mit der Arbeit.', 'Er kommt in Zusammenhang Mit der Arbeit.',
    'Er kommt in Zusammenhang mit die Arbeit.',
]
SENTENCES = [*TARGETS, *GOOD, *BAD]


def run(parse, ace, image):
    rows = parse(ace, image, SENTENCES, roots=SENTENCE_ROOTS, trees=True)
    for text, readings in zip(SENTENCES, rows):
        if text in BAD:
            if readings:
                yield f'Unexpected analysis: {text}'
        elif text in TARGETS:
            prep, noun = TARGETS[text]
            selected = [r for r in readings if prep in r]
            if not selected or not all(linked(r, prep, 'ARG2', noun) for r in selected):
                yield f'Missing or incorrect complement of {prep}: {text}'
        elif not readings:
            yield f'Lost control: {text}'
