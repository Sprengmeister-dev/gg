# GG 1326 · Lexikalische Abdeckung und Dativ des Beurteilers

## Was hat sich im Wörterbuch geändert?

ACE kompiliert 198.928 Lexikoneinträge gegenüber 186.661 in GG 1325.
Davon stammen 134.771 aus dem [Wörterbuchimport](wiktionary.md)
(bisher 122.599). Die bisherigen Eintragskennungen bleiben erhalten.
Das abgeleitete Wörterbuch beruht auf dem deutschen Wiktionary über
Kaikki/Wiktextract und steht unter CC BY-SA 4.0. Quellen, Lizenz und
Attribution sind im verlinkten Importbericht dokumentiert.

Die 198.901 unterschiedlichen Schreibungen im Quelldatensatz verteilen
sich nach der Entscheidung des Generators wie folgt.

| Entscheidung | Schreibungen |
|---|---:|
| Mindestens ein Zeichen erzeugt | 110.588 |
| In der GG bereits belegt | 30.815 |
| Bereits von ACE abgedeckt | 18.744 |
| Zur Prüfung zurückgestellt | 38.754 |

Ein Treffer sagt nichts über die Vollständigkeit der Lesarten aus.
Mehrere Bedeutungen oder Flexionsformen können eigene Zeichen erfordern.
Die Ansicht im Explorer kann 115.124 Prädikate mit Glossen verbinden.

* Bei Adjektiven prüft der Import fehlende attributive Verwendungen auch
  dann, wenn dieselbe Schreibung etwa als Name oder Adverb bekannt ist.
  Belege mit Kopula und morphologische Muster helfen bei der Klassifikation.
* Verben erhalten je nach Beleg unterschiedliche Valenzrahmen. Bei
  Partikelverben wird die Schreibung der Partikel auf die interne Kennung
  der GG zurückgeführt, etwa bei „zurückgegeben“. Stammwechsel und
  Partizipformen werden mit den vorhandenen Flexionsregeln abgeglichen.
  Für „saß“ bleibt die schweizerische Variante über die bestehende
  Rechtschreibregel zugänglich. Ein zweiter Stamm würde Lesarten verdoppeln.
* 8.151 Einträge für Bindestrichnomen bilden belegte Formen samt
  Kasus- und Numerusinformation ab. Technische Erstglieder wie „x86“
  in „x86-Prozessor“ erhalten eng begrenzte Tokenisierungsregeln.
  Für „USB-Stick“ kann neben dem Wörterbucheintrag weiterhin eine
  zusätzliche Zerlegung entstehen.
* Ergänzte Flexionsmuster erfassen unter anderem „höhere“, „kürzeste“,
  „neueste“ und „dauern“. Uhrzeiten behalten ihren Wert als CARG.
  „19:44 Uhr“ und „09:04“ sind zugelassen, „29:75 Uhr“ scheitert.

## Warum scheiterte „Dem Ingenieur ist nichts zu schwer.“?

„Der Ingenieur schläft.“ und „Nichts ist zu schwer.“ waren bereits
analysierbar. Es fehlte eine Stelle für die Person, für die ein bestimmtes
Maß überschritten wird. Der [Dativus iudicantis bei IDS grammis](https://grammis.ids-mannheim.de/terms/view/2038)
und die [Beschreibung bei LEO](https://dict.leo.org/grammatik/deutsch/Satz/Satzglied/Objekt/Dativ.xml?lang=de)
motivieren die Anbindung an die Gradkonstruktion.

Die neue Regel `judge-degree-rule` übernimmt die reguläre MOD-Verbindung.
Bei einem prädikativen Adjektiv im Positiv ohne offene Ergänzung kann
vorangestelltes „zu“ oder „allzu“ bzw. nachgestelltes „genug“ eine
Adjektivphrase mit genau einer zu sättigenden Dativstelle bilden.
Die gewöhnliche Gradmodifikation bleibt ohne diese Stelle verfügbar.
Die Regel enthält weder ein bestimmtes Adjektiv noch ein bestimmtes Nomen.

In der MRS verweist ARG1 von „zu“ auf die Eigenschaft „schwer“, ARG2
auf den Ingenieur. ARG1 von „schwer“ verweist auf die durch „nichts“
quantifizierte Variable. Der Explorer zeigt die Person als **Perspektive**
an. Die Verknüpfung funktioniert auch bei anderer Wortstellung und im
Nebensatz. Adverbiale Fälle wie „Er fährt mir zu schnell.“ bleiben offen.

[16 Tests zur Gradkonstruktion](../tests/degree_judge.py) prüfen die
semantischen Verknüpfungen, gewöhnliche Dative, Akkusativ, doppelte
Dative und Modifikatoren ohne entsprechende Lizenz.
[30 weitere Tests](../tests/lexical_expansion.py) prüfen unter anderem
die tatsächlich verwendeten Stämme, Prädikate und Flexionsregeln.
Eine zufällig verfügbare Namensanalyse genügt dabei nicht.

## Abdeckung im Entwicklungskorpus

Die [Einzelergebnisse nach Satz-ID](lexical-coverage.tsv) vergleichen
die archivierte Messung von GG 1325 mit GG 1326. Die Stichprobe umfasst
799 Sätze aus UD German GSD dev und 800 aus UD German HDT dev
(Python `random.Random(1311).sample`). Sie diente auch zur Fehlersuche.
Eine unabhängige Evaluation auf ungesehenem Material steht aus.

| ACE-Ergebnis | GG 1325 | GG 1326 |
|---|---:|---:|
| Mindestens eine Analyse (ok) | 442 | 491 |
| Lexikalische Lücke (lex) | 326 | 182 |
| Keine Analyse ohne gemeldete Lücke (zero) | 815 | 905 |
| Ressourcenlimit (limit) | 16 | 21 |

Die Zahl der Sätze mit lexikalischer Lücke sinkt um 44,2 % (GSD von
121 auf 70, HDT von 205 auf 112). Gezählt wird nur die erste von ACE
gemeldete Lücke pro Satz. Bei 144 Sätzen entfällt die Meldung. Davon
erhalten 38 eine Analyse, 101 bleiben ohne Analyse und fünf erreichen
ein Ressourcenlimit. Elf weitere Erfolge stammen aus der Gruppe ohne
gemeldete Lücke. Alle 442 bisherigen Erfolge bleiben erhalten.

Ein Erfolg kann eine Fragmentanalyse sein. Er belegt weder die richtige
Lesart noch die Vollständigkeit der Analyse. Zu den offenen Fällen gehören
Zahlen mit Bindestrich, Eigennamen, Schreibfehler und Verben wie
„ankämpfen“. Automatisch zugewiesene Valenzrahmen bleiben überprüfbare
Hypothesen. Eine pauschale Wortartenvermutung würde die Messung verzerren.

### Reproduktion

Jeweils die zum Tag passende Grammatik kompilieren und mit dem Skript
aus GG 1326 messen. Der Lauf verwendet die regulären Startsymbole,
strikte Interpunktion, keine POS-Vermutung und maximal eine Analyse.
Für GG 1326 gelten 14 Sekunden und jeweils 900 MiB für Chart und
Entpacken. Grenzfälle können je nach Rechner und Last schwanken.

```sh
python3 scripts/lexical_coverage.py build/gg.dat gsd.conllu hdt.conllu --ace ../native/ace > build/coverage.jsonl
```

SHA-256 der verwendeten Entwicklungsdaten in der Reihenfolge GSD, HDT

```
01e8e674973592747ffe9a8c77fcf9d2f5936a8484e731ad4f76254318a8952c  gsd.conllu
4f5572e341b2333d069643215247c767a75dbbbe6977efa95091ac459e9a7231  hdt.conllu
```
