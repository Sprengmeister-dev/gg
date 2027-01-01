"""Pseudopartitives, agreement alternatives and beneficiary controls."""
from questions import linked

MEASURES = {
    'Er hat zwei Esslöffel Maisstärke.': ('esslöffel', 'maisstärke'),
    'Er hat zwei Teelöffel Zucker.': ('teelöffel', 'zucker'),
    'Er hat drei Löffel Zucker.': ('löffel', 'zucker'),
    'Er hat einen Esslöffel Maisstärke.': ('esslöffel', 'maisstärke'),
    'Er hat ein Paar Schuhe.': ('paar', 'schuh'),
    'Er kauft zwei Paar Schuhe.': ('paar', 'schuh'),
    'Er kauft ein Paar rote Schuhe.': ('paar', 'schuh'),
    'Er kauft ein Stück Kuchen.': ('stück', 'kuchen'),
    'Er hat zwei Kilo Kartoffeln.': ('kilo', 'kartoffel'),
    'Er kauft fünf Kilo Kartoffeln.': ('kilo', 'kartoffel'),
    'Er hat 20 Kilo Kartoffeln.': ('kilo', 'kartoffel'),
    'Er hat ein Kilo Äpfel.': ('kilo', 'apfel'),
    'Er kauft 20 Gramm Zucker.': ('gramm', 'zucker'),
    'Er kauft 500 Gramm Mehl.': ('gramm', 'mehl'),
    'Er hat 20 Kilogramm Mehl.': ('kilogramm', 'mehl'),
    'Er hat 3 Liter Milch.': ('liter', 'milch'),
    'Er hat 5 Liter kaltes Wasser.': ('liter', 'wasser'),
    'Er trinkt zwei Gläser Wasser.': ('glas-thing', 'wasser'),
    'Er hat zwei Tassen Kaffee.': ('tasse', 'kaffee'),
    'Er kauft drei Flaschen Wein.': ('flasche', 'wein'),
    'Er hat zwei Millionen Menschen gesehen.': ('million', 'mensch'),
    'Er hilft zwei Millionen Kindern.': ('million', 'kind'),
    'Er hat mehr als eine Million Bücher.': ('million', 'buch'),
    'Er hat mehr als zwei Millionen Bücher.': ('million', 'buch'),
    'Er sieht Millionen Kinder.': ('million', 'kind'),
    'Er hat eine Milliarde Kinder.': ('milliarde', 'kind'),
    'Er kauft dem Mann zwei Kilo Kartoffeln.': ('kilo', 'kartoffel'),
    'Er kauft den Kindern zwei Paar Schuhe.': ('paar', 'schuh'),
}
VALID = [
    'Er hat 20 Gramm Gold.', 'Er hat zwei Liter Öl.', 'Er hat zwei Kilo Sand.',
    'Er kauft Berlin das Land.', 'Er kauft der Stadt das Land.', 'Er kauft dem Verein das Auto.',
    'Ein Paar Schuhe ist schön.', 'Ein Paar Schuhe sind schön.',
    'Ein Paar rote Schuhe ist teuer.', 'Ein Paar rote Schuhe sind teuer.',
    'Zwei Paar Schuhe sind teuer.', 'Er hat ein paar Schuhe.',
    'Eine Million Menschen schläft.', 'Eine Million Menschen schlafen.',
    'Zwei Millionen Menschen schlafen.', 'Er hat Millionen Euro.',
    'Zwei Gläser Wasser sind kalt.', 'Zwei Gläser Wasser ist kalt.',
    'Er arbeitet mit zwei Litern kaltem Wasser.', 'Er arbeitet mit einem Kilo roter Äpfel.',
    'Er kauft der Frau den Wagen.', 'Er kauft den Kindern Schuhe.',
    'Er kauft dem Hund ein Spielzeug.', 'Er kauft ihr ein Buch.',
    'Er verkauft der Firma ein Auto.', 'Er verkauft dem Mann eine Uhr.',
    'Er kauft zwei Wasser.', 'Die beiden Paare schlafen.',
]
INVALID = [
    'Er hat zwei Gläser Hoffnung.', 'Er hat zwei Liter Freiheit.',
    'Er hat ein Kilo Freiheit.', 'Er kauft ein Kilo Jugendhaft.',
    'Er zahlt drei, Millionen Bücher.', 'Er zahlt drei, Tausend Euro.',
    'Er hat zwei Esslöffel Bücher.', 'Er hat drei Teelöffel Bücher.',
    'Er hat ein Buch Wasser.', 'Er hat ein Glas Bücher.', 'Er hat 20 Grad Kartoffeln.',
    'Er kauft zwei Flasche Wein.', 'Er hat ein Paar Wasser.', 'Er hat ein Paar Schuh.',
    'Er kauft ein Paar roten Schuhe.', 'Er hat 20 Kilo den Kartoffeln.',
    'Er arbeitet mit zwei Litern kaltes Wasser.', 'Er hat zwei Gläser kalten Wasser.',
    'Zwei Millionen Menschen schläft.', 'Zwei Paar Schuhe ist teuer.',
    'Er hilft zwei Millionen Kinder.', 'Er sieht zwei Millionen Kindern.',
    'Er hat eine Millionen Bücher.', 'Er hat zwei Million Bücher.',
    'Er hat eine Million Buch.', 'Er hat eine Million diese Bücher.',
]
COMMA = 'Er hat 20 Kilo, Kartoffeln.'
SENTENCES = [*MEASURES, *VALID, *INVALID, COMMA]


def check(rows):
    for text, readings in zip(SENTENCES, rows):
        if text == COMMA:
            if any('weight-count' in row for row in readings):
                yield f'{text} Measure across punctuation.'
            continue
        if bool(readings) != (text not in INVALID):
            yield f'{text} Unexpected acceptability.'
        if text not in MEASURES:
            continue
        measure, content = (f'_{n}_n_rel' for n in MEASURES[text])
        matching = [r for r in readings if linked(r, 'unspec_mod_rel', 'ARG1', content)
                    and linked(r, 'unspec_mod_rel', 'ARG2', measure)]
        if not matching:
            yield f'{text} Missing link from content to measure.'
        if text.startswith('Er kauft '):
            recipient = ('_mann_n_rel' if 'dem Mann' in text else
                         '_kind_n_rel' if 'den Kindern' in text else None)
            if recipient:
                if not any(linked(r, '_kaufen_v_n-a-d-haben_rel', 'ARG3', recipient)
                           and linked(r, '_kaufen_v_n-a-d-haben_rel', 'ARG2', content)
                           for r in matching):
                    yield f'{text} Recipient or theme lost.'
            elif any('_kaufen_v_n-a-d-haben_rel' in r for r in readings):
                yield f'{text} Spurious recipient.'
