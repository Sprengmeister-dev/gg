# Wie kann ein einziges „getrunken“ zwei Ereignisse ausdrücken?

GG 1317 · 13. Dezember 2026 · Nicolai Kilian

*Er hat roten und sie weissen getrunken.* ist mit einem passenden Kontext gut verständlich. Wenn vom Wein die Rede ist, trinkt er roten Wein und sie trinkt weissen Wein. Das Beispiel vereint drei Erscheinungen.

1. Bei *roten* und *weissen* bleibt das Bezugsnomen unausgesprochen. Die [Adjektivellipse](nominal-support.md) aus GG 1316 liefert für beide Objekte je einen eigenen Referenten. Dass es sich um Wein handelt, ergibt sich aus dem Kontext.
2. Nach *sie* wird das finite Hilfsverb mitverstanden (*Gapping*). Hier sind *sie hat* und *sie haben* möglich. Das ausgesprochene *hat* stimmt mit *er* überein und legt den Numerus von *sie* nicht fest.
3. Das Partizip *getrunken* steht nur am rechten Rand und wird in beiden Teilsätzen interpretiert (*Right Node Raising*). Beide Vorgänge stehen im Perfekt.

## Was teilt die Koordination?

[Reich, Beispiele 27 und 28](https://nds.uni-saarland.de/papers/reich/ellipsis-hsk-semantik-reich09.pdf#page=11) unterscheidet die Bedingungen für Tilgung am Rand und für Gapping im Deutschen. Für die semantische Analyse ist die Asymmetrie bei [Crysmann (2003), Abschnitt 4.4 und Schluss](https://web.stanford.edu/group/cslipublications/cslipublications/FG/2003/crysmann.pdf) entscheidend. Bei einem gemeinsam ausgesprochenen Kopf können die Ereignisse unabhängig bleiben. Bei einem gemeinsam genutzten Argument beziehen sich beide Verben auf denselben Referenten.

| Eingabe | Was die neue Lesart ausdrückt |
| --- | --- |
| *Ich trinke Bier und du Wein.* | Das zweite Verb wäre *trinkst*. Die Person richtet sich nach *du*. |
| *Peter hat Bier getrunken und Maria Wein.* | *Maria* und *Wein* sind die Argumente eines zweiten Trinkereignisses im Perfekt. |
| *Peter hat Bier und Maria hat Wein getrunken.* | Zwei finite Hilfsverben, ein ausgesprochenes Partizip. |
| *Peter hat Bier und Maria Wein getrunken.* | Auch das zweite Hilfsverb bleibt unausgesprochen. |
| *Peter kauft und Maria liest das Buch.* | In der Lesart mit geteiltem Objekt kaufen und lesen die Beteiligten dasselbe Buch. |

Die Umsetzung ist eine eigene, lokal begrenzte HPSG-Analyse für ACE. Crysmann arbeitet mit Linearisierungsdomänen. Hier erfassen binäre Regeln die Reihenfolge der ausgesprochenen Bestandteile. Die Idee, verbliebene Phrasen über ihre grammatischen Funktionen mit dem Verb zu verbinden und die zweite Prädikation semantisch aufzubauen, ist auch in der [konstruktionsbasierten Untersuchung von Abeillé, Bîlbîie und Mouret (2014)](https://doi.org/10.1075/cal.15.07abe) zu finden. Deren Daten stammen aus dem Französischen und Rumänischen.

## Grammatik und Semantik

Die [Regeln](../coord-ellipsis.tdl) beginnen bei *und* oder *oder* und dem rechten Subjekt. Die [Typen](../coord-ellipsis-types.tdl) speichern die beiden Subjekt-Objekt-Paare, die Verbrelationen und den Konnektor lokal in `cc-frame`. Jeder Schritt kombiniert zwei ausgesprochene Bestandteile. Erst die vollständige Koordination kann als Satz auftreten. Es gibt weder frei einsetzbare leere Verbformen noch eine Umschreibung der Eingabe.

- Das ausgesprochene Vollverb muss genau ein nominales Objekt auswählen. Beide Subjekte stehen im Nominativ. Auf beiden Seiten muss der vom Verb verlangte Akkusativ oder Dativ passen. Beim gemeinsamen Objekt müssen beide Verben dieselbe Nominalphrase akzeptieren. Reflexiva sind dort ausgeschlossen.
- Die [lexikalischen Beschränkungen](../le-types.tdl) für das zweite Argumentpaar laufen über `cc-selection`. So kann *eine Runde* in *Peter lief einen Marathon und Maria eine Runde* als Strecke dienen. *Den Mann* erfüllt diese Bedingung nicht. Reflexivbindung wird für jede Seite getrennt geprüft, etwa in *Er sieht sich und ich mich*.
- Bei fehlender finiter Form teilt `cc-recovered` die Tempus- und Modusmerkmale. Ausgesprochene Hilfsverben erfüllen jeweils ihre eigene Kongruenz. Die Perfektkonstruktion verlangt ein mit *haben* verträgliches Partizip. Offene Verbkomplemente oder Extraktionsabhängigkeiten sind ausgeschlossen. Diese letzte Bedingung verhindert etwa eine unvollständige Ableitung von *Peter sagt ihm und Maria mir* über *Bescheid sagen*.
- Bei gleichem Vollverb teilt `cc-same-verb` den Prädikatsnamen `PRED`. In der MRS erhält jedes Verb ein eigenes Ereignis `ARG0` und ein eigenes Label. Die Konjunktion verbindet beide über `L-INDEX`, `R-INDEX`, `L-HNDL` und `R-HNDL`. Die erste Relation trägt die Zeichenposition des Vollverbs, auch wenn dieses am rechten Rand steht. Die rekonstruierte Relation hat die Position `<-1:-1>`. Beim geteilten Objekt bleiben beide Verben verankert und teilen `ARG2`.

Im Explorer zeigt **Bezüge** die Stelle des mitverstandenen Verbs durch einen offenen Kreis am Ende einer gestrichelten orangen Linie. Rosa markiert ein gemeinsam genutztes Partizip oder Objekt. Die Semantikansicht ordnet die Argumente ihren Ereignissen zu. Die Bögen beruhen auf der Ableitung und den Ereignisverknüpfungen. Die Wortfolge der Eingabe bleibt unverändert.

## Kontrolle der Übergenerierung

Die [218 Regressionseingaben](../tests/coord_ellipsis.py) wurden mit strenger Interpunktion und Grossschreibung ohne Wortartschätzung gegen GG 1316 verglichen. Die Tests prüfen die Regel, die beiden Ereignisse, ihre Argumente und die Verknüpfung durch die Konjunktion. Beim Ausgangssatz prüfen sie zusätzlich die Farbe jedes Objekts, das Perfekt beider Ereignisse und die beiden Numerusvarianten von *sie*.

| Teilmenge | Eingaben | Schon in GG 1316 analysierbar | Jetzt analysierbar | Neue Ableitungen |
| --- | ---: | ---: | ---: | ---: |
| 14 Verben in je vier Mustern | 56 | 22 | 56 | 56 |
| Falscher Objektkasus links oder rechts | 112 | 19 | 19 | 0 |
| Farbadjektive mit Ellipse | 4 | 0 | 4 | 8 |
| Weitere positive Fälle | 15 | 2 | 15 | 26 |
| Geteiltes Objekt | 4 | 4 | 4 | 4 |
| Negative Kontrollen ohne Analyse | 17 | 0 | 0 | 0 |
| Kontrollen mit anderen Lesarten | 10 | 10 | 10 | 0 |

Die 19 analysierbaren Kasusproben zeigen, warum die blosse Zahl akzeptierter Sätze als Test nicht genügt. Alle 27 bisherigen Ableitungen dieser 19 Eingaben bleiben erhalten. Keine benutzt die neue Konstruktion. Über alle 218 Eingaben blieben die bisherigen MRS einschliesslich ihrer Häufigkeiten unverändert. Bei *Er hat roten und sie hat weissen getrunken* etwa stehen neben der neuen Lesart weiterhin zwei ältere Analysen mit einem Vollverb *haben*.

Bei den 1 599 [GSD- und HDT-Eingaben](compounds.md) blieben dieselben 435 Sätze analysierbar. In beiden Versionen gab es 370 lexikalische Lücken, 782 weitere erfolglose Analysen und 12 Speicherabbrüche. Fünf Zeitüberschreitungen im parallelen Lauf wurden einzeln mit zwölf Sekunden pro Satz in beiden Versionen nachgeprüft. Der Vergleich prüft die Abdeckung pro Satz. Er liefert keine Aussage zur Richtigkeit jeder einzelnen Lesart oder zur Häufigkeit der Konstruktion in anderen Textsorten.

## Grenzen

Die neuen Regeln erfassen zwei subjektinitiale aktive Verbzweitsätze mit je einem nominalen Objekt. Sie unterstützen einfache finite Verben sowie Perfekt und Plusquamperfekt mit *haben*. Weitere Ergänzungen, freie Wortstellung, eingeschobene Modifikatoren, Nebensätze, längere Verbgruppen und mehrgliedrige Ellipsen bleiben ausserhalb dieser Analyse. Auch Kontrastakzent, Diskursplausibilität und die Identität des ausgelassenen Nomens werden nicht ermittelt.

In der normalen CH-Analyse liefert *Er hat roten und sie weissen getrunken.* genau zwei Lesarten, ebenso in DE mit *weißen*. Bei erzwungener zusätzlicher Wortartschätzung liefert die CH-Eingabe weitere sechs ältere Analysen mit einer generischen Adverblesart für *weissen*. Die Oberfläche bietet diese Schätzung erst an, wenn die reguläre Analyse scheitert.
