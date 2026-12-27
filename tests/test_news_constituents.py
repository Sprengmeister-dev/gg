"""The diagnostic must not change case, split contractions or read held-out rows."""
import unittest

from news_constituents import carriers, probes


def record(text, specs):
    return dict(id='1', text=text, tokens=[
        [str(i), form, form, pos, '_', feats, str(head), rel]
        for i,(form,pos,feats,head,rel) in enumerate(specs,1)])


class ConstituentTests(unittest.TestCase):
    def test_nominal_agreement(self):
        r = record('die Männer', [('die','DET','_',2,'det'),
                                  ('Männer','NOUN','Number=Plur',0,'nsubj')])
        self.assertEqual([x['probe'] for x in carriers(r)], ['Die Männer kommen.'])

    def test_contraction(self):
        r = record('in dem Park', [('in','ADP','_',3,'case'),
                                  ('dem','DET','_',3,'det'),('Park','NOUN','Case=Dat',0,'obl')])
        r['text'] = 'im Park'
        r['tokens'].insert(0,['1-2','im','_','_','_','_','_','_'])
        case, = carriers(r)
        self.assertEqual(case['probe'],'Im Park arbeitet er.')
        self.assertEqual((case['first'],case['last']),(0,7))

    def test_no_break_in_dependency_span(self):
        r = record('die oft Männer', [('die','DET','_',3,'det'),
                                     ('oft','ADV','_',0,'advmod'),('Männer','NOUN','_',0,'nsubj')])
        self.assertEqual(list(carriers(r)),[])

    def test_mismatched_sample(self):
        score = dict(id='1',status='zero',roots='sentence')
        with self.assertRaises(ValueError):
            list(probes([('9','X')],iter([record('X',[])]),[score]))

    def test_lexical_failures_are_not_controls(self):
        r = record('die Kinder', [('die','DET','_',2,'det'),('Kinder','NOUN','_',0,'nsubj')])
        score = dict(id='1',status='lex',roots='sentence')
        self.assertEqual(list(probes([('1',r['text'])],iter([r]),[score])),[])


if __name__ == '__main__':
    unittest.main()
