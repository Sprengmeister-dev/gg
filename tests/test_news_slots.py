"""Checks for sparse case information and preserved word forms."""
from unittest import TestCase

from news_slots import name_slots, slots
from test_news_constituents import record


class Slots(TestCase):
    def test_governed_case(self):
        row = record('mit den Frauen', [
            ('mit', 'ADP', 'Case=Dat', 3, 'case'),
            ('den', 'DET', '_', 3, 'det'),
            ('Frauen', 'NOUN', 'Gender=Fem|Number=Plur', 0, 'root')])
        self.assertEqual(list(slots(row)), [(3, 'Dat-Plur', 'Er hilft den Frauen.')])
        row['tokens'][1][5] = 'Case=Acc'
        self.assertFalse(list(slots(row)))

    def test_subject(self):
        row = record('Die Idee zählt.', [
            ('Die', 'DET', '_', 2, 'det'),
            ('Idee', 'NOUN', 'Gender=Fem|Number=Sing', 3, 'nsubj'),
            ('zählt', 'VERB', '_', 0, 'root'), ('.', 'PUNCT', '_', 3, 'punct')])
        self.assertEqual(list(slots(row)), [(2, 'Nom-Fem', 'Die Idee kommt.')])

    def test_attribute(self):
        row = record('Schöne Häuser', [
            ('Schöne', 'ADJ', '_', 2, 'amod'),
            ('Häuser', 'NOUN', 'Number=Plur', 0, 'root')])
        self.assertEqual(list(slots(row)), [(1, 'attribute', 'Eine schöne Frau kommt.')])

    def test_title_and_name(self):
        row = record('Trainer Karl Koch', [
            ('Trainer', 'NOUN', '_', 0, 'root'), ('Karl', 'PROPN', '_', 1, 'appos'),
            ('Koch', 'PROPN', '_', 2, 'flat')])
        self.assertEqual(list(name_slots(row)), [
            (1, 'free-3-full', 'Er kennt Trainer Karl Koch.'),
            (2, 'free-3-tail', 'Er kennt Karl Koch.')])

    def test_determiner_and_boundary(self):
        row = record('Das Hotel Berlin, Peter', [
            ('Das', 'DET', '_', 2, 'det'), ('Hotel', 'NOUN', '_', 0, 'root'),
            ('Berlin', 'PROPN', '_', 2, 'appos'), (',', 'PUNCT', '_', 2, 'punct'),
            ('Peter', 'PROPN', '_', 2, 'conj')])
        self.assertEqual(list(name_slots(row)), [
            (2, 'bound-2-full', 'Er kennt Hotel Berlin.')])
