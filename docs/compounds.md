# Nominale Komposition in GG 1314

13. Dezember 2026 · Entwicklungsstand gegen `58a3942` · ACE 0.9.34

## Was die Grammatik leisten soll

In *die neue Spracherkennung* bestimmt *Erkennung* das Genus, im Dativ *mit den Sprachbüchern* liefert *Buch* den Umlaut und die Pluralflexion. *Sprach-* schränkt die Bedeutung ein. Eine Analyse als beliebiger Eigenname kann einen vollständigen Satzbaum liefern und trotzdem alle drei Generalisierungen verfehlen. Deshalb messen wir auch die Wortstruktur, Kongruenz, semantische Bindung und die Behandlung unbekannter Namen.

## Empirische und theoretische Grundlage

- [Donalies, IDS grammis](https://grammis.ids-mannheim.de/fragen/3038) beschreibt die Regelmässigkeit von s nach bestimmten Ableitungssuffixen und den Unterschied zwischen einfachen und komplexen Erstgliedern. Die [Terminologie des IDS](https://grammis.ids-mannheim.de/systematische-grammatik/551) unterscheidet dabei Flexionsformen und eigentliche Fugenelemente. Wir sprechen für die Implementierung neutral von Kompositionsformen. Ein s wird nicht pauschal als Genitiv übersetzt.
- [Krott et al., zu Analogien bei deutschen Komposita](https://www.sfs.uni-tuebingen.de/~hbaayen/publications/KrottEtAlLCP.pdf) motivieren die Berücksichtigung der Wortfamilie des Erstglieds. Die Grammatik verwendet ein begrenztes Inventar lizenzierter Formen. Die Experimente begründen weder dessen genaue Grösse noch jede einzelne Entscheidung.
- [GermaNet, Kompositazerlegung](https://uni-tuebingen.de/en/faculties/faculty-of-humanities/departments/modern-languages/department-of-linguistics/chairs/associated-research-groups/general-and-computational-linguistics/ressources/lexica/germanet/description/compounds/) dokumentiert rekursive Kopf-Modifikator-Zerlegungen. Für die Implementierung in GG wählen wir eine typisierte lexikalische Regel. Der [Überblick von Bonami](https://depts.washington.edu/hpsg2011/pp/Bonami.pdf) zeigt die Bandbreite morphologischer Modellierungen in HPSG.
- Für die Bedeutung verwenden wir [Minimal Recursion Semantics](https://www.cl.cam.ac.uk/~aac10/papers/mrs.pdf). Die Richtung der Argumente folgt GGs vorhandener Analyse für verbundene Nomina in [rule-types.tdl](../rule-types.tdl).

## Analyse im Lexikon

[compound-types.tdl](../compound-types.tdl) beschreibt eine unäre lexikalische Konstruktion. Die Tochter ist ein nominaler Stamm. Das Erstglied ist als Kompositionsform mit Prädikat in der Regel kodiert. Die Verwendung der ACE-Präfixoperation realisiert die Zeichenfolge. Sie behauptet keinen Affixstatus für *Sprach-* und keine freie syntaktische Zugänglichkeit des Erstglieds.

1. Das rechte Nomen liefert über Strukturteilung unter anderem `CAT` mit Valenz, `UNIAGR`, `MORPH.HEAD`, `MCLASS`, `KEY`, `HOOK` und `NONLOC`. Die Mutter ist als referenzielles Nomen modifizierbar. Ihre Relationsliste kann mehrere Prädikationen enthalten.
2. Die Regel setzt einen nativen alphabetischen Stamm vor der Endflexion voraus. Die Übereinstimmung von `LR.U` und `MCLASS.U` ordnet die Bildung vor der Umlautoperation ein. Für *Sprachbuch* entsteht dadurch ein einziger morphologischer Weg. Das bestehende Orthographielimit von ACE begrenzt die Rekursion.
3. Der linke Teil erhält einen eigenen Index, ein nominales Prädikat und einen unterspezifizierten Quantor mit qeq-Bindung. Der Kopf behält seinen referenziellen Index. Der Beitrag von *Bücher-* erzwingt keine Pluralkongruenz des Gesamtworts.
4. `--NN-SITE` beginnt beim HOOK des rechten Stamms und verweist nach jedem Schritt auf den zuletzt eingeführten linken Teil. Dadurch bekommt *Spracherkennungssoftware* die Lesart *[[Sprach + Erkennung]s + Software]*. Die beiden Relationen teilen jeweils das Label ihres Bezugsnomens.

```text
software(x)     compound_rel(ARG1 x, ARG2 y)
erkennung(y)    compound_rel(ARG1 y, ARG2 z)
sprache(z)
```

Das Schema lässt Ereignisvariablen und Quantoren weg. Die Interpretation als Software **für** Erkennung und Erkennung **von** Sprache ist plausibel. Die MRS selbst behauptet diese Rollen nicht. Bei mehreren linken Teilen bevorzugt das Verfahren strukturell die Linksklammerung. Lexikalisierte Teilwörter können weitere Zerlegungen ergeben. Eine freie Enumeration aller Klammerungen und eine automatische Lesartenwahl sind offen.

## Wann steht ein s?

[455 Formen](../compound-inflr.tdl) verbinden sich mit passenden nominalen Köpfen. Ausgangspunkt waren wiederkehrende Familien im GG-Lexikon, darunter Kandidaten mit mindestens zehn Zerlegungen mit bekanntem nominalem Rest, und gezielte Ergänzungen. Die Zählung ist ein Vorschlagsverfahren. Die Liste ist im Quelltext überprüfbar. Sie umfasst auch gekürzte, erweiterte und pluralähnliche Formen wie *Sprach-*, *Küchen-* und *Bücher-*.

| Kontrast | Entscheidung |
|---|---|
| Arbeitsbericht, Arbeitbericht, Arbeitssbericht | Nur *Arbeits-* vor *Bericht* |
| Arbeitsstelle, Arbeitstelle | Das zweite s der korrekten Form gehört zu *Stelle* |
| Bildungs-, Gesundheits-, Möglichkeits-, Freundschafts-, Qualitäts-, Informations- | s bei diesen ausgewählten Ableitungsfamilien |
| Haus, Glas | Das s gehört zum Stamm. Kein weiteres s vor *Bericht* |
| Arbeitgeber, Arbeitnehmer | Gespeicherte Wörter bleiben selbständig verfügbar |
| Schadenersatz / Schadensersatz, Schiffreise / Schiffsreise | Beide belegten Varianten im GG-Lexikon bleiben erhalten |

Eine falsch geschriebene Form war zuvor teilweise als geratener Name analysierbar. [compound_joins.py](../tests/compound_joins.py) erzeugt für 77 s-Familien und 20 Familien ohne zusätzliches s [Diagnoseregeln](../compound-check-inflr.tdl). Sie prüfen am echten nominalen Rest inklusive Flexion, ob eine konkurrierende Schreibung mit fehlendem oder zusätzlichem s vorliegt. Die Endungen werden nur im lizenzierten Inventar ausgewertet. Es gibt keine automatische Freigabe für jede beliebige Zeichenfolge auf *-ung*.

Die Diagnose kann selbst keine weitere Komposition speisen. [Die lexikalischen Filter](../lfr.tdl) entfernen nach unmittelbar vorausgehendem Determinierer die geratene nominale Konkurrenz bei normaler Grossschreibung und verwerfen anschliessend alle Diagnosekanten vor der Syntax. Ein vorhandener echter Lexikoneintrag oder eine korrekte alternative Zerlegung bleibt erhalten. Der Schutz gilt gezielt in diesem Kontext. Freistehende Wörter, Namen, Zitate und andere Kontexte können weiterhin eine Namensanalyse erhalten. Für weitere Familien muss man die Varianten empirisch prüfen. Zum Aktualisieren nach Änderungen am Inventar dient `python3 tests/compound_joins.py --write`.

Gespeicherte Vollformen haben Vorrang, etwa *Sprachwissenschaft*. Die bisherige Bindestrichanalyse bleibt erhalten. Ein einzelnes Wort zwischen Anführungszeichen darf als Erwähnung dienen. Nach ausgewählten Klassifikatoren wie *Firma* kann die enge Apposition bei kompatiblem Kasus und Singular den Namen bevorzugen. *Heute kauft die Firma Sprachbücher* behält sein Pluralobjekt. In *Ich empfehle der Firma Spracherkennung* kann die Heuristik die beabsichtigte artikellose Objektlesart unterdrücken. Das ist eine bekannte Grenze der frühen Entscheidung.

GG enthält jetzt auch den Kopf *Gutschein*. Für 13 Einträge wurde die in GG über `--SUBJOPT` mitgesteuerte artikellose Verwendung geöffnet, darunter *Erkennung*, *Schutz* und *Verarbeitung*. Die Änderungen betreffen auch die Grundwörter. Eine kontextabhängige Trennung zwischen zählbarer und nicht zählbarer Verwendung bleibt wünschenswert.

## Messung

**Historische Kontrolle.** Für die [79 früheren Treffer](../tests/compound-history.tsv), die unter `58a3942` fehlten, ergab das Nachspielen unter `013dde5`, `5d30a83`, `d578f3d` und `5e9469c` der Reihe nach 79, 69, 2 und 0 Treffer. Die 67 Fälle aus dem Übergang zur Grossschreibungsprüfung lassen sich mit `--ignore-case` unter `58a3942` wieder analysieren, 45 direkt und 22 im zweiten Versuch. Darunter sind Fehlanalysen wie die verbale Deutung von *Dank* in *Vielen Dank* und die nominale Deutung von *paar* als *Paar*. Auch legitime grossgeschriebene Adjektive in Namen wie *Europäische Kommission* sind betroffen. Die anderen zwölf Ausfälle sind damit zeitlich eingegrenzt, ihre Ursachen sind nicht durchgehend geklärt. Keiner der 79 Fälle wird durch die Kompositaregeln wiedergewonnen. Die strikte Grossschreibung bleibt aktiv.

**Kontrollierte Tests.** In zwölf femininen Nominalgruppen mit je drei Artikeln bleiben alle zwölf korrekten Kombinationen erhalten. Unter den 24 falschen Kombinationen sinkt die Zahl akzeptierter Sätze von 14 auf null. Der Kontrollsatz *Die Sprachsteuerung funktioniert* nutzt beispielsweise einen gespeicherten Eintrag. Die übrigen [gezielten Prüfungen](../tests/compounds.py) erfassen auch Kongruenz, Adjektive, PP-Anschluss, Satzzeichen, Eigennamen, Rekursion und die Bindung der MRS-Argumente. 92 gezielte Sätze, 271 Fugenproben und 455 Produktivitätsproben bestehen ebenso wie die bisherigen 367 Tests. Die Produktivitätsprobe kombiniert jede Form mit einem von sechs Köpfen und schliesst in der Stammdatei aufgeführte Vollformen aus. Sie prüft die formale Ableitbarkeit. Wie natürlich jedes synthetische Wort klingt, bleibt offen.

**Korpus.** [Einzelergebnisse](../tests/compound-coverage.tsv) für die 799 Entwicklungseingaben von [UD German GSD](https://universaldependencies.org/treebanks/de_gsd/index.html) und 800 aus [UD German HDT](https://universaldependencies.org/treebanks/de_hdt/index.html), gezogen mit Python `random.Random(1311).sample` in Dateireihenfolge. Vergleich am selben Text mit CH-Standard, strikter Grossschreibung und strictpunct. ACE erhält pro Eingabe vier Sekunden, je 900 MB für Chart und Entpacken und liefert höchstens eine Analyse. Die zweite Stufe nutzt die Wortartschätzung des Explorers bei sicher zugeordneten Hinweisen bis 320 Zeichen. Es zählen auch Fragmente. Die Daten wurden für die Entwicklung verwendet und ergeben keine unabhängige Schätzung für das gesamte Deutsche.

| Eingaben mit mindestens einer Analyse | GG 1314 vorher | Mit Komposition |
|---|---:|---:|
| Direkt | 428 | 434 |
| Zusätzlich durch Wortartschätzung | 102 | 93 |
| Insgesamt | 530 | 527 |

Die sechs zusätzlichen Direkttreffer waren zuvor im Zweitversuch enthalten. Die drei fehlenden Treffer stammten alle aus dem Zweitversuch. Die alte erste Analyse von `dev-s493` enthielt ein geratenes Nomen für *Lichtmaschine*. Auch *wegen kaputter Maschine* ist problematisch. `hdt-s109612` ist die artikellose Überschrift *Zeitschriftentitel und Börsenname*. Bisher stand für *Börsenname* ein Name in der MRS. In `hdt-s2622` wurde *GeldKarte* als unbekanntes Nomen geraten. Die Binnengrossschreibung passt zu einer Marke. Sie soll nicht generell für gewöhnliche Komposita zugelassen werden. Alle drei Eingaben verdienen eine eigenständige Analyse.

**Qualität der ersten Analyse.** Für alle Treffer wurde die erste MRS mit einem Zeitlimit von sechs Sekunden erneut erzeugt. Ein Warnsignal ist `named_rel` auf genau der Zeichenspanne eines als NOUN annotierten UD-Tokens. Wir ordnen die Token von links nach rechts im Originaltext zu und überspringen expandierte Mehrworttoken. Das Signal fällt insgesamt von 156 auf 130 Eingaben. In den 527 gemeinsam analysierten Sätzen sinkt es von 154 auf 130. Es verschwindet 26-mal, etwa bei *Geburtstagsgutschein*, *Hausbesuch*, *Küchenstudio* und *Datenverlust*. In zwei Eingaben kommt es hinzu, bei *KPMG-Direktor* und *E-Mails*. Alle 26 verbesserten Fälle enthalten jetzt mindestens eine Kompositionsrelation. Der Indikator ersetzt keine manuelle Beurteilung, zumal ein Ausdruck im Kontext tatsächlich ein Name sein kann. Die Zahl der ersten Analysen mit mindestens einem `compound_rel` einschliesslich bestehender Bindestrichanalysen steigt von 95 auf 137. Die Zahl mit einem unbekannten Prädikat sinkt von 90 auf 81.

Die Tabelle kodiert Erfolg mit `ok`, fehlende lexikalische Abdeckung mit `lex`, erfolglose Suche mit `zero`, Speicher- und Zeitgrenzen mit `mem` und `timeout` sowie fehlende Werte mit einem Strich. Die Spalten `named_noun` sind binär, `compound` zählt Relationen. Das native Abbild wächst von rund 281 auf 346 MiB. Die beobachteten Mediane im Direktlauf lagen bei 46 und 55 ms. Die Läufe waren parallelisiert und die Rechnerlast war unterschiedlich. Daraus lässt sich kein isolierter Laufzeitaufwand der neuen Regeln ableiten.

## Nachprüfen

Nach dem [Kompilieren](../README.md#parse-a-sentence) prüft der folgende Aufruf auch die Konsistenz der generierten Fugenregeln.

```sh
python3 tests/regression.py build/gg.dat
printf '%s\n' 'Der Arbeitsbericht ist gut.' 'Der Arbeitbericht ist gut.' \
  'Die Spracherkennungssoftware funktioniert.' | ace -g build/gg.dat -n 1
```

Die äusseren Eingaben sollen jeweils eine Analyse liefern, die mittlere keine. Für die letzte Eingabe müssen zwei verknüpfte `compound_rel` vorliegen. Die Tests lesen die Ableitung und die MRS direkt aus ACE, vor jeder Gruppierung im Explorer.
