"""Diagnostic variants preserve valence, independent number and word boundaries."""
import unittest

from news_conjuncts import collect, pairs
from test_news_constituents import record


class Conjuncts(unittest.TestCase):
    def test_independent_agreement(self):
        row = record('der Hund und die Katzen', [
            ('der','DET','_',2,'det'), ('Hund','NOUN','Number=Sing',0,'nsubj'),
            ('und','CCONJ','_',5,'cc'), ('die','DET','_',5,'det'),
            ('Katzen','NOUN','Number=Plur',2,'conj')])
        self.assertEqual(list(pairs(row))[0]['probes'],
                         ['Der Hund und die Katzen kommen.', 'Der Hund kommt.', 'Die Katzen kommen.'])

    def test_shared_preposition(self):
        row = record('in Köln und Bonn', [
            ('in','ADP','_',2,'case'), ('Köln','PROPN','_',0,'obl'),
            ('und','CCONJ','_',4,'cc'), ('Bonn','PROPN','_',2,'conj')])
        self.assertEqual(list(pairs(row))[0]['probes'],
                         ['In Köln und Bonn arbeitet er.', 'In Köln arbeitet er.', 'In Bonn arbeitet er.'])

    def test_parallel_prepositions(self):
        row = record('in Köln und bei Bonn', [
            ('in','ADP','_',2,'case'), ('Köln','PROPN','_',0,'obl'),
            ('und','CCONJ','_',5,'cc'), ('bei','ADP','_',5,'case'),
            ('Bonn','PROPN','_',2,'conj')])
        self.assertEqual(list(pairs(row))[0]['probes'][-1], 'Bei Bonn arbeitet er.')

    def test_disjunction(self):
        row = record('Karl oder Anna', [('Karl','PROPN','_',0,'nsubj'),
                     ('oder','CCONJ','_',3,'cc'), ('Anna','PROPN','_',1,'conj')])
        self.assertFalse(list(pairs(row)))

    def test_mismatched_input(self):
        score = dict(id='1',status='zero',roots='sentence')
        with self.assertRaises(ValueError):
            list(collect([('1','Y')], iter([record('X',[])]), [score]))
