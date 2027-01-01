"""Development contrasts may overlap, never change the denominator."""
import unittest

from news_contrasts import SIZE, select


class Contrasts(unittest.TestCase):
    def setUp(self):
        self.rows = [(str(i), 'Der Strom- und Wasserverbrauch steigt.') for i in range(SIZE)]
        self.refs = [dict(id=str(i), roots='sentence', status=['ok', 'zero', 'limit', 'lex'][i%4])
                     for i in range(SIZE)]

    def selected(self):
        return list(select(self.rows, self.refs, ['shared', 'coordination'], 2))

    def test_overlap_and_controls(self):
        cases = self.selected()
        self.assertEqual([k for k, *_ in cases], ['0', '1', '3', '4', '5', '7'])
        self.assertTrue(all(labels == ['shared', 'coordination'] for *_, labels in cases))

    def test_validate_even_after_quota(self):
        for key, value in [('roots', 'all'), ('id', '0'), ('status', 'bad'), ('diagnostic', [])]:
            with self.subTest(key=key), self.assertRaises(ValueError):
                self.refs[-1] = dict(id=str(SIZE-1), roots='sentence', status='ok')
                self.refs[-1][key] = value
                self.selected()

    def test_parentheses_and_passives(self):
        self.rows[:5] = [('0', 'Leon (Thomas Schubert) kommt.'),
                         ('1', 'Der Mann (Hans-Peter Müller) schläft.'),
                         ('2', 'Er wurde gefragt, ob sie kommt.'),
                         ('3', 'Ob sie kommt, wird geprüft.'),
                         ('4', '„Wann kommt sie?“, wurde gefragt.')]
        results = list(select(self.rows, self.refs, ['bracketed_names', 'passive_questions'], 3))
        self.assertEqual([(k, tags) for k, _, _, tags in results],
                         [('0', ['bracketed_names']), ('1', ['bracketed_names']),
                          ('3', ['passive_questions']), ('4', ['passive_questions'])])

    def test_form_and_boundary_selectors(self):
        self.refs[2]['status'] = 'zero'
        cases = {'postinitial': 'Er aber kommt.',
                 'road_numbers': 'Die A 5 ist gesperrt.',
                 'insertions': 'Paul, in Wien geboren, schläft.',
                 'marked_persons': 'Die Helfer:innen kommen.',
                 'special_spaces': 'Die\u202fFrau kommt.',
                 'paired_adjectives': 'Das gelb-blaue Haus steht.'}
        self.rows[:len(cases)] = [(str(n), s) for n, s in enumerate(cases.values())]
        found = list(select(self.rows, self.refs, list(cases), 2))
        self.assertEqual([tags for _, _, _, tags in found], [[key] for key in cases])

    def test_extended_families(self):
        self.refs[2]['status'], self.refs[3]['status'] = 'lex', 'limit'
        self.rows[:5] = [('0', 'In den 1990er-Jahren schlief er.'),
                         ('1', 'Der 17-Jährige kommt.'), ('2', 'Die Frau selbst spricht.'),
                         ('3', 'Die Frau spricht mit erhobener Stimme.'),
                         ('4', 'Hinter vorgehaltener Hand spricht er.')]
        results = list(select(self.rows, self.refs, ['numeric_words', 'participial_pp', 'emphasis'], 3))
        self.assertEqual([(k, tags) for k, _, _, tags in results],
                         [('0', ['numeric_words']), ('1', ['numeric_words']),
                          ('2', ['emphasis']), ('4', ['participial_pp'])])

    def test_partial_baseline(self):
        self.refs.pop()
        with self.assertRaises(ValueError):
            self.selected()
