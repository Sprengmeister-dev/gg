"""The same stem boundary determines infinitive and present plural."""
from pathlib import Path

from coord_root import SENTENCE_ROOTS

TABLE = Path(__file__).resolve().parents[1] / 'vx-infinitive.tab'
FORMS = {
    'bescheren': ('Wir bescheren ihm Freude.', 'beschern'),
    'beschweren': ('Sie beschweren sich.', 'beschwern'),
    'beseelen': ('Die Gedanken beseelen ihn.', 'beseeln'),
    'erschweren': ('Sie erschweren die Arbeit.', 'erschwern'),
    'leeren': ('Wir leeren das Glas.', 'leern'),
    'scheren': ('Sie scheren sich fort.', 'schern'),
    'schwelen': ('Die Konflikte schwelen.', 'schweln'),
    'feiern': ('Wir feiern.', 'feieren'),
    'verschleiern': ('Sie verschleiern die Wahrheit.', 'verschleieren'),
}
GOOD = [text for text, _ in FORMS.values()]
BAD = [text.replace(form, other) for form, (text, other) in FORMS.items()]
BAD.extend(['Er feiern.', 'Ihr feiern.', 'Er lächeln.', 'Er lächelt den Mann.',
            'Er muss feieren.', 'Wir lächelen.', 'Er will leern.'])
KEEP = ['Er feiert.', 'Er will feiern.', 'Sie feierten.', 'Die Kinder feiern.',
        'Sie lächeln.', 'Er lächelt über den Witz.', 'Er lächelt den Mann an.',
        'Wir wollen das Glas leeren.', 'Wir wandern.', 'Sie jubeln.', 'Sie klettern.']
SENTENCES = GOOD + BAD + KEEP


def run(parse, ace, image):
    rows = [line.split() for line in TABLE.read_text().splitlines()]
    def spellings(rule):
        return {(row[0], row[2]) for row in rows if len(row) == 3 and row[1] == rule}

    infinitives = spellings('vx-sup-bare_suffix')
    if infinitives != spellings('vx-pres-pl-1-3_suffix') or set(FORMS) != {w for w, _ in infinitives}:
        yield 'Review present and infinitive forms together for these regular stems.'
    analyses = parse(ace, image, SENTENCES, trees=True, roots=SENTENCE_ROOTS)
    for text, readings in zip(SENTENCES, analyses):
        if text in BAD:
            if readings:
                yield f'Unexpected spelling or agreement in {text}'
        elif text in GOOD:
            if not any(' vx-pres-pl-1-3_suffix_infl_rule ' in r and 'TENSE: pres' in r for r in readings):
                yield f'Missing present plural in {text}'
        elif not readings:
            yield f'Lost regular paradigm or valence in {text}'
