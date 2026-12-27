import unittest

from news_predicates import skeletons

THIRD = 'Person=3|Number=Sing|VerbForm=Fin'
SUBJ = ['1','Peter','Peter','PROPN','NE','Number=Sing','2','nsubj']
FINITE = ['2','sorgt','sorgen','VERB','VVFIN',THIRD,'0','root']
OBJ = ['4','Anna','Anna','PROPN','NE','_','2','obj']
FOR = ['3','für','für','ADP','APPR','_','4','case']


def probes(*args):
    return [s['probe'] for s in skeletons(args)]


class IsolatedFrames(unittest.TestCase):
    def test_preposition_survives_object_label(self):
        self.assertEqual(probes(SUBJ, FINITE, FOR, OBJ), ['Er sorgt für ihn.', 'Er sorgt für ihm.'])

    def test_no_case_guess_in_presence_of_evidence(self):
        obj = [*OBJ[:5], 'Case=Dat', *OBJ[6:]]
        finite = [*FINITE[:1], 'hilft', 'helfen', *FINITE[3:]]
        self.assertEqual(probes(SUBJ,finite,obj), ['Er hilft ihm.'])

    def test_passive(self):
        aux = ['3','wird','werden','AUX','VAFIN',THIRD,'2','aux:pass']
        part = ['2','gesehen','sehen','VERB','VVPP','VerbForm=Part','0','root']
        self.assertEqual(probes(SUBJ,part,aux), ['Er wird gesehen.'])

    def test_skip_unsupported_structures(self):
        self.assertEqual(probes(FINITE,OBJ), [])
        self.assertEqual(probes(SUBJ,FINITE,[*OBJ[:-1],'xcomp']), [])
        self.assertEqual(probes(SUBJ,FINITE,[*FOR[:4],'APPRART',*FOR[5:]],OBJ), [])
        self.assertEqual(probes(SUBJ, [*FINITE[:5],THIRD.replace('=3','=1'),*FINITE[6:]]), [])
