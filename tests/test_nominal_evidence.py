"""Check that independent corpus cues cannot silently turn into licenses."""
import sys
import unittest
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[1]/'scripts'))
from news_nominal_evidence import observe
from bare_person_names import assign


class Evidence(unittest.TestCase):
    def test_distinct_contexts(self):
        c = observe(['Er braucht Übung.', 'Er braucht Übung.', 'Das geht ohne Übung.',
                     'Übung macht den Meister.', 'Viel Übung ist nötig.'])
        self.assertEqual(c['Übung'], dict(q={'viel': 1}, obj={'braucht': 1},
                                         pp={'ohne': 1}, subj={'macht': 1}))

    def test_boundaries(self):
        c = observe(['Er sucht die Frau.', 'Die Stadt braucht viele Häuser.',
                     'Ein Haus mit Haus-Tür.', 'Er spricht mit Anna Keller.'])
        self.assertFalse(c)

    def test_restrict_person(self):
        entry = ('x := proper-noun-name-le & [ MORPH.LIST.FIRST.STEM < "Peter" >,\n'
                 ' SYNSEM.LKEYS [ KEYAGR c-n-m, KEYSORT human, KEYTAG "Peter" ] ].')
        controls = [entry.replace('human', 'institution'), entry.replace('c-n-m','c-p-m'),
                    entry.replace('"Peter"', '"Peters"'), entry.replace('Peter" >','Paul" >')]
        data = '\n\n'.join([entry] + controls)
        result, n = assign(data, {'Peter'})
        self.assertEqual(n, 1)
        self.assertEqual(result.split('\n\n')[1:], controls)
        self.assertEqual(assign(result, {'Peter'}), (result, 1))


if __name__ == '__main__':
    unittest.main()
