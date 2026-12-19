"""Synthetic UD and ACE traces. Run with python3 -B tests/test_localization.py."""
from pathlib import Path
import sys
import tempfile
import unittest
from unittest.mock import patch
from types import SimpleNamespace

sys.path.insert(0,str(Path(__file__).resolve().parents[1]/"scripts"))
from chart_diagnosis import sentences
from determiner_probe import variants
from localize import align, diagnose, minimal, probes, substitute
from diagnosis_report import rank, render
from compare_localization import compare
from repair_report import render as repair_report


def example():
    tokens = [
        "1 Der der DET ART _ 2 det",
        "2 Hund Hund NOUN NN Case=Nom|Gender=Masc|Number=Sing 3 nsubj",
        "3 jagt jagen VERB VVFIN _ 0 root",
        "4 Katzen Katze NOUN NN Case=Acc|Number=Plur 3 obj",
        "5 . . PUNCT $. _ 3 punct"]
    return dict(text="Der Hund jagt Katzen.", tokens=[s.split() for s in tokens],
                status="zero",id="dev-1",sample="dev")


def fixture(extra=""):
    return [line.replace(" ","\t") for line in ("""B 5 0
V 0 0 -1
V 1 4 3
V 2 9 8
V 3 14 13
V 4 -1 21
P 0 1 1 det
P 1 2 1 noun
P 2 3 1 verb
P 3 4 1 noun
P 2 4 1 vp
F 0 1 2 4 head-spec 0 CAT.CASE nom acc
"""+extra).splitlines()]


class Localization(unittest.TestCase):
    def test_comparison_uses_original_intervals(self):
        gap = dict(example(), stage='gap', gaps=[2], sites=[])
        pp = dict(example(), id='dev-2', stage='local', gaps=[], sites=[
            dict(name='case ADP ← NOUN', a=4, b=13)])
        args = SimpleNamespace(baseline=None, targets_only=True)

        def observe(args, jobs, capture):
            for key, _ in jobs:
                # One larger edge covers the missing word but is not an
                # exact match for the proposed prepositional projection.
                capture(key, ['@G\t'+line for line in
                              ('B\t3\t0','V\t0\t0\t-1','V\t1\t14\t13','P\t0\t1\t1\tnp')])
                yield dict(status='zero')

        with patch('compare_localization.load',return_value=[gap,pp]), \
             patch('compare_localization.measure',side_effect=observe):
            first,second = compare(args)
        self.assertEqual(first['covered'],'4-8')
        self.assertEqual(second['pp'],'4-13')
        self.assertEqual(second['joined'],'')

    def test_reviewed_focus_and_html(self):
        row = dict(id='s',before='zero',after='zero',gaps='0-3|4-7',
                   covered='0-3',pp='',joined='')
        with tempfile.TemporaryDirectory() as d:
            target=Path(d)/'comparison.html'
            repair_report({'s':'ABC <x>'},[row],target,{'s':'name'})
            html=target.read_text()
            self.assertIn('<mark class="green">ABC</mark>',html)
            self.assertIn('<mark class="yellow">&lt;x&gt;</mark>',html)
            with self.assertRaises(ValueError):
                repair_report({'s':'ABC <x>'},[row],target,{'other':'name'})

    def test_unification_and_pair(self):
        r=example()
        diagnose(r, fixture())
        self.assertEqual(r["stage"], "local")
        self.assertEqual(len(r["cover"]),3)
        s, = r["sites"]
        self.assertEqual((s["a"],s["cut"],s["b"]),(0,4,8))
        self.assertEqual(s["hits"][0][3],"CAT.CASE")
        a,b=probes(r)
        self.assertEqual(a["text"],"Der Mann jagt Katzen.")
        self.assertEqual(b["text"],"Der Hund jagt Kinder.")
        self.assertEqual((a["arm"],b["arm"]),("target","control"))

    def test_contracted_form_and_unknown_alignment(self):
        r=example()
        r.update(text="Im Haus.",tokens=[s.split() for s in [
            "1-2 Im _ _ _ _ _ _","1 In in ADP APPR _ 3 case",
            "2 dem der DET ART _ 3 det","3 Haus Haus NOUN NN _ 0 root",
            "4 . . PUNCT $. _ 3 punct"]])
        self.assertEqual(align(r)[1]["span"],align(r)[2]["span"])
        diagnose(r,["B\t3\t0","V\t0\t0\t-1","V\t1\t3\t2","V\t2\t-1\t8",
                    "P\t0\t1\t1\tp","P\t1\t2\t1\tn"])
        self.assertFalse(r["sites"])
        r["text"]="Im anderen Haus."
        self.assertEqual(align(r),{})

    def test_gap_root_and_limit(self):
        r=example()
        diagnose(r,[s for s in fixture() if not s.startswith("P\t1")])
        self.assertEqual((r["stage"],r["gaps"]),("gap",[2]))
        diagnose(r,fixture("P 0 4 1 n"))
        self.assertEqual(r["stage"],"full")
        self.assertFalse(list(probes(r)))
        for status in ("limit","lex","ok"):
            r["status"]=status
            diagnose(r,fixture())
            self.assertEqual(r["stage"],status)

    def test_only_shared_vertices_and_no_larger_spans(self):
        r=example()
        diagnose(r,[s.replace("P\t1\t2","P\t5\t2") for s in fixture()]+["V\t5\t4\t3"])
        self.assertFalse(r["sites"])
        items=[dict(a=a,b=b,missing=True) for a,b in [(0,7),(0,3),(2,6)]]
        self.assertEqual(minimal(items),items[1:])

    def test_successful_witness_and_safe_export(self):
        r=example()
        diagnose(r,fixture())
        controls=[]
        for i in range(3):
            c=dict(example(),status="ok",id="dev-"+str(i+2))
            diagnose(c,fixture("P 0 2 1 n\nP 0 4 1 s"))
            controls.append(c)
        ranking, hits=rank([r]+controls)
        self.assertEqual(ranking[0]["score"],1)
        self.assertEqual(list(hits.values()),[3])
        with tempfile.TemporaryDirectory() as tmp:
            controls[0]["form"]="</script><img>"
            render([r]+controls,[],Path(tmp))
            self.assertNotIn("</script><img>",(Path(tmp)/"index.html").read_text())

    def test_article_dative(self):
        r=dict(example(),text="Mit Mut.",stage="local",sites=[dict(head=2,dep=1,ids=[1,2])],
               tokens=[s.split() for s in ["1 Mit mit ADP APPR _ 2 case",
                       "2 Mut Mut NOUN NN Case=Dat|Gender=Masc|Number=Sing 0 root",
                       "3 . . PUNCT $. _ 2 punct"]])
        self.assertEqual(next(variants(r))["text"],"Mit dem Mut.")
        r["tokens"][1][5]="Case=Dat|Gender=Masc|Number=Plur"
        self.assertFalse(list(variants(r)))

    def test_manifest_and_morphology(self):
        with tempfile.TemporaryDirectory() as tmp:
            f=Path(tmp)/"sample.conllu"
            f.write_text("# sent_id = a\n# text = Welt\n1\tWelt\tWelt\tNOUN\tNN\t_\t0\troot\n\n")
            with self.assertRaises(ValueError):
                list(sentences([f,f]))
        w=align(example())[4]
        w["feats"]["Case"]="Dat"
        self.assertEqual(substitute(w),"Kindern")
        del w["feats"]["Case"]
        self.assertIsNone(substitute(w))


if __name__=="__main__":
    unittest.main()
