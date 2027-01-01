"""Only explicitly attested, independent forms can name a place."""
import unittest
from scripts.corroborated_names import short_form


class ShortPlaces(unittest.TestCase):
    def test_inventory_boundary(self):
        town = 'Murnau am Staffelsee'
        stored = {town, 'Dießen am Ammersee', 'Bad Homburg', 'New York City'}
        self.assertEqual(short_form(town, ['Murnau'], stored), 'Murnau')
        self.assertEqual(short_form('Dießen am Ammersee', ['Dießen'], stored), 'Dießen')
        self.assertIsNone(short_form(town, ['Murnauer'], stored))
        self.assertIsNone(short_form('Ort am Wasser', ['Ort'], stored))
        self.assertIsNone(short_form('Bad Homburg', ['Bad'], stored))
        self.assertIsNone(short_form('New York City', ['New'], stored))
