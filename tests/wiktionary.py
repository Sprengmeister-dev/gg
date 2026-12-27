"""Check the imported lexical signs, not just sentence acceptance."""
import argparse
import re
import random
from pathlib import Path
import sys

from regression import parse
from questions import linked

sys.path.insert(0, str(Path(__file__).resolve().parents[1]))
from scripts import wiktionary as lex

POSITIVE = {
    "Er isst Käse.": "_käse-w62eb652a5e_n_rel",
    "Er isst den Käse.": "_käse-w62eb652a5e_n_rel",
    "Er isst Brot und Käse.": "_käse-w62eb652a5e_n_rel",
    "Er trinkt Rum.": "_rum_n_rel",
    "Er hat ein Kanu.": "_kanu_n_rel",
    "Er hat zwei Kanus.": "_kanu_n_rel",
    "Er kauft ein Präsent.": "_präsent_n_rel",
    "Er sieht ein Transparent.": "_transparent_n_rel",
    "Der Rüde schläft.": "_rüde_n_rel",
    "Das Hoch kommt.": "_hoch-wcda24d5388_n_rel",
    "Ein Tief kommt.": "_tief-wc5234d0051_n_rel",
    "Er braucht eine Schaufel.": "_schaufel-w03322ba572_n_rel",
    "Er braucht zwei Schaufeln.": "_schaufel-w03322ba572_n_rel",
    "Er arbeitet mit den Schaufeln.": "_schaufel-w03322ba572_n_rel",
    "Er braucht Wasser und Schaufeln.": "_schaufel-w03322ba572_n_rel",
    "Die Heirat ist wichtig.": "_heirat_n_rel",
    "Er sieht zwei Gräber.": "_grab-w",
    "Er sieht eine Klammer.": "_klammer-w",
    "Der Kölner schläft.": "_kölner_n_rel",
    "Die Kölner schlafen.": "_kölner_n_rel",
    "Er hilft den Kölnern.": "_kölner_n_rel",
    "Er biss ins Gras.": "_ins+gras+beißen_v_n-haben_rel",
    "Er hat ins Gras gebissen.": "_ins+gras+beißen_v_n-haben_rel",
    "Er hat Schwein.": "_schwein+haben_v_n-haben_rel",
    "Er fiel aus allen Wolken.": "_aus+allen+wolken+fallen_v_n-sein_rel",
    "Er steht auf dem Schlauch.": "_auf+dem+schlauch+stehen_v_n-haben_rel",
    "Er wirft die Flinte ins Korn.": "_die+flinte+ins+korn+werfen_v_n-haben_rel",
    "Er hat Hummeln im Hintern.": "_hummeln+im+hintern+haben_v_n-haben_rel",
    "Er macht Nägel mit Köpfen.": "_nägel+mit+köpfen+machen_v_n-haben_rel",
    "Er lief Hals über Kopf.": "_hals+über+kopf_a_rel",
    "Er schläft auf Anhieb.": "_auf+anhieb_a_rel",
    "Er fotografiert den Text ab.": "_ab+fotografieren_v_n-a-haben_rel",
    "Er hat den Text abfotografiert.": "_ab+fotografieren_v_n-a-haben_rel",
    "Er hasst die Unpünktlichkeit.": "_unpünktlichkeit_n_rel",
    "Die Abendwanderung beginnt.": "_abendwanderung_n_rel",
    "Die Abendwanderungen beginnen.": "_abendwanderung_n_rel",
    "Er hilft den Abfallcontainern.": "_abfallcontainer_n_rel",
    "Er paniert das Fleisch.": "_panieren_v_n-a-haben_rel",
    "Er hat das Fleisch paniert.": "_panieren_v_n-a-haben_rel",
    "Das Fleisch wurde paniert.": "_panieren_v_n-a-haben_rel",
    "Er paraphrasiert den Text.": "_paraphrasieren_v_n-a-haben_rel",
    "Er redigiert den Text.": "_redigieren_v_n-a-haben_rel",
    "Die Straße ist rutschig.": "_rutschig_a_rel",
    "Die Straße ist rutschiger.": "_rutschig_a_rel",
    "Die Straße ist am rutschigsten.": "_rutschig_a_rel",
    "Der abenteuerlustigere Mann schläft.": "_abenteuerlustig_a_rel",
    "Der actionreichste Film beginnt.": "_actionreich_a_rel",
}
NEGATIVE = [
    "Er isst käse.", "Er kauft ein kanu.", "Er kauft eine Kanu.",
    "Er sieht zwei Kanu.", "Er kauft einen Transparent.",
    "Er braucht eine schaufel.", "Er sieht eine Grab.", "Er sieht zwei Grab.",
    "Er kauft einen Schaufel.", "Er braucht eine Schaufeln.",
    "Er arbeitet mit die Schaufel.", "Er kauft Schaufel.",
    "Er wirft die Flinte ins korn.", "Er beißt ins gras.", "Er hat schwein.",
    "Er schläft auf anhieb.", "Die abendwanderung beginnt.", "Er sieht das mauspad.",
    "Er warf ins Gras.", "Er biss der Flinte ins Korn.", "Er biss dem Mann.",
    "Der Abendwanderung beginnt.", "Die Abendwanderung beginnen.",
    "Er paniert dem Fleisch.", "Er hat das Fleisch gepaniert.",
    "Der actionreicheste Film beginnt.", "Der abenteuerlustigeste Mann schläft.",
]
CONTROLS = ["Er ist transparent.", "Er ist hoch.", "Er ist tief.", "Er ist präsent.","Aber es kommt eine neue Dimension hinzu.","Die Straße ist am schönsten.", "Der freundlichste Mann schläft.",
            "Der beste Mann schläft."]


def check_generator():
    # A town, a river and a family name may share a spelling. Do not
    # count two genders of the family name as separate lexical senses.
    records = [
        ("Probe", "name", [gender], [], [([meaning], [], [], [])], [])
        for gender, meaning in (("masculine", "Vorname"), ("feminine", "Nachname"),
                                ("neuter", "Stadt"), ("feminine", "Fluss"))]
    names = lex.name_paradigms(records)["Probe"]
    assert names == lex.name_paradigms(reversed(records))["Probe"]
    entries = dict(lex.name_signs("Probe", names))
    assert len(entries) == len(names) == 3
    assert any('KEYAGR c-s-mf, KEYSORT human' in t for t in entries.values())
    assert all('KEYTAG "Probe"' in t for t in entries.values())
    assert {k: v for key in names for k, v in lex.name_signs("Probe", names, key)} == entries
    forms = [[word, [case, number], []] for case in lex.CASES
             for word, number in [("Probe", "singular"), ("Proben", "plural")]]
    assert lex.noun_forms("Probe", forms) == ("both", {
        ("probe","nx-dict-c-s","probe"), ("proben","nx-dict-c-p","probe")})
    assert lex.noun_forms("Probe", forms[:-1])[0] is None
    slots = [[w.replace("Probe", "Schaufel"), t, ps] for w,t,ps in forms]
    sources = {"schaufel": {"trans-nerg-str-verb-le"}}
    assert lex.homograph_class("Schaufel", ["feminine"], slots, sources) == "verb"
    assert not lex.homograph_class("Schaufel", ["masculine"], slots, sources)
    assert not lex.homograph_class("Schaufel", ["feminine"], slots[:-1], sources)
    assert not lex.homograph_class("Schaufel", ["feminine"], slots, {**sources, "Schaufel": {"count-noun-le"}})
    assert not lex.homograph_class("Probe", ["feminine"], forms, {"probe": {"trans-nerg-str-verb-le"}})
    assert not lex.verb("panieren", {"reflexive","transitive"}, [], "x", "")
    assert not lex.verb("panieren", {"transitive"}, [], "x", "")


def check_forms(ace, image):
    # Check lexeme identities and morphological references exhaustively.
    text = (lex.ROOT/"wiktionary.tdl").read_text()
    ids = re.findall(r"^(wikt-\S+) :=",text,re.M)
    assert ids and len(ids)==len(set(ids))
    stems = set(re.findall(r'STEM < "([^"]+)" >,\n   [^\n]*nclass-dict',text))
    with (lex.ROOT/"wiktionary.tab").open() as src:
        table = [line.split() for line in src if not line.startswith('"')]
    assert stems == {stem for form,rule,stem in table}
    compiled = (lex.ROOT/"noun-inflr.tdl").read_text()
    assert all(rule+"_infl_rule :=" in compiled for rule in {r for _,r,_ in table})
    # Check a reproducible sample of surface paths. The sentence tests below
    # independently require the intended predicates and rule applications.
    forms = {f[0].upper()+f[1:] for f,_,_ in table}
    probes = set(random.Random(1324).sample(sorted(forms), 2500))
    gaps = lex.uncovered(ace,image,probes)
    assert not gaps, sorted(gaps)[:10]
    print(f"Checked {len(ids)} IDs, {len(table)} links and {len(probes)} word forms.")


def check_idioms(ace,image):
    # Finite verb and fixed complement must be independently anchored.
    third = dict(zip(
        "beißen fallen haben stehen werfen treffen lassen bekommen gehen kommen machen nehmen "
        "halten liegen sehen treten schlagen bringen spielen reden".split(),
        "beißt fällt hat steht wirft trifft lässt bekommt geht kommt macht nimmt hält liegt "
        "sieht tritt schlägt bringt spielt redet".split()))
    samples = {}
    with (lex.ROOT/"wiktionary-senses.tsv").open() as src:
        for line in src:
            pred,w,_ = line.split("\t",2)
            if w in lex.FIXED:
                comp,v = w.rsplit(" ",1)
                samples.setdefault(f"Er {third[v]} {comp}.",set()).add(pred)
    assert len(samples) >= 57
    for (sentence,preds),rows in zip(samples.items(),parse(ace,image,list(samples))):
        assert all(any(p in r for r in rows) for p in preds), sentence
    print(f"Passed {len(samples)} verbal idioms.")


def check_literal_bite(ace, image):
    # A transitive bite licenses a literal patient. An implausible
    # patient is not evidence for either fixed expression.
    inputs = ["Er biss den Mann.", "Er biss den Mann ins Bein.",
              "Er biss die Flinte ins Korn.", "Er biss die Flinte ins Gras."]
    for sentence, rows in zip(inputs, parse(ace, image, inputs)):
        patient = "_mann_n_rel" if "den Mann" in sentence else "_flinte_n_rel"
        verb = "_beißen_v_n-a-haben_rel"
        assert any(linked(row, verb, "ARG2", patient) for row in rows), sentence
        assert all(verb in row and "_ins+gras+" not in row and "_die+flinte+" not in row
                   for row in rows), sentence


def check_homographs(ace, image):
    # The uninflected adjective can have a contextually supplied head.
    # Do not let that alternate route conceal a bad plural dative.
    cases = [
        ("Er hilft den Kölner.", "_kölner_a_rel", "_kölner_n_rel"),
        ("Er sieht den Kölner Dom.", "_kölner_a_rel", "_kölner_n_rel"),
        ("Er schaufelt Schnee.", "_schaufeln_v_n-a-haben_rel", "_schaufel-w"),
        ("Das Schaufeln ist schwer.", "nominalization_rel", "_schaufel-w"),
        ("Wasser oder Schaufeln fehlt.", "nominalization_rel", "_schaufel-w"),
    ]
    for (sentence, required, blocked), rows in zip(cases, parse(ace, image, [c[0] for c in cases])):
        assert any(required in r for r in rows), sentence
        assert all(blocked not in r for r in rows), sentence


def check_senses(ace,image):
    samples = ["Der Marienkäfer schläft.", "Er sieht den Hochstapler.",
               "Die Hubs sind neu.", "Die Hübe sind neu.", "Er biss ins Gras.",
               "Peter hat im Garten zu schlafen versucht."]
    rows = parse(ace,image,samples)
    def senses(i,lemma):
        return set(re.findall("_"+lemma+r"-w[0-9a-f]+_n_rel"," ".join(rows[i])))
    assert len(senses(0,"marienkäfer")) == len(senses(1,"hochstapler")) == 2
    assert len(senses(2,"hub"))==2 and len(senses(3,"hub"))==1
    assert not senses(2,"hub") & senses(3,"hub")
    assert any("_ins+gras+" not in r and "_gras_n_rel" in r for r in rows[4])
    assert len(rows[5])==2


if __name__ == "__main__":
    cli = argparse.ArgumentParser()
    cli.add_argument("image", type=Path)
    cli.add_argument("--ace", default="ace")
    cli.add_argument("--forms", action="store_true")
    args = cli.parse_args()
    if args.forms:
        check_forms(args.ace, args.image)
    check_generator()
    check_homographs(args.ace, args.image)
    check_senses(args.ace,args.image)
    check_idioms(args.ace,args.image)
    check_literal_bite(args.ace, args.image)
    sentences = list(POSITIVE) + NEGATIVE + CONTROLS + ["Die Abendwanderungs beginnen."]
    for sentence, rows in zip(sentences, parse(args.ace, args.image, sentences, trees=True)):
        if sentence in POSITIVE:
            assert any(POSITIVE[sentence] in r and "wikt-" in r for r in rows), sentence
        elif sentence in NEGATIVE:
            assert not rows, sentence
        elif sentence in CONTROLS:
            assert len(rows) == 1, sentence
        else:
            # A separate generic proper-name route exists in the base grammar.
            assert all("_abendwanderung_n_rel" not in r for r in rows), sentence
    print(f"Passed generator checks and {len(sentences)} ACE cases.")
