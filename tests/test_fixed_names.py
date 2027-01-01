"""Independent, exact spelling evidence for reviewed multiword designations."""
import unittest

from fixed_names import NAMES, SOURCES, evidence, render, TARGET, spelling


class FixedNames(unittest.TestCase):
    def test_exact_and_nested(self):
        rows = ['Der Google Play Store wächst.', 'Der Google Play Store wächst.',
                'Er kennt Google Play.', 'Die Tour de France beginnt.']
        self.assertEqual(evidence(rows), {'Google Play Store': 1, 'Google Play': 2,
                                          'Tour de France': 1})

    def test_boundaries_and_case(self):
        self.assertFalse(evidence(['Ein Tour de France-Sieg.', 'Fridays For Future',
                                   'Fridays for Futures', 'ABC-Social Media', 'New York times']))
        self.assertEqual(spelling('of'), 'non_capitalized+lower')
        self.assertEqual(spelling('UEFA'), 'capitalized+upper')
        self.assertEqual(spelling('Ärzte'), 'capitalized+lower')

    def test_single_token_and_service_names(self):
        rows = ['Tesla und Boeing', 'Boeing-Test', 'Apple TV+ und WhatsApp',
                'WhatsApp', 'Whatsapp', 'Tesla und Boeing', 'Disney Plus und Disney+']
        self.assertEqual(evidence(rows), {'Boeing': 1, 'Tesla': 1, 'Apple TV+': 1,
                                          'WhatsApp': 2, 'Disney Plus': 1, 'Disney+': 1})

    def test_documented_forms(self):
        names = {n for group in NAMES.values() for n in group}
        self.assertLessEqual(SOURCES.keys(), names)
        self.assertTrue(all(x.startswith('https://') for x in SOURCES.values()))
        self.assertEqual(evidence(['Bei Škoda Auto und AB InBev.', 'Er sieht AB Inbev.',
                                   'Škoda Auto-Zulieferer', 'Die Autobahn GmbH.']),
                         {'Škoda Auto': 1, 'AB InBev': 1, 'Autobahn GmbH': 1})

    def test_generated_source(self):
        self.assertEqual(TARGET.read_text(encoding='utf8'), '\n'.join(render())+'\n')
