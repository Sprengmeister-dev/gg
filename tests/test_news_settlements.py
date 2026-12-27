"""The shape heuristic only selects candidates from an attested gazetteer."""
import importlib.util
from pathlib import Path
import unittest


spec = importlib.util.spec_from_file_location(
    'place_generator', Path(__file__).resolve().parents[1] / 'scripts/multiword_places.py')
places = importlib.util.module_from_spec(spec)
spec.loader.exec_module(places)


class TestSettlement(unittest.TestCase):
    def test_boundary(self):
        stems = {'schatten', 'schnee', 'haus', 'fahrt', 'spiel'}
        for name in ('Schattendorf', 'Schneeberg', 'Spielfeld'):
            self.assertTrue(places.settlement(name, stems), name)
        for name in ('schneeberg', 'SchneeBerg', 'Schneberg', 'Schneefahrt',
                     'Dorf', 'Haus', 'Schnee-Berg', 'Bad Schneeberg'):
            self.assertFalse(places.settlement(name, stems), name)
