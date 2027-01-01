"""Build the GG lexical component from German Wiktionary (Kaikki JSONL)."""
import argparse
import collections
import csv
from functools import lru_cache
import gzip
import hashlib
import json
from pathlib import Path
import re
import subprocess
import tempfile
import shutil
from urllib.parse import quote

if __package__:
    from .orthographic_nouns import NOUNS as RECOVERED_NOUNS
else:
    from orthographic_nouns import NOUNS as RECOVERED_NOUNS

ROOT = Path(__file__).resolve().parents[1]
OUT = ROOT / "build/wikt"
SOURCE = "https://kaikki.org/dewiktionary/raw-wiktextract-data.jsonl.gz"
SHA = "1d176ad7247c339481d9b2926b7105bd285820c8de21f927e4be4eb2ff4288f2"


def extract():
    path = OUT / "de.jsonl.gz"
    if not path.is_file():
        raise FileNotFoundError(f"Missing {path}. Snapshot source: {SOURCE}")
    digest = hashlib.sha256()
    with path.open("rb") as stream:
        for chunk in iter(lambda: stream.read(1048576), b""):
            digest.update(chunk)
    if digest.hexdigest() != SHA:
        raise ValueError("Unexpected snapshot. Check schema and revalidate rules before updating SHA.")
    counts = collections.Counter()
    with gzip.open(path) as stream, (OUT / "senses.tmp").open("w") as dst:
        for line in stream:
            if b'"lang_code": "de"' not in line and b'"lang_code":"de"' not in line:
                continue
            d = json.loads(line)
            if d.get("lang_code") != "de" or "form-of" in d.get("tags", []):
                continue
            pos = d["pos"]
            counts[pos] += 1
            word = d["word"]
            senses = d.get("senses", [])
            forms = [[f["form"], f.get("tags", []), f.get("pronouns", [])]
                     for f in d.get("forms", []) if not f.get("source")
                     or pos == "adj" and {"positive", "strong"} <= set(f.get("tags", []))]
            readings = [[s.get("glosses", []), s.get("tags", []), s.get("topics", []),
                         [e["text"] for e in s.get("examples", []) if e.get("text")]]
                        for s in senses]
            print(json.dumps([word, pos, d.get("tags", []), forms, readings, d.get("categories", [])],
                             ensure_ascii=False), file=dst)
    (OUT / "senses.tmp").replace(OUT / "senses.jsonl")
    print(counts)


# Only frames reviewed against the gloss and examples in this snapshot.
ACCUSATIVE = set("""paraphrasieren panieren kremieren tranchieren pasteurisieren
redigieren quadrieren paginieren filetieren""".split())
CASES = ("nominative", "genitive", "dative", "accusative")


def paradigm(forms):
    slots = collections.defaultdict(set)
    for form, tags, pronouns in forms:
        slots[frozenset(tags + pronouns)].add(form)
    return slots


def existing():
    words = set()
    for name in ["lexicon", "quoted-lex", "GG.main.new", "GG.main.skip"]:
        data = (ROOT / (name+".tdl")).read_text()
        words.update(w.casefold() for w in re.findall(r'(?i)\bSTEM\s*<\s*"([^"]+)"', data))
        words.update(w.casefold() for w in re.findall(r'"_([^_"]+)_[nav]_', data))
    return words | {w.replace("+","") for w in words}


def uncovered(ace, image, words):
    # Test regular inflection and productive decompositions as well as stored words.
    seq = sorted(words)
    if not seq:
        return set()
    result = subprocess.run([ace, "-g", image, "-R", "-n", "1"], text=True,
                            input="".join(w+"\n" for w in seq), capture_output=True)
    # ACE returns 255 when no input reaches a complete root. Lexical probes
    # still have a result for each item, including bare inflected adjectives.
    if result.returncode not in (0, 255):
        result.check_returncode()
    messages = re.findall(r"^NOTE: (ignoring|\d+ readings)", result.stderr, re.M)
    if len(messages) != len(seq) or result.stderr.count("lexemes do not span") != messages.count("ignoring"):
        raise RuntimeError("Incomplete ACE lexical probe: "+result.stderr[-500:])
    return {w for w, msg in zip(seq, messages) if msg == "ignoring"}


def entries():
    with (OUT/"senses.jsonl").open() as src:
        for line in src:
            yield json.loads(line)


GENDERS = {"masculine":"m", "feminine":"f", "neuter":"n"}
BLOCKED = {"obsolete", "misspelling", "archaic", "nonstandard", "alt-of", "form-of"}
SINGLE = re.compile(r"[A-Za-zäöüßÄÖÜéÉèáàâêîôûçñ]{2,}")
# GG splits internal hyphens after the hyphen. Only import full,
# alphabetic components with stable boundaries across all cells.
HYPHEN = re.compile(r"[A-ZÄÖÜ][A-Za-zÄÖÜäöüß]*(?:-[A-Za-zÄÖÜäöüß]+){1,4}")

def multi_noun(w):
    return bool(HYPHEN.fullmatch(w) and all(len(t) > 1 or t.isupper() for t in w.split("-")))


# No argument slots inside the fixed string. The verb is inflected by GG.
# The particle sign contributes the required complement, never a free NP.
IDIOMS = {
    "machen": ("mach", "haben", ["Nägel mit Köpfen", "kurzen Prozess", "reinen Tisch",
                          "eine gute Figur", "blau", "Dienst nach Vorschrift", "Schule"]),
    "nehmen": ("nehm", "haben", ["Reißaus", "Abschied", "die Beine in die Hand",
                                 "kein Blatt vor den Mund", "die Sache in die Hand"]),
    "halten": ("halt", "haben", ["Ausschau", "den Mund", "die Ohren steif", "Wort",
                                  "die Füße still", "die Stellung"]),
    "liegen": ("lieg", "haben", ["auf der Hand", "in der Luft", "im Trend", "im Sterben"]),
    "sehen": ("seh", "haben", ["rot", "schwarz", "den Wald vor lauter Bäumen nicht"]),
    "treten": ("tret", "sein", ["ins Fettnäpfchen", "auf der Stelle", "in Kraft"]),
    "schlagen": ("schlag", "haben", ["Wurzeln", "Alarm", "hohe Wellen", "über die Stränge"]),
    "bringen": ("bring", "haben", ["Licht ins Dunkel", "das Fass zum Überlaufen"]),
    "spielen": ("spiel", "haben", ["mit dem Feuer", "eine Rolle", "die erste Geige",
                                  "mit offenen Karten", "auf Zeit"]),
    "reden": ("red", "haben", ["Tacheles", "Klartext", "um den heißen Brei"]),
    "beißen": ("beiß", "haben", ["ins Gras", "in den sauren Apfel"]),
    "fallen": ("fall", "sein", ["aus allen Wolken", "auf die Nase", "ins Wasser",
                               "aus dem Rahmen", "ins Gewicht", "auf fruchtbaren Boden"]),
    "haben": ("hab", "haben", ["Schwein", "Tomaten auf den Augen", "die Nase voll",
                              "einen Vogel", "einen Kater", "Glück im Unglück", "Hand und Fuß", "Haare auf den Zähnen",
                              "Hummeln im Hintern", "Bohnen in den Ohren", "Dreck am Stecken",
                              "Nerven wie Drahtseile", "Rosinen im Kopf", "Biss", "Geld wie Heu"]),
    "stehen": ("steh", "haben", ["auf dem Schlauch", "auf der Kippe", "im Regen",
                                "auf eigenen Beinen", "in den Sternen"]),
    "werfen": ("werf", "haben", ["die Flinte ins Korn", "das Handtuch"]),
    "treffen": ("treff", "haben", ["den Nagel auf den Kopf", "ins Schwarze"]),
    "lassen": ("lass", "haben", ["die Katze aus dem Sack", "die Kirche im Dorf"]),
    "bekommen": ("bekomm", "haben", ["kalte Füße", "Lampenfieber"]),
    "gehen": ("geh", "sein", ["in die Hose", "in die Luft", "durch die Decke",
                            "vor die Hunde", "über die Bühne", "auf die Barrikaden"]),
    "kommen": ("komm", "sein", ["zur Sache", "ins Rollen", "auf den Punkt",
                               "auf keinen grünen Zweig", "unter die Räder"]),
}
FIXED = {x+" "+v:(stem,aux) for v,(stem,aux,parts) in IDIOMS.items() for x in parts}
ADVERBIALS = {
    phrase:typ for typ, words in {
        "intersect": "Hals über Kopf|auf Anhieb|aus heiterem Himmel|mit Ach und Krach|"
                     "mit Mühe und Not|mit links|mit Leib und Seele|auf eigene Faust|"
                     "mit Pauken und Trompeten|auf gut Glück|unter vier Augen|"
                     "durch die Blume|über kurz oder lang|an Ort und Stelle|"
                     "von Grund auf|aus dem Stegreif|von Kopf bis Fuß|in Windeseile|"
                     "im Handumdrehen|wie am Schnürchen|ohne Wenn und Aber|klipp und klar",
        "temp": "von Zeit zu Zeit|ab und zu|hin und wieder|von heute auf morgen|"
                "von nun an|nach wie vor|früher oder später|auf den letzten Drücker|"
                "in letzter Zeit|von Anfang an|von jetzt an|auf die Dauer",
        "scopal": "auf keinen Fall|unter keinen Umständen|mit Sicherheit|ohne Zweifel|"
                  "alles in allem|im Großen und Ganzen|im Grunde genommen"
    }.items() for phrase in words.split("|")
}


def noun_forms(w, forms):
    # Work from the cell sets, not a guessed suffix. Syncretic cases share
    # one rule, hence no independent analyses for each compatible case.
    slots = paradigm(forms)
    rows = set()
    numbers = []
    for number in ("singular", "plural"):
        cells = [slots[frozenset([case, number])] for case in CASES]
        if not any(cells):
            continue
        if not all(cells) or (number == "singular" and cells[0] != {w}):
            return None, set()
        numbers.append(number)
        for form in set.union(*cells):
            if multi_noun(w):
                if not multi_noun(form) or form.split("-")[:-1] != w.split("-")[:-1]:
                    return None, set()
            elif not SINGLE.fullmatch(form) or not form[0].isupper():
                return None, set()
            code = "".join(c for c,cell in zip("ngda", cells) if form in cell)
            if code == "ngda":
                code = "c"
            permitted = ("nda", "gda", "na", "gd", "da") if number == "singular" else ("nga",)
            for group in ([code] if code == "c" or code in permitted else code):
                rows.add((form.lower(), "nx-dict-"+group+"-"+number[0], w.lower()))
    if not numbers or not any(row[0] == w.lower() for row in rows):
        return None, set()
    return ("sg" if numbers == ["singular"] else "pl" if numbers == ["plural"] else "both"), rows


def sort_for(text, topics):
    text = re.sub(r"^(?:eine|ein|der|die|das) ", "", text)
    for pattern, sort in [
        (r"(Person|Mensch|Mann|Frau|jemand|Berufsbezeichnung|Bewohner|Einwohner|Spieler|Mitglied einer Partei)\b", "human"),
        (r"(Tier|Vogel|Fisch|Säugetier|Insekt|Käfer|Hunderasse)\b", "animal"),
        (r"(chemisches Element|chemische Verbindung|Legierung|Gas|Metall)\b", "substance"),
        (r"(aus Rotkohl zubereitetes Gemüsegericht|Speise|Lebensmittel|Gebäck|Suppe|Käse|Brot|Obstsorte)\b", "food"),
        (r"(Werkzeug|Gerät|Maschine|Gegenstand|Eingabegerät|Möbelstück|Kleidungsstück)\b", "thing"),
        (r"(Eigenschaft|Beschaffenheit)\b", "property"),
        (r"(Handlung|Vorgang|Tätigkeit|Ereignis)\b", "situation"),
        (r"(Unternehmen|Organisation|Institution)\b", "institution"),
    ]:
        if re.match(pattern,text):
            return sort
    return "anything"


def adjective(w,tags,forms,examples):
    slots = paradigm(forms)
    copula = re.search(r"\b(?:ist|sind|war|waren|bleibt) (?:sehr |ziemlich )?"+w+r"[.!?,]",examples)
    if "indeclinable" in tags:
        return [("adj-non-prd-unflex-le","pclass")] if re.search(r"\b"+w+r" [A-ZÄÖÜ]", examples) else []
    if slots[frozenset(["positive"])] != {w}:
        return []
    strong = all(slots[frozenset(["positive","strong",c]+(["singular",g] if g else ["plural"]))]
                 == {w+"e"+s} for c,series in zip(CASES,(("r","","s",""),"nrnr","mrmn",("n","","s","")))
                 for g,s in zip(("masculine","feminine","neuter",None),series))
    comp = slots[frozenset(["comparative"])]
    sup = slots[frozenset(["superlative"])]
    cls = "aclass-st" if comp == {w+"er"} and sup == {"am "+w+"sten"} else "aclass_-u_-s"
    if comp == {w+"er"} and sup and "am "+w+"sten" in sup:
        cls = "aclass-st"
    # Productive epenthetic -e- only with both independently supplied
    # degree forms. Keep competing and stem-changing paradigms separate.
    if w.endswith(tuple("dtsßxz")) and comp == {w+"er"} and sup == {"am "+w+"esten"}:
        cls = "aclass-est-comp"
    if w.endswith(("arm", "stark", "schwach")):
        stem = w[::-1].replace("a", "ä", 1)[::-1]
        if comp == {stem+"er"} and sup == {"am "+stem+"sten"}:
            cls = "aclass-umlaut-st-comp"
    result = []
    if strong and "predicative-only" not in tags:
        result.append(("adj-non-prd-le",cls))
    # Also recognize separated predication, e.g. "ist die Lösung
    # sinnvoll". Require the uninflected form at the clause boundary.
    copula = copula or re.search(r"\b(?:ist|sind|war|waren|bleibt|bleiben) (?:[\w-]+ ){1,6}"+w+r"(?=[.!?,;]|$)",examples)
    if (copula or (strong and w.endswith(("frei","reif","fähig","los")) and examples)) and "attributive-only" not in tags:
        result.append(("adj-prd-le",cls))
    return result


# Lexicographic frame decisions for the pinned dump. Sense numbers
# are local to the entry, starting at 1. Morphology must still agree.
REVIEWED = {
    "a": {"abfertigen": (1,2,4), "abhören": (1,2,3,4), "ausforschen": (1,2,3),
          "dekodieren": (1,2), "demolieren": (1,), "durchsuchen": (1,),
          "enkodieren": (1,), "erbosen": (1,), "missen": (1,2),
          "nachalarmieren": (1,), "nachbessern": (1,2), "unterbinden": (1,), "verschrecken": (1,),
          "vollstrecken": (1,), "vortäuschen": (1,), "ölen": (1,2,3)},
    "i": {"boomen": (1,), "murren": (1,2), "nachlassen": (1,),
          "ruckeln": (1,2), "weiterarbeiten": (1,), "zappeln": (1,)},
    "s": {"davonkommen": (1,), "einbrechen": (1,2,4,5)},
    "ad": {"übermitteln": (1,), "zusichern": (1,), "anlasten": (1,2)},
}
# Reviewed senses in the pinned snapshot. "ia" licenses two ordinary
# valence frames for the same sense, never a free optional object.
ACTIVITIES = {
    "ia": {"duschen": (1,), "bügeln": (1,), "naschen": (1,), "schrubben": (1,),
           "streamen": (1,), "googeln": (1, 2)},
    "i": {"schummeln": (1, 2), "zwitschern": (1,), "miauen": (1,),
          "planschen": (1, 2), "plaudern": (1,), "pusten": (1, 2),
          "wiehern": (1, 2), "twittern": (1,), "schnurren": (1, 2), "simsen": (2,)},
    "a": {"kämmen": (1, 2), "eincremen": (1,), "schrubben": (2,)},
}
# One lemma may have several senses with different alternations.
for frame, group in ACTIVITIES.items():
    REVIEWED.setdefault(frame, {}).update(group)
FRAMES = {(lemma,i):frame for frame,group in REVIEWED.items()
          for lemma,indices in group.items() for i in indices}


@lru_cache(maxsize=1)
def strong_forms():
    """Require agreement with the irregular inflection rules of this GG."""
    forms = collections.defaultdict(set)
    pairs = set()
    for line in (ROOT/"irr-spelling-verb-inflr.tdl").read_text().splitlines():
        if ":=" in line:
            rule = line.split()[0]
        if line.startswith("%suffix"):
            for stem,f in re.findall(r"\(([a-zäöüß]+) ([a-zäöüß]+)\)",line):
                forms[stem].add(f)
                if rule.startswith("VX-SUP-PERF-"):
                    pairs.add((stem,f))
    # ACE applies suffix rules to inseparable derivatives as well.
    for stem,_ in pairs:
        for base in tuple(forms):
            if stem != base and stem.endswith(base) and stem[:-len(base)] in {"be","er","ver","ent","zer","unter","über"}:
                forms[stem].update(stem[:-len(base)]+f for f in forms[base])
    return {key:forms[key[0]] for key in pairs}


def verb(w,tags,forms,examples,gloss,particle="",reviewed=None):
    if not w.endswith(("en","ern","eln")) or tags.intersection({"separable","reflexive","impersonal","auxiliary",
                                                  "modal","ditransitive"}):
        return
    stem = w[:-1] if w.endswith(("ern","eln")) else w[:-2]
    slots = paradigm(forms)
    # The stem-final consonant controls epenthesis and the 2sg ending.
    dental = stem.endswith(("d","t"))
    sec = "est" if dental else "t" if stem.endswith(("s","z","x","ß")) else "st"
    third = "et" if dental else "t"
    past = third+"e"
    if not examples and not reviewed:
        return
    first = {stem+"e"}
    if stem.endswith("el"):
        first.add(stem[:-2]+"le")
    regular = bool(first & slots[frozenset(["present","ich"])]) and all(
        stem+end in slots[frozenset(keys.split())] for keys,end in
        [("present du",sec),("present er sie es",third),
         ("past ich",past),("subjunctive-ii ich",past)])
    part = slots[frozenset(["participle-2","perfect"])]
    aux = "sein" if reviewed=="s" else "haben"
    if len(part)!=1 or slots[frozenset(["auxiliary","perfect"])] != {aux}:
        return
    participle = next(iter(part))
    if regular and part in ({stem+third},{"ge"+stem+third}):
        cls = "vclass-reg_"+("+" if part == {"ge"+stem+third} else "-")+"g"
    elif (stem,participle) in strong_forms() and all(
            slots[frozenset(key.split())] & strong_forms()[stem,participle]
            for key in ("present er sie es","past ich")):
        cls = "vclass-irr" if participle.startswith("ge") else "vclass-irr-no-ge"
    else:
        return
    if reviewed=="s":
        return ("intrans-erg-verb-le",stem,cls,"v_n-sein","--SUBJOPT -")
    if reviewed=="i":
        return ("intrans-nerg-verb-le",stem,cls,"v_n-haben","--SUBJOPT -, KEYFORM haben-auxf")
    if reviewed=="ad":
        return ("ditrans-nerg-verb-le",stem,cls,"v_n-a-d-haben",
                "--SUBJOPT -, --COMPOPT -, --OCOMPAGR d-n-g, --OCOMPOPT +, KEYFORM haben-auxf")
    if reviewed=="a":
        return ("trans-nerg-str-verb-le",stem,cls,"v_n-a-haben",
                "--COMPOPT -, --SUBJOPT -, KEYFORM haben-auxf")
    frame = tags.intersection({"transitive","intransitive"})
    direct = re.search(r"\b(jemanden|etwas)\b",gloss)
    governed = re.search(r"\b(jemandem|jemandes|sich|einander|einer Sache)\b",gloss)
    overt = re.search(r"\b"+stem+r"(?:e|st|t|te|ten|en) (?:den|einen|ihn|mich|dich)\b",examples)
    passive = re.search(r"\b(?:wurde|wird|wurden|werden) (?:\w+ ){0,4}"+particle+participle+r"\b",examples)
    relative_object = re.search(r"\b(?:den|ihn|einen) (?:kann|soll|muss|will|werde) (?:\w+ ){1,4}"+particle+w+r"\b",examples,re.I)
    if frame == {"transitive"} or (not frame and (overt or passive or relative_object or
            re.match(r"^(?:jemanden|etwas|einen [A-ZÄÖÜ])",gloss))):
        if w not in ACCUSATIVE and ((governed and not (relative_object or re.match(r"^jemanden\b",gloss))) or not (direct or overt or passive or relative_object or
                re.match(r"^einen [A-ZÄÖÜ]",gloss))):
            return
        return ("actor-transitive-le" if w in ACCUSATIVE else "trans-nerg-str-verb-le",
                stem, cls, "v_n-a-haben", "--COMPOPT -, --SUBJOPT -, KEYFORM haben-auxf")
    if frame == {"intransitive"} and (re.search(
            r"\b(?:ich|er|sie|wir|du|[A-ZÄÖÜ]\w+) "+stem+r"(?:e|st|t|te|ten|en) "+particle+r"[.!?]",examples,re.I) or
            re.search(
            r"\b(?:ich|er|sie|wir|du|[A-ZÄÖÜ]\w+) "+stem+r"(?:e|st|t|te|ten|en)[.!?]",examples,re.I)):
        return ("intrans-nerg-verb-le",stem,cls,"v_n-haben","--SUBJOPT -, KEYFORM haben-auxf")


def probe(ace, image, known):
    from concurrent.futures import ThreadPoolExecutor
    words = sorted({w for w,p,*_ in entries() if w.casefold() not in known
                    and p in ("noun","abbrev","adj","adv","verb","name","intj") and SINGLE.fullmatch(w)})
    def covered(chunk):
        return set(chunk) - uncovered(ace,image,chunk)
    with ThreadPoolExecutor(3) as ex:
        return set().union(*ex.map(covered,[words[i:i+1200] for i in range(0,len(words),1200)]))


def summarize():
    """One row per orthographic headword, keeping all decisions for inspection."""
    by_word = collections.defaultdict(set)
    with (OUT/"audit.tsv").open() as src:
        for row in csv.DictReader(src,delimiter="\t"):
            by_word[row["lemma"]].add((row["pos"],row["decision"]))
    totals = collections.Counter()
    with (OUT/"headwords.tsv").open("w") as dst:
        writer = csv.writer(dst,delimiter="\t")
        writer.writerow(["Stichwort","Status","Einzelentscheidungen","Quelle"])
        for w, decisions in sorted(by_word.items()):
            states = {d for _,d in decisions}
            state = next((s for s in ("generated","GG","ACE-covered") if s in states),"review")
            totals[state] += 1
            writer.writerow([w,state,", ".join(p+" ("+d+")" for p,d in sorted(decisions)),
                             "https://de.wiktionary.org/wiki/"+quote(w)])
    print(len(by_word),totals)


# Reviewed ingredient readings. Keep the crop and plant senses separate.
SPICE_SUBSTANCES = {
    ("Maisstärke", "_maisstärke_n_rel"),
    ("Curcuma", "_curcuma-w2d80a2cf00_n_rel"),
    ("Kreuzkümmel", "_kreuzkümmel-w005e5eafc9_n_rel"),
    ("Paprikapulver", "_paprikapulver_n_rel"),
    ("Piment", "_piment-w50a144408c_n_rel"),
    ("Safran", "_safran-wd408666405_n_rel"),
}


def abstract_nouns():
    # A lexical decision belongs to one sense, never to every homograph.
    with (ROOT / "scripts/abstracts.tsv").open(encoding="utf8") as src:
        return {(row["lemma"], row["predicate"])
                for row in csv.DictReader(src, delimiter="\t")
                if row["source"] == "wiktionary"}


def name_class(text, gender):
    if re.search(r"\b(?:Vorname|Familienname|Nachname)\b", text):
        return "proper-noun-le", "human"
    if len(gender) == 1 and gender[0] in "mf" and re.search(
            r"\b(?:[A-Za-zäöüßÄÖÜ]*[Ff]luss|Bach|Gewässer|Kanton|Berg|Gebirgszug|See|Insel)\b", text):
        return "proper-noun-det-le", "geo_location"
    if gender == ["n"] and re.search(
            r"\b(?:[A-Za-zäöüßÄÖÜ]*[Ss]tadt|Dorf|Gemeinde|Land|Ort|Ortsteil|Ortschaft|Staat|Bundesland|Kanton|Insel)\b", text):
        return "proper-noun-le", "geo_location"
    return None


def name_paradigms(source):
    """Keep selection, ontology and agreement independent of input order."""
    classes = collections.defaultdict(lambda: collections.defaultdict(set))
    for word, pos, tags, _, senses, _ in source:
        if pos != "name" or not word[0].isupper() or set(tags) & BLOCKED:
            continue
        gender = [GENDERS[t] for t in tags if t in GENDERS]
        for glosses, usage, _, _ in senses:
            if not glosses or set(usage) & BLOCKED:
                continue
            key = name_class(" / ".join(glosses), gender)
            if key:
                classes[word][key].update(gender or "mfn")
    return classes


def name_signs(word, classes, selection=None):
    # A family name also used as a given name needs just one human EP.
    # Keep the identifier of a non-homonymous entry. A place name
    # shares the spelling, but its selectional sort is different.
    code = hashlib.sha256((word+"name").encode()).hexdigest()[:10]
    literal = '", "'.join(word.split())
    for (typ, sort), genders in sorted(classes.items()):
        if selection and (typ, sort) != selection:
            continue
        agr = "".join(g for g in "mfn" if g in genders)
        if agr == "mfn":
            agr = "g"
        ident = f"wikt-{code}-{typ}"
        if sort == "human" and (typ, "geo_location") in classes:
            ident += "-human"
        yield ident, (f'{ident} := {typ} &\n [ MORPH.LIST.FIRST.STEM < "{literal}" >,\n'
                      f'   SYNSEM.LKEYS [ KEYAGR c-s-{agr}, KEYSORT {sort}, KEYTAG "{word}" ],\n'
                      '   TOKENS.+LIST *native-trait-list* ].\n')


# Count nouns reviewed against the source paradigms. Lower-case stems here
# belong to verbs. A stem match alone does not supply a nominal paradigm.
VERB_HOMOGRAPHS = {
    word: gender for gender, words in {
        "f": """Pacht Drossel Heirat Murmel Gestalt Mauser Kür Klammer Fackel
                Geißel Rast Schaufel Kapsel Fessel Kredenz Hechel Staffel
                Kelter Klapper Kurbel Order Buddel""",
        "m": """Lümmel Widerruf Tropf Schrei Raub Kreisel Grill Puschen Beutel
                Stoß Sporn Greif Tadel Tausch Scheffel Konter Streich Stopp Stör
                Schreck Schnorchel Verfall Schweif Steiger Belang Schmöker Polier
                Stapel Schwank Schuft Bügel Überschlag Finanzier Köder Übertrag
                Wickel Steig Kassier Verschlag Check Entscheid Unterlauf Befall
                Bewerb Wink Durchlauf Kick Auslass Verleih Verputz""",
        "n": """Fass Maul Versteck Grab Pendel Quartier Wehr Snowboard Verdeck""",
    }.items() for word in words.split()
}


# Stems with independent non-verbal entries. The source categories are
# part of the review, so a new native use triggers reconsideration.
PREDICATIVE = {"adj-non-prd-le", "adj-prd-le"}
PREDICATIVE_ADV = PREDICATIVE | {"intersect-adv-le"}
WEATHER_ADJ = {"gradable-att-le", "gradable-prd-le", "intersect-adv-le"}
OTHER_HOMOGRAPHS = {
    "Käse": ("m", {"interjection-le"}, "mass"),
    "Rum": ("m", {"intersect-adv-le", "prefix-le"}, "mass"),
    "Fett": ("n", PREDICATIVE_ADV, "mass"),
    "Kanu": ("n", {"prefix-le"}, "count"),
    "Hoch": ("n", WEATHER_ADJ | {"prefix-le"}, "count"),
    "Tief": ("n", WEATHER_ADJ, "count"),
    "Los": ("n", {"adj-prd-le", "prefix-le"}, "count"),
    "Präsent": ("n", PREDICATIVE_ADV, "count"),
    "Rüde": ("m", PREDICATIVE, "count"),
    "Reaktionär": ("m", PREDICATIVE_ADV, "count"),
    "Transparent": ("n", PREDICATIVE, "count"),
}


def homograph_sources():
    """Limit the exception to unambiguously non-nominal native entries."""
    types = collections.defaultdict(set)
    nouns = set()
    for name in ("lexicon", "quoted-lex", "GG.main.new", "GG.main.skip", "supplement", "tiger-nouns"):
        text = (ROOT / (name + ".tdl")).read_text()
        nouns.update(w.casefold() for w in re.findall(r'"_([^_"]+)_n_', text))
        for block in text.split("\n\n"):
            stem = re.search(r'(?i)\bSTEM\s*<\s*"([^"]+)"\s*>', block)
            if stem:
                typ = re.search(r':=\s*([\w-]+)', block)
                types[stem[1]].add(typ[1] if typ else "")
    return {w: ts for w, ts in types.items() if w.casefold() not in nouns}


def homograph_class(w, labels, forms, sources):
    if not w.istitle() or not SINGLE.fullmatch(w):
        return None
    genders = [GENDERS[t] for t in labels if t in GENDERS]
    if len(genders) != 1:
        return None
    if w in RECOVERED_NOUNS:
        gender, number, distribution = RECOVERED_NOUNS[w]
        if genders == [gender] and noun_forms(w, forms)[0] == number:
            return distribution
        return None
    if w in OTHER_HOMOGRAPHS and w not in sources:
        gender, types, kind = OTHER_HOMOGRAPHS[w]
        if genders[0] == gender and sources.get(w.lower()) == types:
            return kind if noun_forms(w, forms)[0] == "both" else None
    if w in VERB_HOMOGRAPHS and genders[0] == VERB_HOMOGRAPHS[w]:
        types = sources.get(w.lower())
        if w not in sources and types and all("verb-" in t for t in types):
            return "verb" if noun_forms(w, forms)[0] == "both" else None
    if w.endswith("er") and genders == ["m"] and sources.get(w) == {"place-er-le"}:
        return "resident" if noun_forms(w, forms)[0] == "both" else None
    return None


def generate(ace, image, covered=None):
    sources = homograph_sources()
    abstracts = abstract_nouns()
    known = existing()
    # A name, an adverb or a clausal predicate is not evidence for an
    # attributive adjective. Recover only the missing distribution.
    attributives = set()
    for block in (ROOT/"lexicon.tdl").read_text().split("\n\n"):
        if "adj-" in block and ("non-prd" in block or "att" in block.split(":=")[0]):
            attributives.update(re.findall(r'STEM < "([^"]+)" >',block))
    particle_keys = dict(re.findall(
        r'\bSTEM\s*< "([a-zäöüß]+)" >,\s+SYNSEM.LKEYS \[ KEYFORM ([a-z]+)-sp-form,\s+KEYREL "_\2_x_sel_rel"',
        (ROOT/"lexicon.tdl").read_text()))

    if covered is None:
        covered = probe(ace, image, known)
    decisions, signs, table, meanings, paradigms = [], {}, set(), {}, {}
    counts = collections.Counter()
    old_multi = set()
    for name in ("lexicon","GG.main.new","GG.main.skip","quoted-lex"):
        for stems in re.findall(r'(?i)\bSTEM\s*<([^>]+)>',(ROOT/(name+".tdl")).read_text()):
            old_multi.add(" ".join(re.findall('"([^"]+)"',stems)).casefold())
    predicates = set(re.findall(r'KEYREL "([^"]+)"',(ROOT/"lexicon.tdl").read_text()))
    particles = set(re.findall(r"^([a-zäöüß]+)-sp-form := sp-form_", (ROOT/"sp-types.tdl").read_text(),re.M))
    particles = {a for a in particles if "_"+a+"_x_sel_rel" in predicates}
    freq = collections.Counter()
    def indexed():
        for row in entries():
            freq[row[0], row[1]] += 1
            yield row
    names = name_paradigms(indexed())
    for w,pos,labels,forms,senses,_ in entries():
        def record(reason):
            decisions.append((w,pos,reason))
        if set(labels) & BLOCKED:
            record("historical-or-variant")
            continue
        words = w.split(" ")
        if not (SINGLE.fullmatch(w) or (pos=="noun" and multi_noun(w)) or (pos in ("adv","phrase","intj","name") and
                2 <= len(words) <= 7 and all(SINGLE.fullmatch(t) for t in words))):
            record("orthography")
            continue
        missing_attr = (pos == "adj" and w.islower() and w.casefold() in known
                        and w not in attributives and len(w) >= 4)
        reviewed_verb = pos=="verb" and any(w in group for group in REVIEWED.values())
        homograph = homograph_class(w, labels, forms, sources) if pos == "noun" else None
        if not (missing_attr or reviewed_verb or homograph) and (w.casefold() in known or w.casefold() in old_multi
                or w.replace("-", "- ").casefold() in old_multi or (
                pos == "verb" and w.endswith("en") and w[:-2].casefold() in known)):
            record("GG")
            continue
        if w in covered and pos != "verb" and not homograph:
            record("ACE-covered")
            continue
        before = len(signs)
        reason = "unsupported-pos"
        is_noun = pos == "noun" or (pos=="abbrev" and "noun" in labels)
        gender = [GENDERS[t] for t in labels if t in GENDERS]
        if is_noun:
            # Reviewed head gender. The source paradigm (Eckbälle,
            # Eckbällen) is correct, the imported gender tag is not.
            if w == "Eckball":
                gender = ["m"]
            # GG's gender unions express free variation without multiplying
            # plural readings. Never merge conflicting inflection tables.
            if len(gender)>1 and not any(set(t).intersection(GENDERS) for _,t,_ in forms):
                union = "".join(g for g in "mfn" if g in gender)
                gender = ["g" if union=="mfn" else union]
            if not w[0].isupper() or len(gender)!=1:
                record("gender-or-usage")
                continue
            number, rows = noun_forms(w,forms)
            if not number:
                record("incomplete-or-conflicting-paradigm")
                continue
        records = {}
        selected_rows = set()
        for sense_id,(glosses,usage,topics,examples) in enumerate(senses,1):
            tags = set(labels+usage)
            if tags & BLOCKED or not glosses:
                continue
            text = " / ".join(glosses)
            sample = "\n".join(examples)
            def add(typ,stem,cls,frame,sort="",extra=""):
                key = (typ,stem,cls,frame,sort,extra)
                records.setdefault(key,{})[text] = topics
            if is_noun:
                if homograph and tags & {"dialectal", "dated", "historical"}:
                    reason = "restricted-homograph"
                    continue
                if homograph and w not in RECOVERED_NOUNS and tags & {"no-plural", "no-singular", "uncountable"}:
                    reason = "restricted-homograph"
                    continue
                if homograph == "mass" and ("regional" in tags or
                        ("colloquial" in tags and w not in RECOVERED_NOUNS)):
                    reason = "restricted-homograph"
                    continue
                if homograph == "resident" and not re.search(
                        r"\b(?:Einwohner|Bewohner|Bürger|Person, die (?:in|aus))\b", text):
                    reason = "other-homograph"
                    continue
                undetermined = False
                sort = "human" if homograph == "resident" else sort_for(text,topics)
                restricted = {row for row in rows if
                              not ("no-plural" in tags and row[1].endswith("-p")) and
                              not ("no-singular" in tags and row[1].endswith("-s"))}
                if not restricted:
                    reason = "number-conflict"
                    continue
                if homograph == "mass":
                    mass = True
                    if w in {"Käse", "Rum"}:
                        sort = "food"
                    elif w == "Fett":
                        sort = "substance"
                elif number == "sg" or "no-plural" in tags:
                    # Bare singulars require independent evidence for mass usage.
                    mass = ("uncountable" in tags or sort in ("substance","food") or
                            re.search(r"\b(?:etwas|viel|wenig|genug|ohne) "+w+r"\b",sample))
                    if not mass and not re.search(r"\b(?:ein|eine|einer|einem|einen) "+w+r"\b",sample):
                        undetermined = True
                else:
                    mass = False
                if "uncountable" in tags and not mass:
                    reason = "mass-conflict"
                    continue
                if (not mass and sort == "substance") or (mass and sort == "institution"):
                    sort = "anything"
                # Irregular tables are keyed by stem, not by predicate.
                # Distinct paradigms of homonyms must not share an inflection.
                # A private key is reachable only via an attested surface form.
                if multi_noun(w):
                    # ACE irregular tables index a single token. Encode the
                    # same case sets directly for multi-token surface forms.
                    surface = {original.lower():original for original,_,_ in forms}
                    for form,rule,_ in sorted(restricted):
                        agr = rule.removeprefix("nx-dict-")+"-g"
                        add("dict-singular-noun-le" if undetermined else "mass-noun-le" if mass else "count-noun-le",
                            surface[form].replace("-", "- "), "nclass-hyphen & [ UNIAGR "+agr+" ]", "n", sort,
                            ("" if mass else "--SUBJOPT -, ")+"KEYAGR c-n-"+gender[0])
                    continue
                stem = w.lower()
                if paradigms.setdefault(stem,restricted) != restricted:
                    stem += "~"+hashlib.sha256(repr(sorted(restricted)).encode()).hexdigest()[:12]
                selected_rows.update((form,rule,stem) for form,rule,_ in restricted)
                add("dict-singular-noun-le" if undetermined else "mass-noun-le" if mass else "count-noun-le",stem,"nclass-dict","n",sort,
                    ("" if mass else "--SUBJOPT -, ")+"KEYAGR c-n-"+gender[0])
            elif pos == "name" and w[0].isupper():
                reason = "name-selection"
                selection = name_class(text, gender)
                if selection:
                    for ident, block in name_signs(w, names[w], selection):
                        signs[ident] = (w, block)
                    reason = "duplicate"
            elif (pos=="adj" and "indeclinable" in tags and w.istitle() and w.endswith("er")
                  and re.search(r"\b(?:betreffend|gehörend|stammend|gelegen|kommend)\b",text)):
                add("adj-non-prd-unflex-le",w,"pclass","a","anything")
            elif pos == "adj" and w.islower():
                reason = "adjective-paradigm"
                for typ,cls in adjective(w,tags,forms,sample):
                    if not missing_attr or typ=="adj-non-prd-le":
                        add(typ,w,cls,"a","anything")
            elif pos == "verb" and w.islower():
                reason = "frame-unreviewed"
                reviewed = FRAMES.get((w,sense_id))
                if reviewed_verb and not reviewed:
                    continue
                # In this personal-care sense the dictionary also exemplifies
                # reflexive binding of an ordinary accusative. The transitive
                # frame remains obligatory (e.g. "sie kämmt das Kind").
                if w == "kämmen" and sense_id == 1 and reviewed == "a":
                    tags = tags - {"reflexive"}
                particle = ""
                third = [f.split(" ") for f,t,pr in forms if "present" in t and "er" in pr]
                if len(third)==1 and len(third[0])==2 and particle_keys.get(third[0][1],third[0][1]) in particles and w.startswith(third[0][1]):
                    particle = third[0][1]
                if not particle and any(len(parts)>1 for parts in third):
                    continue
                if reviewed == "ia":
                    # Only simple verbs have been approved for this alternation.
                    if particle:
                        raise ValueError(f"Review particle alternation: {w}")
                    intr = verb(w, tags, forms, sample, text, reviewed="i")
                    if intr:
                        typ, stem, cls, frame, extra = intr
                        add(typ, stem, cls, frame, "situation", extra)
                    reviewed = "a"
                if particle:
                    reduced = [(f[:-len(particle)-1] if f.endswith(" "+particle) else
                                f[len(particle):] if "participle-2" in t and f.startswith(particle) else f,t,pr)
                               for f,t,pr in forms]
                    result = verb(w[len(particle):], tags-{"separable"},reduced,sample,text,particle,reviewed)
                else:
                    result = verb(w,tags,forms,sample,text,reviewed=reviewed)
                if result:
                    typ,stem,cls,frame,extra = result
                    if (reviewed == "a" and not particle and
                            w in {"duschen", "kämmen", "bügeln", "schrubben"}):
                        typ = "surface-treatment-le"
                    if particle:
                        typ = typ.replace("-verb-le","-particle-verb-le")
                        key = particle_keys.get(particle,particle)
                        extra += f', --VCOMPFORM {key}-sp-form, --VCOMPKEY "_{key}_x_sel_rel"'
                    sort = "action_sit" if w in ACCUSATIVE else "situation"
                    if reviewed == "ad" and particle:
                        # With a particle, optional first SUBCAT slots block
                        # DAT before ACC in V2. Preserve the implicit recipient
                        # through the same alternation as vor+legen.
                        extra = extra.replace("--OCOMPOPT +", "--OCOMPOPT -")
                        reduced = extra.replace("--OCOMPAGR d-n-g, --OCOMPOPT -, ", "")
                        add("trans-nerg-str-particle-verb-le", stem, cls,
                            "v_n-a-haben", sort, reduced)
                    add(typ,stem,cls,frame,sort,extra)
            elif pos == "phrase" and w in FIXED:
                stem,aux = FIXED[w]
                comp = w.rsplit(" ",1)[0]
                sel = "_"+comp.lower().replace(" ","+")+"_x_sel_rel"
                add("variable-prefix-le",comp,"pclass","", "",f'KEYFORM dict-sp-form, KEYREL "{sel}"')
                add("intrans-nerg-particle-separat-verb-le",stem,
                    "vclass-reg_+g" if stem in ("mach","spiel","red") else "vclass-irr","v_n-"+aux,"situation",
                    f'--SUBJOPT -, --VCOMPFORM dict-sp-form, --VCOMPKEY "{sel}", KEYFORM {aux}-auxf')
            elif w in ADVERBIALS and pos in ("adv","phrase"):
                kind = ADVERBIALS[w]
                add(kind+"-adv-le",w,"pclass" if kind=="scopal" else "aclass","a")
            elif pos=="adv" and w.islower() and not tags.intersection({"interrogative","relative","pronoun"}):
                reason="adverb-scope"
                if w in {"überdies","obendrein","zudem","außerdem","verständlicherweise","bekanntlich"}:
                    add("scopal-adv-le",w,"pclass","a")
                elif w in {"unisono","dichtauf","rundum","hellauf","wärmstens"}:
                    add("intersect-adv-le",w,"aclass","a")
                elif w.endswith(("weise","lings","wärts","halber","maßen","massen","seits","orts")) or re.match(r"(auf .* Weise|mit .* Art)",text):
                    add("intersect-adv-le",w,"aclass","a")
                elif re.search(r"\b(?:täglich|wöchentlich|jährlich|morgens|abends|gestern|Zeitpunkt|zeitlich|immer wieder)\b",text):
                    add("temp-adv-le",w,"aclass","a")
            elif pos=="intj" and w.islower():
                add("interjection-le",w,"pclass","","",'KEYREL "excl"')
            elif pos=="phrase":
                reason="construction-unreviewed"
        # Split distinguishable meanings. Structural entries (names, fixed
        # components, exclamations) have a CARG or selection key instead.
        for (typ,stem,cls,frame,sort,extra), readings in records.items():
            for text in (readings if frame else [""]):
                lemma = w.lower().replace(" ","+")
                if pos=="verb" and "-particle-" in typ:
                    lemma = particle+"+"+lemma[len(particle):]
                code = hashlib.sha256((w+pos+text).encode()).hexdigest()[:10]
                if missing_attr or freq[w,pos]>1 or len(senses)>1:
                    lemma += "-w"+code
                pred = f"_{lemma}_{frame}_rel" if frame else ""
                if pred:
                    meanings[pred] = [w,text]
                keys = [k for k in (extra, f'KEYREL "{pred}"' if pred else "",
                        "KEYSORT "+sort if sort else "", "MCLASS "+cls if cls else "",
                        f'KEYTAG "{w}"' if typ == "interjection-le" else "") if k]
                tokens = "*native-trait-list*"
                if typ=="adj-non-prd-unflex-le" and w.istitle():
                    tokens = "< [ +TRAIT native_trait, +CLASS.+CASE capitalized ] >"
                if typ=="variable-prefix-le" and stem[0].isupper() and " " not in stem:
                    tokens = "< [ +TRAIT native_trait, +CLASS.+CASE capitalized ] >"
                literal = '", "'.join(stem.split())
                ident = "wikt-"+code+"-"+typ
                # Identical glosses can occur with different genders (Soundso).
                # Preserve each grammatical entry with the same meaning.
                if is_noun:
                    ident += "-"+gender[0]+"-"+hashlib.sha256(stem.encode()).hexdigest()[:10]
                if cls.startswith("nclass-hyphen"):
                    ident += "-"+cls.split()[-2]
                # Retain entry IDs and the original inflection table.
                entry_type = typ
                if typ == "count-noun-le" and re.fullmatch(
                        r"(?:Montag|Dienstag|Mittwoch|Donnerstag|Freitag|Samstag|Sonntag|Sonnabend)"
                        r"(?:morgen|vormittag|mittag|nachmittag|abend|nacht)", w):
                    entry_type = "weekday-part-noun-le"
                    keys = [key.replace("--SUBJOPT -", "--SUBJOPT +").replace(
                        "KEYSORT anything", "KEYSORT time") for key in keys]
                if (w, pred) in abstracts and typ in ("count-noun-le", "dict-singular-noun-le"):
                    entry_type = "abstract-common-noun-le"
                    keys = [key.replace("--SUBJOPT -", "--SUBJOPT +") for key in keys]
                if w == "Düsternis" and pred == "_düsternis-wa1d0e33caa_n_rel" and typ == "count-noun-le":
                    entry_type = "quantity-alternating-noun-le"
                    keys = [key.replace("--SUBJOPT -", "--SUBJOPT +") for key in keys]
                if (w, pred) in SPICE_SUBSTANCES and typ == "count-noun-le":
                    entry_type = "mass-noun-le"
                    keys = [key.replace("--SUBJOPT -", "--SUBJOPT +").replace(
                        "KEYSORT anything", "KEYSORT substance") for key in keys]
                signs[ident]=(w, f'{ident} := {entry_type} &\n [ MORPH.LIST.FIRST.STEM < "{literal}" >,\n'
                    f'   SYNSEM.LKEYS [ {", ".join(keys)} ],\n   TOKENS.+LIST {tokens} ].\n')
        if len(signs)>before:
            if is_noun:
                table.update(selected_rows)
            counts[pos]+=len(signs)-before
            record("generated")
        else:
            record(reason if not records else "duplicate")
    if not signs or not table:
        raise ValueError("Empty lexicon or morphology")
    emitted = {m[1] for _,block in signs.values()
               if "MCLASS nclass-dict" in block and (m := re.search(r'STEM < "([^"]+)"',block))}
    if emitted != {stem for _,_,stem in table}:
        raise ValueError("Mismatch between inflection table and emitted stems")
    with (OUT/"wiktionary.tdl").open("w") as dst:
        print(";;; German Wiktionary contributors via Kaikki/Wiktextract, CC BY-SA 4.0",
              ";;; https://creativecommons.org/licenses/by-sa/4.0/ adapted as GG entries",
              ";;; Source SHA256 "+SHA, sep="\n", file=dst)
        prev = None
        for word, block in sorted(signs.values()):
            if word != prev:
                print(";;; https://de.wiktionary.org/wiki/"+quote(word),file=dst)
                prev=word
            print(block,file=dst)
    with (OUT/"wiktionary.tab").open("w") as dst:
        print('"; German Wiktionary contributors via Kaikki, CC BY-SA 4.0, see wiktionary.tdl',file=dst)
        for row in sorted(table):
            print(*row,file=dst)
    with (OUT/"wiktionary-senses.tsv").open("w") as dst:
        for pred,(w,gloss) in sorted(meanings.items()):
            print(pred,w," ".join(gloss.split()),sep="\t",file=dst)
    for name in ("wiktionary.tdl","wiktionary.tab","wiktionary-senses.tsv"):
        (OUT/name).replace(ROOT/name)
    with (OUT/"audit.tsv").open("w") as dst:
        writer=csv.writer(dst,delimiter="\t")
        writer.writerow(["lemma","pos","decision"])
        writer.writerows(sorted(decisions))
    print(counts,len(signs),len(table),len(meanings),flush=True)
    summarize()
if __name__ == "__main__":
    parser = argparse.ArgumentParser()
    parser.add_argument("--ace", required=True)
    parser.add_argument("--baseline", help="Existing pre-import GG image (optional)")
    parser.add_argument("--reuse-extract", action="store_true")
    args = parser.parse_args()
    if not args.reuse_extract:
        extract()
    if args.baseline:
        generate(args.ace, args.baseline)
    else:
        # Rebuilding the reference avoids filtering out our own previous import.
        with tempfile.TemporaryDirectory(dir=OUT) as tmp:
            base = Path(tmp) / "base"
            shutil.copytree(ROOT, base, ignore=shutil.ignore_patterns(".git", "build", "__pycache__"))
            (base / "wiktionary.tdl").write_text(";;; empty for lexical probes\n")
            (base / "wiktionary.tab").write_text("")
            image = Path(tmp) / "reference.dat"
            subprocess.run([args.ace, "-g", base / "ace/config.parse.tdl", "-G", image],
                           check=True)
            generate(args.ace, image)
