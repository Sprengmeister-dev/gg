"""Controls for in-context nominal exchanges. These never score coverage."""
import unittest

from news_interventions import exchange, interventions


def token(i, form, pos, feats, h, dep):
    return (str(i), form, form.lower(), pos, '_', feats, str(h), dep)


def span(a, b, head, frame, result='zero'):
    return dict(first=a, last=b, head=head, frame=frame, result=result)


class InContext(unittest.TestCase):
    def setUp(self):
        self.row = dict(text='Die Hunde sehen den Vogel.', tokens=[
            token(1, 'Die', 'DET', '_', 2, 'det'),
            token(2, 'Hunde', 'NOUN', 'Number=Plur', 3, 'nsubj'),
            token(3, 'sehen', 'VERB', '_', 0, 'root'),
            token(4, 'den', 'DET', '_', 5, 'det'),
            token(5, 'Vogel', 'NOUN', 'Gender=Masc|Number=Sing', 3, 'obj'),
            token(6, '.', 'PUNCT', '_', 3, 'punct')])

    def test_disjoint(self):
        spans = [span(0, 9, 2, 'Nom'), span(16, 25, 5, 'Acc', 'ok')]
        pairs = list(interventions(self.row, spans))
        self.assertEqual([(p['arm'], p['text']) for p in pairs], [
            ('target', 'Die Kinder sehen den Vogel.'),
            ('control', 'Die Hunde sehen den Mann.')])
        self.assertEqual(self.row['text'], 'Die Hunde sehen den Vogel.')

    def test_overlap_and_missing(self):
        spans = [span(0, 9, 2, 'Nom'), span(4, 9, 2, 'Nom', 'ok')]
        self.assertEqual([p['arm'] for p in interventions(self.row, spans)], ['target'])
        self.assertEqual(list(interventions(self.row, spans[1:])), [])
        self.assertIsNone(exchange(self.row, span(0, 9, 5, 'Acc')))

    def test_contraction(self):
        row = dict(text='Er lebt im Wald.', tokens=[
            token(1, 'Er', 'PRON', '_', 2, 'nsubj'),
            token(2, 'lebt', 'VERB', '_', 0, 'root'),
            token('3-4', 'im', '_', '_', 0, '_'),
            token(3, 'in', 'ADP', '_', 5, 'case'),
            token(4, 'dem', 'DET', 'Case=Dat|Gender=Masc', 5, 'det'),
            token(5, 'Wald', 'NOUN', 'Number=Sing', 2, 'obl'),
            token(6, '.', 'PUNCT', '_', 2, 'punct')])
        self.assertEqual(exchange(row, span(8, 15, 5, 'PP')), 'Er lebt im Mann.')
