"""Build the GG lexical component from German Wiktionary (Kaikki JSONL)."""
import argparse
import collections
import csv
import gzip
import hashlib
import json
from pathlib import Path
import re
import subprocess
import tempfile
import shutil
from urllib.parse import quote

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
            if not SINGLE.fullmatch(form) or not form[0].isupper():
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
        (r"(Speise|Lebensmittel|Gebäck|Suppe|Käse|Brot|Obstsorte)\b", "food"),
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
    result = []
    if strong and "predicative-only" not in tags:
        result.append(("adj-non-prd-le",cls))
    if copula and "attributive-only" not in tags:
        result.append(("adj-prd-le",cls))
    return result


def verb(w,tags,forms,examples,gloss):
    if not w.endswith("en") or tags.intersection({"separable","reflexive","impersonal","auxiliary",
                                                  "modal","irregular","ditransitive"}):
        return
    stem = w[:-2]
    slots = paradigm(forms)
    # The stem-final consonant controls epenthesis and the 2sg ending.
    dental = stem.endswith(("d","t"))
    sec = "est" if dental else "t" if stem.endswith(("s","z","x","ß")) else "st"
    third = "et" if dental else "t"
    past = third+"e"
    if not examples or not all(slots[frozenset(keys.split())] == {stem+end} for keys,end in
        [("present ich","e"),("present du",sec),("present er sie es",third),
         ("past ich",past),("subjunctive-ii ich",past)]):
        return
    part = slots[frozenset(["participle-2","perfect"])]
    if part not in ({stem+third},{"ge"+stem+third}) or slots[frozenset(["auxiliary","perfect"])] != {"haben"}:
        return
    cls = "vclass-reg_"+("+" if part == {"ge"+stem+third} else "-")+"g"
    if tags.intersection({"transitive","intransitive"}) == {"transitive"}:
        if w not in ACCUSATIVE and re.search(r"\b(jemandem|jemandes|sich|einander|einer Sache)\b",gloss):
            return
        # A transitivity label alone is insufficient. Look for accusative
        # evidence or passive use in the examples of this very sense.
        if w not in ACCUSATIVE and not (
                re.search(r"\b(jemanden|etwas)\b",gloss) or
                re.search(r"\b"+stem+r"(?:e|st|t|te|ten|en) (?:den|einen|ihn|mich|dich)\b",examples)
                or re.search(r"\b(?:wurde|wird|wurden|werden) (?:\w+ ){0,4}"+next(iter(part))+r"\b",examples)):
            return
        return ("actor-transitive-le" if w in ACCUSATIVE else "trans-nerg-str-verb-le",
                stem, cls, "v_n-a-haben", "--COMPOPT -, --SUBJOPT -, KEYFORM haben-auxf")
    if tags.intersection({"transitive","intransitive"}) == {"intransitive"} and re.search(
            r"\b(?:ich|er|sie|wir|du|[A-ZÄÖÜ]\w+) "+stem+r"(?:e|st|t|te|ten|en)[.!?]",examples,re.I):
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


def generate(ace, image, covered=None):
    known = existing()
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
    freq = collections.Counter((w,pos) for w,pos,*_ in entries())
    for w,pos,labels,forms,senses,_ in entries():
        def record(reason):
            decisions.append((w,pos,reason))
        if set(labels) & BLOCKED:
            record("historical-or-variant")
            continue
        words = w.split(" ")
        if not (SINGLE.fullmatch(w) or (pos in ("adv","phrase","intj","name") and
                2 <= len(words) <= 7 and all(SINGLE.fullmatch(t) for t in words))):
            record("orthography")
            continue
        if w.casefold() in known or w.casefold() in old_multi or (
                pos == "verb" and w.endswith("en") and w[:-2].casefold() in known):
            record("GG")
            continue
        if w in covered and pos != "verb":
            record("ACE-covered")
            continue
        before = len(signs)
        reason = "unsupported-pos"
        is_noun = pos == "noun" or (pos=="abbrev" and "noun" in labels)
        gender = [GENDERS[t] for t in labels if t in GENDERS]
        if is_noun:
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
        for glosses,usage,topics,examples in senses:
            tags = set(labels+usage)
            if tags & BLOCKED or not glosses:
                continue
            text = " / ".join(glosses)
            sample = "\n".join(examples)
            def add(typ,stem,cls,frame,sort="",extra=""):
                key = (typ,stem,cls,frame,sort,extra)
                records.setdefault(key,{})[text] = topics
            if is_noun:
                undetermined = False
                sort = sort_for(text,topics)
                restricted = {row for row in rows if
                              not ("no-plural" in tags and row[1].endswith("-p")) and
                              not ("no-singular" in tags and row[1].endswith("-s"))}
                if not restricted:
                    reason = "number-conflict"
                    continue
                if number == "sg" or "no-plural" in tags:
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
                stem = w.lower()
                if paradigms.setdefault(stem,restricted) != restricted:
                    stem += "~"+hashlib.sha256(repr(sorted(restricted)).encode()).hexdigest()[:12]
                selected_rows.update((form,rule,stem) for form,rule,_ in restricted)
                add("dict-singular-noun-le" if undetermined else "mass-noun-le" if mass else "count-noun-le",stem,"nclass-dict","n",sort,
                    ("" if mass else "--SUBJOPT -, ")+"KEYAGR c-n-"+gender[0])
            elif pos == "name" and w[0].isupper():
                reason = "name-selection"
                if re.search(r"\b(?:Vorname|Familienname|Nachname)\b",text):
                    add("proper-noun-le",w,"","", "human","KEYAGR c-s-"+(gender[0] if len(gender)==1 else "g"))
                elif len(gender)==1 and gender[0] in "mf" and re.search(
                        r"\b(?:[A-Za-zäöüßÄÖÜ]*[Ff]luss|Bach|Gewässer|Kanton|Berg|Gebirgszug|See|Insel)\b",text):
                    add("proper-noun-det-le",w,"","","geo_location","KEYAGR c-s-"+gender[0])
                elif gender == ["n"] and re.search(r"\b(?:[A-Za-zäöüßÄÖÜ]*[Ss]tadt|Dorf|Gemeinde|Land|Ort|Ortsteil|Ortschaft|Staat|Bundesland|Kanton|Insel)\b",text):
                    add("proper-noun-le",w,"","","geo_location","KEYAGR c-s-n")
            elif (pos=="adj" and "indeclinable" in tags and w.istitle() and w.endswith("er")
                  and re.search(r"\b(?:betreffend|gehörend|stammend|gelegen|kommend)\b",text)):
                add("adj-non-prd-unflex-le",w,"pclass","a","anything")
            elif pos == "adj" and w.islower():
                reason = "adjective-paradigm"
                for typ,cls in adjective(w,tags,forms,sample):
                    add(typ,w,cls,"a","anything")
            elif pos == "verb" and w.islower():
                reason = "frame-unreviewed"
                particle = ""
                third = [f.split(" ") for f,t,pr in forms if "present" in t and "er" in pr]
                if len(third)==1 and len(third[0])==2 and third[0][1] in particles and w.startswith(third[0][1]):
                    particle = third[0][1]
                if particle:
                    reduced = [(f[:-len(particle)-1] if f.endswith(" "+particle) else
                                f[len(particle):] if "participle-2" in t and f.startswith(particle) else f,t,pr)
                               for f,t,pr in forms]
                    result = verb(w[len(particle):], tags-{"separable"},reduced,sample,text)
                else:
                    result = verb(w,tags,forms,sample,text)
                if result:
                    typ,stem,cls,frame,extra = result
                    if particle:
                        typ = typ.replace("-verb-le","-particle-verb-le")
                        extra += f', --VCOMPFORM {particle}-sp-form, --VCOMPKEY "_{particle}_x_sel_rel"'
                    add(typ,stem,cls,frame,"action_sit" if w in ACCUSATIVE else "situation",extra)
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
                if w.endswith(("weise","lings","wärts","halber","maßen","massen","seits","orts")) or re.match(r"(auf .* Weise|mit .* Art)",text):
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
                if freq[w,pos]>1 or len(senses)>1:
                    lemma += "-w"+code
                pred = f"_{lemma}_{frame}_rel" if frame else ""
                if pred:
                    meanings[pred] = [w,text]
                keys = [k for k in (extra, f'KEYREL "{pred}"' if pred else "",
                        "KEYSORT "+sort if sort else "", "MCLASS "+cls if cls else "",
                        f'KEYTAG "{w}"' if typ in ("proper-noun-le","interjection-le") else "") if k]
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
                signs[ident]=(w, f'{ident} := {typ} &\n [ MORPH.LIST.FIRST.STEM < "{literal}" >,\n'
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
