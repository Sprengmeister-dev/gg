"""Evidence is counted by complete names and distinct source sentences."""
import unittest
from news_districts import attestations, eligible


class DistrictEvidence(unittest.TestCase):
    def test_spans(self):
        rows = ['In Hamburg-Horn.', 'In Hamburg-Horn.', 'Hamburg-Horn und Hamburg-Horn',
                'X-Hamburg-Horn', 'Hamburg-Horn-West', 'Hamburg- Horn', 'Hamburg-horn']
        self.assertEqual(attestations(rows), {'Hamburg-Horn': 2})

    def test_no_free_combinations(self):
        def place(name, region, code='PPL', aliases=''):
            return ['0', name, '', aliases, '', '', 'P', code, 'DE', '', region, '', '']

        records = [place('Hamburg', 'HH'), place('Hamm', 'HH', 'PPLX'),
                   place('Berlin', 'BE'), place('Dessau', 'ST', aliases='Dessau-Roßlau'),
                   place('Horn', 'HH', 'PPLX'), place('Rot', 'BB', 'PPLX')]
        hits = {'Hamburg-Hamm': 3, 'Berlin-Hamm': 3, 'Rot-Rot': 4, 'Hamburg-Horn': 1,
                'Hamm-Berlin': 8, 'Dessau-Roßlau': 5}
        self.assertEqual(set(eligible(hits, records)), {'Hamburg-Hamm', 'Dessau-Roßlau'})
