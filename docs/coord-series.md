# Mehrgliedrige Ellipsen und gemeinsame rechte Ränder

GG 1319, 13. Dezember 2026. Die Analyse erweitert die [binären Konstruktionen](hoehle.md). Die Unterscheidung zwischen ausgelassenem Verb und gemeinsamem Material am rechten Rand orientiert sich an [Höhle (1983), Beispiele (2) und (3a,b)](https://www.ling.uni-potsdam.de/~thiersch/Hoehle83.pdf#page=3). Die [Merkmalsstrukturen](../coord-ellipsis-types.tdl), die [Kombinationsregeln](../coord-ellipsis.tdl) und die semantische Rekonstruktion sind eigene Vorschläge für GG.

## Was wird geteilt?

In *Peter trinkt Bier, Maria Wein und Karl Tee* wird *trinkt* einmal ausgesprochen. Die Analyse enthält drei Trinkereignisse. Jedem Ereignis sind genau die Person und das Getränk seines Teilsatzes zugeordnet. In *Peter kauft, Maria liest und Hans verkauft das Buch* sind alle drei Verben ausgesprochen. In der Lesart mit gemeinsamem Objekt haben die drei Ereignisse denselben Objektindex. Diese beiden Fälle erfordern unterschiedliche Identitäten in der Merkmalsstruktur.

| Eingabe | Vorhersage |
| --- | --- |
| Peter trinkt Bier, Maria Wein, Hans Wasser und Karl Tee. | Vier Ereignisse mit drei rekonstruierten Verben |
| Ich glaube, dass Karl den Kater füttert, Heinz den Hund und Maria die Katze. | Das erste Verb liefert die Relation für zwei weitere Teilsätze im Komplement. |
| Ich glaube, dass Peter Bier, Maria Wein und Karl Tee getrunken hat. | Der letzte Verbkomplex liefert Lexem, Perfekt und Kongruenzanforderungen. |
| Den Kater füttert Karl, den Hund Heinz und die Katze Maria. | Die drei Objekte gehen ihren Subjekten voraus. |
| Peter gibt Hans das Buch, Karl dem Kind die Zeitung und Heinz der Frau den Brief. | Empfänger und Thema wechseln bei jedem Schritt. |
| Er hat den Mann gesehen und ich ihm geholfen. | Nur das Hilfsverb fehlt rechts. Die Partizipien verlangen unterschiedliche Kasus. |
| Er kommt und hat Zeit. | Beide Verben beziehen sich auf dieselbe Person. Der Nominativ erfüllt je eine andere lexikalische Funktion. |

### Lokale Verknüpfung

Die Struktur wächst rechtsrekursiv. Jeder Schritt verbraucht sichtbares Material. Die Grammatik braucht weder eine feste Zahl von Lücken noch ein frei einsetzbares leeres Verb. Die Reihentypen verwenden zwei getrennte Verweise. Der eine identifiziert das unmittelbar folgende Prädikat für die lexikalischen Bedingungen. Der andere (`--TARGET`) verweist auf die semantische Wurzel des gesamten folgenden Abschnitts. In einer Dreierreihe verbindet die erste Konjunktion also das erste Ereignis mit der Koordination der beiden weiteren Ereignisse. Die MRS verknüpft jeweils Index und Label über `L-INDEX`, `R-INDEX`, `L-HNDL` und `R-HNDL`. Die Rechtsverzweigung ist eine Festlegung der Repräsentation. Sie entscheidet keine beliebigen Lesarten des Skopus bei gemischten Konjunktionen.

* `--ORDER` erhält die Stellungsvariante entlang der Reihe. Objektvoranstellung und dreistellige Rahmen haben eigene Anschlüsse. Kasus, Reflexivbindung und lexikalische Einschränkungen gelten auch für spätere Glieder.
* `cc-delimited` setzt ein wirkliches Komma am Vorgänger mit `--COORD-SEP +` und `strictpunct` voraus. Hier führt die Konstruktion eine `implicit_coord_rel` ein. Bei *und* und *oder* liefert das Wort selbst die Relation.
* Ein ausgesprochenes finites Verb am gemeinsamen rechten Rand muss mit den Subjekten verträglich sein. Beim Gapping kann die Person wechseln, wie in *Ich trinke Bier, du Wein, er Wasser.* Eigene ausgesprochene Hilfsverben werden lokal auf Kongruenz geprüft.
* Bei *kommt und hat* bleibt der Unterschied zwischen internem und externem Argument in den beiden Valenzrahmen bestehen. Die Zusatzregel verlangt den entsprechenden Kontrast. *Peter schläft und lacht* erhält weiterhin nur eine Analyse.

### Gemeinsames Nomen und gemeinsame Partikel

In *Karl tritt für die grosse und Heinz tritt für die kleine Lösung ein* haben Karl und Heinz unterschiedliche Lösungen im Sinn. Beide Nominalphrasen erhalten dasselbe nominale Prädikat mit je eigenem Index. Das jeweilige Adjektiv bezieht sich auf diesen lokalen Index. Im ersten Teil bleibt das nominale Prädikat ohne Textanker. Die Partikel *ein* ist mit beiden Verben verknüpft. Der [Lexikoneintrag](../lexicon.tdl) für *eintreten für* selektiert die Präposition und die Partikel auch ausserhalb der Koordination.

In *Ich glaube, dass Karl für die grosse und du glaubst, dass Heinz für die kleine Lösung eintritt* teilen sich die eingebetteten Sätze das ganze Schlussverb. Die beiden Matrixprädikate behalten jeweils ihren eigenen propositionalen Inhalt. Die für beide Konstruktionen zuständigen Typen verlangen kompatible Präpositionalformen und nominale Merkmale. Die Ableitung mit einem gemeinsamen finiten Verb prüft zusätzlich Person und Numerus.

Der Explorer zeigt rekonstruiertes Material wie *[Lösung]* in der vereinfachten Semantik. Im kompakten Baum markieren VP ∅ und die zuschaltbaren Bezüge die Lücken. Die vollständige Ansicht und die Merkmalsansicht behalten die ursprüngliche ACE-Ableitung. Die Reihenfolge der Ereignisse im Explorer folgt den verknüpften Indizes und Labels, unabhängig von der Reihenfolge der Relationen in der ACE-Ausgabe.

## Was die Tests belegen

Die [311 Regressionseingaben](../tests/coord_series.py) umfassen 14 Verben in sechs Konfigurationen. Zu den 84 positiven Kombinationen kommen 168 Varianten mit unpassendem Kasus im zweiten oder dritten Teil und 59 weitere Fälle. Geprüft werden unter anderem fünfgliedrige Reihen, die Argumentzuordnung, getrennte Ereignisse, das gemeinsame Objekt, Kongruenz, fehlende Trennzeichen und gewöhnliche Koordination. Bei mehrdeutigen Negativkontrollen wird die unzulässige Konstruktion ausgeschlossen. So kann *Wein und Hans* unabhängig eine koordinierte NP sein, aber kein vollständiges drittes Subjekt-Objekt-Paar.

Gemessen mit ACE auf Apple Silicon bei strenger Zeichensetzung und Grossschreibung. Die Zahlen bezeichnen Ableitungen vor Gruppierung im Explorer.

| Eingabe | Alle Ableitungen | Davon mit der untersuchten Regel |
| --- | ---: | ---: |
| Er kommt und hat Zeit. | 1 | 1 |
| Karl tritt für die grosse und Heinz tritt für die kleine Lösung ein. | 7 | 1 |
| Ich glaube, dass Karl für die große und du glaubst, dass Heinz für die kleine Lösung eintritt. | 1 | 1 |
| Ich glaube, daß Karl für die große und sie glaubt, daß er für die kleine Lösung eintritt. | 25 | 1 |
| Ich glaube, dass Karl für die große und Maria glaubt, dass Heinz für die kleine Lösung eintritt. | 969 | 1 |

Die letzte Zeile ist eine zusätzliche Belastungsprobe mit einer Ausgabegrenze von 2500. GG 1318 lieferte bereits 880 Ableitungen. Im neuen Stand verwenden 88 weitere den zusätzlichen Valenzrahmen für *eintreten für* ausserhalb der neuen Randkonstruktion. Die gesuchte Ableitung ist Nummer 46. Die Zahl der Ableitungen ist kein Mass für die Zahl plausibler Bedeutungen. Die Tests belegen das Vorhandensein und die Struktur der Zielanalyse. Sie bewerten die übrigen Lesarten dieses Beispiels nicht einzeln.

## Geltungsbereich

Die Rekursion erfasst parallele Argumentfolgen. Bei Objektvoranstellung und dreistelligen Folgen werden die mittleren Gruppen durch Kommas eingeleitet. Die neuen Perfektmuster verwenden *haben*. Die kombinierte Teilung von Nomen und Partikel ist auf zwei passende Präpositionalgruppen mit bestimmtem Artikel und attributivem Adjektiv begrenzt. Die eingebettete Variante erfasst je ein *dass*-Komplement pro Matrixsatz. Freie Wechsel der Satzgliedfolge, beliebig tiefe Einbettung bei geteilter Peripherie und eine allgemeine pragmatische Auswahl der Lesarten sind damit nicht abgedeckt.
