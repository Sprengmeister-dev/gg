import unittest

from news_titles import distribution, compound_evidence
from occupation_titles import compound_titles


class TitleEvidence(unittest.TestCase):
    def test_independent_pairs(self):
        lines = ['Manager Peter Müller kommt.', 'Manager Peter Müller geht.',
                 'Manager Anna Müller geht.', 'Manager Otto Bauer kommt.',
                 'Chef Peter Bauer kommt.', 'Chef Peter Müller geht.',
                 'Chef Neue Zeitung berichtet.']
        self.assertEqual(distribution(lines * 2, {'Anna', 'Peter', 'Otto'}), {'Manager': 3})

    def test_compound_titles(self):
        rows = ['Berlin Studienautor Karl Müller kommt.', 'Studienautor Karl Müller sagt,',
                'Buch Karl Mayer kommt.', 'Studienautor Anna Meier kommt.']
        self.assertEqual(compound_evidence(rows, {'Karl','Anna'}, {'Studienautor'}),
                         {'Studienautor': 2})
        records = [dict(title='Studienautor', distinct_pairs=2)]
        self.assertEqual(compound_titles({'Autor', 'Autorin'}, records),
                         {'Studienautor', 'Studienautorin'})
        with self.assertRaises(ValueError):
            compound_titles({'Autor'}, [dict(title='Studienautor', distinct_pairs=1)])
        with self.assertRaises(ValueError):
            compound_titles({'Autor'}, [dict(title='Haus', distinct_pairs=2)])
