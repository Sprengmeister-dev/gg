"""Bound stem inventory and paradigm collisions."""
import unittest

import inclusive_roles as roles


class InclusiveRoles(unittest.TestCase):
    def test_alternations(self):
        stems = roles.inventory()
        for stem, base in [('Ärzt', 'Arzt'), ('Lehrer', 'Lehrer'), ('Kolleg', 'Kollege'),
                           ('Anwält', 'Anwalt'), ('Bäuer', 'Bauer')]:
            self.assertEqual(stems[stem], base)
        for stem in ('Haus', 'Bäuerin', 'Tisch', 'Lehrerin', 'Arzt', 'Kollege'):
            self.assertNotIn(stem, stems)

    def test_generated(self):
        self.assertEqual(roles.TARGET.read_text(encoding='utf8'), '\n'.join(roles.render())+'\n')
