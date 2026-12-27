"""Only diagnostic strings change, including when a clause is fronted."""
import unittest

from news_clauses import diagnostics


def examples(text, verbs):
    row = {'text': text, 'tokens': [
        [str(i), form, form, pos, '_', feats, str(head), rel]
        for i, (form, pos, feats, head, rel) in enumerate(verbs, 1)]}
    result = list(diagnostics(row))
    assert row['text'] == text
    return result


class Clauses(unittest.TestCase):
    def test_relative(self):
        for subject, pron, feats, verb, expected in [
                ('Peter', 'der', 'Gender=Masc', 'lacht', 'Der Mann, der lacht, kommt.'),
                ('Hunde', 'die', 'Number=Plur', 'lachen', 'Die Kinder, die lachen, kommen.')]:
            matrix = 'geht' if pron == 'der' else 'gehen'
            row, = examples(f'{subject}, {pron} {verb}, {matrix}.', [
                (subject, 'NOUN', feats, 6, 'nsubj'), (',', 'PUNCT', '_', 4, 'punct'),
                (pron, 'PRON', 'PronType=Rel', 4, 'nsubj'),
                (verb, 'VERB', 'VerbForm=Fin', 1, 'acl:relcl'),
                (',', 'PUNCT', '_', 4, 'punct'), (matrix, 'VERB', 'VerbForm=Fin', 0, 'root'),
                ('.', 'PUNCT', '_', 6, 'punct')])
            self.assertEqual(row['body'], expected)
            self.assertEqual(row['frame'], f'{subject}, {pron} ' +
                             ('kommt' if pron == 'der' else 'kommen') + f', {matrix}.')

    def test_fronted(self):
        cases = [('Weil', 'SCONJ', '_', 3, 'mark'),
                 ('Peter', 'PROPN', 'Gender=Masc', 3, 'nsubj'),
                 ('lacht', 'VERB', 'VerbForm=Fin', 5, 'advcl'),
                 (',','PUNCT','_',3,'punct'), ('geht','VERB','VerbForm=Fin',0,'root'),
                 ('sie','PRON','_',5,'nsubj'), ('.','PUNCT','_',5,'punct')]
        row, = examples('Weil Peter lacht, geht sie.', cases)
        self.assertEqual(row['body'], 'Er wartet, weil Peter lacht.')
        self.assertEqual(row['frame'], 'Weil er kommt, geht sie.')
        self.assertEqual(examples('Weil Peter lacht geht sie.', cases), [])
