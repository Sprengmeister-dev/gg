# GG 1327 · Analyse der 182 lexikalischen Abbrüche aus GG 1326

## Ergebnis

Im Entwicklungskorpus sinkt die Zahl der Sätze mit mindestens einer
gemeldeten Lücke von **182 auf 36** (−80,2 %). Davon entfallen 28 auf
GSD und acht auf HDT. Der kompilierte Bestand steigt von 198.928 auf
199.062 lexikalische Zeichen. 59 der 134 zusätzlichen Zeichen sind
Eigennameneinträge. Die Ergebnisse mit unveränderten Texten und regulären
Startsymbolen lauten wie folgt.

| Stichprobe | Umfang | Lücke vorher | Lücke nachher | Analyse vorher | Analyse nachher |
|---|---:|---:|---:|---:|---:|
| Entwicklung | 1.599 | 182 | 36 | 491 | 538 |
| Erste Kontrolle, anschließend nachbearbeitet | 300 | 56 | 53 | 70 | 72 |
| Abschließende Kontrolle, alle Satz-IDs | 300 | 55 | 53 | 96 | 98 |
| Davon bisher unbenutzte, verschiedene Texte | 298 | 55 | 53 | 94 | 96 |

Von den 146 Entwicklungssätzen ohne erneute Lückenmeldung erhalten
47 mindestens eine Analyse. Weitere 95 enden ohne Ergebnis und vier
erreichen eine Ressourcengrenze. Daneben gewinnt die GG einen bisher
erfolglosen Satz ohne lexikalische Lücke. Bei einem zuvor erfolgreichen
Satz reicht der Speicher im Hauptlauf nicht mehr aus. Damit ergeben
sich 538 Erfolge, 999 andere Fehlschläge, 36 lexikalische Abbrüche und
26 Ressourcenabbrüche.

**Grenzfall dev-s198.** Die ältere Grammatik benötigt beim Nachlauf
bereits rund 918.470 KiB. Die neue stößt beim Entpacken an das Limit
von 900 MiB. Ein separater Lauf mit 1.500 MiB und 30 Sekunden liefert
eine Analyse. Unter diesen Bedingungen erhält auch hdt-s1184 eine
Analyse. Diese Nachläufe verändern die Tabelle nicht.

**Wie gut überträgt sich der Gewinn?** Die abschließende Stichprobe
zeigt nur zwei behobene Lücken, bei einem numerischen Kompositum
(hdt-s3462) und „vorgehaltener“ (hdt-s9673). Nur das Kompositum führt
zugleich zu einer Analyse. Für einen anderen Satz ohne vorherige
Lücke gibt es erstmals eine Analyse. In den Kontrollstichproben
verliert kein zuvor analysierter Satz sämtliche Analysen. Die zwei
Verbesserungen liefern wenig Evidenz für die Größe eines allgemeinen
Effekts. Die 80,2 % beschreiben die gezielt bearbeiteten Daten.
Einen Nachweis der semantischen Richtigkeit aller hinzugekommenen
Analysen oder der Abwesenheit jeder Übergenerierung liefert die
Messung nicht.

## Was ACE tatsächlich misst

Der [Ausgangslauf](lexical-coverage.md) zählt Sätze. Pro Satz meldet ACE
die erste Position, die kein lexikalisches Zeichen überspannt. Eine solche
Meldung kann auch durch die Tokenisierung oder eine unmögliche Flexionsform
entstehen. Sobald die erste Lücke behoben ist, kann eine zweite sichtbar
werden. Der neue Lauf verwendet jeweils den vollständigen Originalsatz.

Korpus und Wörterbuch wurden getrennt gehalten. Es gibt keine Abfrage
von Satz-IDs in der Grammatik. Der bisherige Umgang mit unbekannten
Eigennamen bleibt aktiv. Die neue Analyse entscheidet weder über die
Richtigkeit aller Lesarten noch über die Vollständigkeit des deutschen
Lexikons. Insbesondere zählen bei den regulären Startsymbolen auch
Fragmente als Erfolg.

## Grammatische Entscheidungen

**Valenz und Partizipien.** Das [Zusatzlexikon](../supplement.tdl)
ist Teil der einen GG. Die Einträge spezifizieren Argumentstruktur,
Stammklasse, Hilfsverb und gegebenenfalls die ausgewählte Partikel.
Das transitive „beißen“ ermöglicht „der gebissene Mann“. Bei
„anlaufen“ kommt für die inchoative Lesart eine Variante mit „sein“
hinzu. Die bisherige Analyse bleibt verfügbar. Die GG überprüft die
lexikalischen Voraussetzungen für das attributive Partizip II weiterhin.
Die Beschränkung ist sprachlich relevant, wie die [Abgrenzung von
Verbklassen bei grammis](https://grammis.ids-mannheim.de/terminologie/531)
zeigt. Für das Partizip I genügt eine allgemeine morphologische Ergänzung
um „-eln → -elnd“, auch in den Regeln mit „zu“. Bei „designen“ hat das
stammfinale n nach dem stummen g andere Flexionsfolgen als etwa bei
„rechnen“. [Duden](https://www.duden.de/rechtschreibung/designen)
belegt die Form „designt“.

**Partikel und Objektreihenfolge.** Die theoretische Orientierung liefert
[Müller (2000), German Particle Verbs and the Predicate Complex](https://hpsg.hu-berlin.de/~stefan/Pub/part-complex.html).
Die konkrete Implementierung ist ein eigener Vorschlag für die GG.
Bei abgetrennter Partikel baut die GG die Ergänzungen vom rechten Rand
auf. Bisher blieb hier die Reihenfolge der Valenzliste unverändert,
während beim nicht getrennten Verb die Umstellung verfügbar war.
Die zusätzliche Projektion `eps-part-dat-acc` vertauscht die beiden
Listenpositionen beim Aufbau von rechts. Die beiden obligatorischen
Nominalphrasen mit Dativ und strukturellem Akkusativ bleiben mit den
ursprünglichen Argumenten strukturidentisch. Die Variante setzt eine
abgetrennte Partikel ohne weiteres Verbalkomplement voraus.

| Beispiel | ARG2 von „unterschieben“ | ARG3 |
|---|---|---|
| Er schiebt der Frau den Brief unter. | Brief | Frau |
| Den Brief schiebt er der Frau unter. | Brief | Frau |
| Er hat der Frau den Brief untergeschoben. | Brief | Frau |

„Er schiebt den Brief der Frau unter“ kann auch einen nominalen Genitiv
enthalten. Die Tests prüfen die Argumente sämtlicher Lesarten des
dreiwertigen Prädikats. Sie verlangen keine erzwungene Eindeutigkeit
für die gesamte Wortfolge.

**Ziffern und Maße.** Die [amtlichen Regeln zu Ziffern und Bindestrichen](https://grammis.ids-mannheim.de/rechtschreibung/6159)
motivieren Schreibungen wie „17-jährig“. Für ältere Korpustexte lässt
die GG hier auch die historische Zusammenschreibung „17jährig“ zu.
Die Zahl und die Maßbasis bleiben im Prädikat erhalten. Die Endung
durchläuft die reguläre Adjektivflexion. Ein eigener Tokentyp und die
Suche im normalen Lexikon verhindern, dass die Regel andere unbekannte
Adjektive abdeckt. Die beiden Schreibungen werden deshalb in der
Auswertung als dieselbe morphologische Aufgabe behandelt.

Bei mehrgliedrigen technischen Komposita wie „32-Bit-Prozessor“ bleibt
der nominale Kopf für Genus und Flexion zugänglich. Die interne Struktur
des numerischen Erstglieds ist in der Semantik noch zusammengefasst.
Bezeichnungen wie „3/97“ erhalten die Lesart als Heftnummer nur nach
einem Publikationshinweis. Die Analyse von Maßangaben orientiert sich am
[Formzusammenfall bei deutschen Maßausdrücken](https://grammis.ids-mannheim.de/kontrastive-grammatik/3675).
Kürzel für Längen-, Flächen- und Gewichtsmaße werden nur unmittelbar nach einer Zahl expandiert. Das Eurozeichen wird wie „Euro“ behandelt.
Die Anbindung eines nachfolgenden Stoffnomens bleibt abhängig von der
vorhandenen Syntax der GG.

**Schrift und Register.** Die Verarbeitung von verkürztem „es“ nach
ausgewählten Verbformen orientiert sich an [§ 80 zum Apostroph](https://grammis.ids-mannheim.de/rechtschreibung/6212).
Die Endmarkierung mit drei Punkten bleibt von vier Punkten unterschieden,
vgl. [§ 78 zu Auslassungspunkten](https://grammis.ids-mannheim.de/rechtschreibung/6210).
Für digitale Alltagstexte behandeln wir freistehende Emoticons am rechten
Rand versuchsweise als Satzschluss. Das ist eine Modellierungsentscheidung.
Das Zeichen bleibt als eigene Regel im Baum sichtbar. Emotionen erhalten
dadurch keine zusätzlichen Wahrheitsbedingungen in der MRS.

**Eigennamen.** Ein geschlossenes Inventar ergänzt Personen, Unternehmen
und Produktnamen einschließlich mehrgliedriger Bezeichnungen. Hier ist
der Zugewinn domänenspezifisch. Es gibt keine produktive Annahme, dass
am Satzanfang jedes großgeschriebene Wort ein Name sei. Titel verlangen
einen Namen als Bezug. Bei „Sieben“ setzt der neue Nachnameneintrag
satzinterne Großschreibung voraus. Das Zahlwort bleibt erhalten.
Die Ellipsenregel für ausgelassene Nomen prüft die Identität des von ihr
eingeführten abstrakten Prädikats mit der Selektion des Modifikators.
Damit kann „Dr.“ kein ausgelassenes Nomen modifizieren und „Sieben“
anschließend als Uhrzeit hinzutreten.

## Überprüfung auf Übergenerierung

[Die Gegenproben](../tests/lexical_residual.py) prüfen Flexion, die
lexikalische Herkunft, MRS-Verknüpfungen, Kasus, überzählige Lesarten
und Schreibfehler. Ein isoliertes positives Ergebnis würde beispielsweise
bei einer als Name geratenen Form keine korrekte Nominalflexion belegen.

Der bisherige [Idiomtest](../tests/wiktionary.py) verlangte, dass
„Er biss die Flinte ins Korn“ überhaupt keine Analyse bekommt. Mit
transitivem „beißen“ ist eine wörtliche Analyse syntaktisch möglich,
auch wenn sie pragmatisch fernliegt. Die neue Prüfung verlangt explizit
die Verknüpfung mit dem Akkusativobjekt und schließt die Lesarten
„sterben“ und „aufgeben“ in allen Analysen aus. „Er biss dem Mann“
und „Er biss der Flinte ins Korn“ bleiben Negativproben.

## Abgrenzung der Restfälle

Die Kategorien sind eine manuelle Einschätzung der ersten gemeldeten
Position. Bei „perfect“ ist beispielsweise ein englischer Einschub
ebenfalls denkbar. Die folgenden Beispiele zeigen, warum eine Quote von
null auf diesen Rohdaten kein geeignetes alleiniges Optimierungsziel ist.

* **24 wahrscheinliche Schreibabweichungen.** Dazu zählen „würklich“,
  „errreicht“, „tiptop“, „lizensiert“ und „des öfteren“. Die regulären
  Formen [tipptopp](https://www.duden.de/rechtschreibung/tipptopp),
  [lizenzieren](https://www.duden.de/haeufige_fehler/lizensieren) und
  [des Öfteren](https://grammis.ids-mannheim.de/rechtschreibung/D)
  bleiben von diesen Eingaben unterschieden.
* **Sieben Fälle von Interpunktion oder Segmentierung.** Darunter sind
  zwei Vorkommen von „empfehlen....“, ein unvollständiger Klammerausdruck
  sowie ungewöhnlich platzierte Apostrophe und Anführungszeichen.
* **Fünf fremdsprachige Fälle.** Dazu gehören englische Überschriften
  und englische Ausdrücke in deutschen Sätzen. Eine Analyse eines
  eingebetteten englischen Ausdrucks würde eine eigenständige Beschreibung
  des Sprachwechsels erfordern.

In einer separaten Diagnose wurde in jedem der 24 Fälle nur die erste
beanstandete Schreibung versuchsweise geändert. Sechs Sätze bekamen
mindestens eine Analyse, 16 erreichten ohne Lückenmeldung keine Analyse,
einer traf auf ein Ressourcenlimit und einer auf die nächste Lücke
(„etc.“ vor der schließenden Klammer). Diese Eingriffe gehören weder zur
Grammatik noch zur primären Messung. Bei „würklich“ blieb etwa ein
weiterer Fehler im Satz bestehen, der über die Namensanalyse abgedeckt
sein kann. Die Spalte `manual_probe` dient der Fehlersuche, nicht als
Goldstandard für die richtige Schreibweise.

## Messprotokoll

Die [Ergebnistabelle](lexical-residual.tsv) enthält nur Satzkennungen und
Kategorien. `gg1326` ist die Ausgangsmessung. `first_audit` erfasst den
Zwischenstand vor der Prüfung von „Dr. Sieben“ und „MacWorld Expo“.
`final` bezeichnet den abschließenden Durchlauf. `lex` steht für eine
unüberbrückte lexikalische Position, `ok` für mindestens eine Analyse,
`zero` für einen erfolglosen Lauf ohne solche Meldung und `limit` für
eine Ressourcenüberschreitung.

* **dev** enthält die [1.599 ursprünglichen Entwicklungssätze](lexical-coverage.md).
  Sie dienten zur Entwicklung der Änderungen.
* **control** umfasst 150 Sätze aus UD German GSD train und 150 weitere
  aus HDT dev. Der erste Lauf hatte bei „MacWorld Expo“ eine frühere
  Analyse verloren. Der Name wurde daraufhin nachgearbeitet. Die
  Stichprobe dient deshalb nur noch der Kontrolle.
* **blind** ist eine nach Abschluss der Grammatikänderungen gezogene
  zweite Stichprobe aus den gleichen Quellen. Die 300 Satz-IDs sind
  disjunkt zu den anderen 1.899. Die Auswertung kennzeichnet mit
  `blind-repeat` zusätzlich zwei Texte, die bei einem Vergleich ohne Beachtung der Groß- und Kleinschreibung schon vorkamen. Für die Beurteilung des Transfers zählen
  die 298 verschiedenen, zuvor unbenutzten Texte. Über frühere Arbeit
  am gesamten Wörterbuch oder zufällige inhaltliche Überlappung sagt
  die Trennung der Stichproben nichts aus.

Für jede Messung die zugehörige Grammatik mit ACE kompilieren und mit
der gleichen Version von [lexical_coverage.py](../scripts/lexical_coverage.py)
auswerten. Es gelten die Parseroptionen der [Ausgangsmessung](lexical-coverage.md).
Die Dateien für GSD dev und HDT dev sind dort durch SHA-256 identifiziert.
GSD train hat SHA-256
`6cb1b600029292fb7bf60531a1d6d7824544791d732c0f7abae8102a2ac337bf`.

```sh
python3 scripts/lexical_coverage.py build/gg.dat gsd.conllu hdt.conllu --workers 5 > build/dev.jsonl
python3 scripts/lexical_coverage.py build/gg.dat gsd-train.conllu hdt.conllu --control --workers 2 > build/control.jsonl
python3 scripts/lexical_coverage.py build/gg.dat gsd-train.conllu hdt.conllu --blind --workers 3 > build/blind.jsonl
```
