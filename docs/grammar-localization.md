# Wo scheitert GG 1335?

Die Diagnose untersucht alle 2.199 IDs des [bisherigen Vergleichs](nominal-heads.tsv).
Sie umfasst die Entwicklungsstichprobe mit 1.599 Eingaben und zwei weitere
Stichproben zu je 300 aus [UD German GSD](https://github.com/UniversalDependencies/UD_German-GSD)
und [UD German HDT](https://github.com/UniversalDependencies/UD_German-HDT).
Das sind Ausschnitte der Baumbanken. Alle Stichproben dienen jetzt der
Entwicklung. Wiederholte Texte mit eigener ID bleiben erhalten.

Die [Einzeldiagnosen](localization.tsv) und die [Rangliste](localization-ranking.tsv)
enthalten keine Satztexte. Der lokal erzeugte HTML-Bericht enthält den
Originaltext, Filter, Gegenproben und aufklappbare Merkmalskonflikte.

## Ergebnis

Alle 2.199 Statuswerte entsprechen der gespeicherten GG-1335-Messung.
Die frühere Übersicht enthielt einen Zählfehler von einer Eingabe.
826 Eingaben haben mindestens eine Analyse einschließlich möglicher
Fragmente (37,56 %). Bei 142 meldet ACE eine lexikalische Lücke,
bei 55 ein Ressourcenlimit. Die übrigen 1.176 verteilen sich wie folgt.

| Befund | Eingaben | Nächster Prüfschritt |
|---|---:|---|
| Zwei vorhandene Teilstücke ohne gemeinsame passive Kante | 802 | Anschlüsse, Wortlesarten und dokumentierte Konflikte prüfen |
| Mindestens ein Wort ohne zuordenbare passive Abdeckung | 146 | Lexikalische Filter, Schreibung, Tokenzuordnung prüfen |
| Durchgehende Kante ohne zulässige Wurzel im gepackten Wald | 100 | Startbedingungen und erreichte Kategorien vergleichen |
| Wurzelkandidat ohne fertige Lesart | 89 | Entpacken und Schlussprüfung untersuchen |
| Kette von Teilstücken ohne lokalisierbare Grenze | 37 | Diskontinuität, Tokenisierung und abweichenden Aufbau prüfen |
| Ohne durchgehende Kette und ohne eindeutige Zuordnung | 2 | Chart manuell prüfen |

Von den 802 Eingaben haben 459 genau eine minimale Textspanne und 343
mehrere. Für 203 Eingaben gibt es an mindestens einer solchen Grenze
einen protokollierten Typkonflikt. Bei 239 der 826 erfolgreichen Eingaben
fehlt ebenfalls mindestens eine von UD nahegelegte Teilstruktur.
Ein einzelner Befund beweist weder einen Fehler der GG noch einen Fehler im Text.

## Welche Konstruktionen verdienen eine Prüfung?

| UD-Muster | Auffällig bei Nulltreffern | Auffällig bei Treffern | Verglichene Nulltreffer | Überschuss |
|---|---:|---:|---:|---:|
| Präposition und Nomen | 122/643 | 9/447 | 607 | 102,30 |
| Determinierer und Nomen | 56/772 | 0/609 | 734 | 51,00 |
| Attributives Adjektiv und Nomen | 45/534 | 4/371 | 500 | 35,11 |
| Koordinierte Nomen | 76/139 | 19/76 | 116 | 32,12 |

Der erste Ansatzpunkt sind Präpositionalgruppen. Die Beispiele reichen von
festen Wendungen über Namen und Titel bis zu artikellosen Abstrakta.
Bei nominaler Koordination sind auffällige Grenzen auch in erfolgreichen
Sätzen häufig. Eine gemeinsame Lockerung der Artikelpflicht oder der
Koordinationsregeln wäre aus diesen Daten nicht begründbar.

## Verfahren

Das Verfahren verbindet die Idee des [Error Mining von van Noord (2004)](https://aclanthology.org/P04-1057/)
mit der Nutzung von Teilanalysen in einer großen HPSG wie bei
[Zhang und Kordoni (2008)](https://aclanthology.org/L08-1026/).
Projektion, Gewichtung und Gegenproben sind eigene heuristische Entscheidungen
für die GG. Sie verändern keine Grammatikregel.

1. Der optionale ACE-Beobachter protokolliert passive Kanten nach der
   Chartkonstruktion und vor dem Entpacken. Ein kürzester Pfad durch den
   gerichteten Chart minimiert die Zahl der Teilstücke. Bei Gleichstand
   zeigt der Bericht eine der Möglichkeiten. Eine Kante garantiert weder
   die richtige Kategorie noch eine vollständig entpackbare Ableitung.
2. CoNLL-U-Oberflächenformen werden exakt im Text verankert. Verschmolzene
   Formen teilen sich eine Spanne. Interne Trennungen solcher Formen sind
   ausgeschlossen. Am Rand werden nicht alphanumerische Zeichen für den
   Abgleich ignoriert. ACE erhält den Originaltext mit regulärer Interpunktion.
3. Ein UD-Kopf wächst beidseitig um unmittelbar angrenzende, vollständige
   und zusammenhängende abhängige Teilbäume. Satzzeichen zählen dabei
   nicht als eigene Köpfe. Beide Teile müssen passive Kanten mit demselben
   Anschlussknoten besitzen. Fehlt eine Kante über das Ganze, bleibt die
   Verbindung als Kandidat erhalten, sofern sie keinen kleineren Kandidaten
   einschließt. Mehrere Zerlegungen derselben Spanne bleiben sichtbar.
   UD-Abhängigkeiten entsprechen besonders bei Verbzweitstellung, Kopula,
   Koordination und Mehrwortlexemen nur bedingt HPSG-Konstituenten.
4. ACE protokolliert bis zu drei verschiedene Regeln pro Grenze beim
   tatsächlichen Fehlschlag der letzten Tochter einer binären Unifikation.
   Typen sind ungeordnet. Schnellfilter, unäre Regeln, weitere Töchter
   und Entpacken bleiben außerhalb dieses Protokolls. Der Bericht zählt,
   in wie vielen erfolgreichen Sätzen dieselbe Regel, Tochter, derselbe
   Pfad und das Typenpaar auch bei vorhandener Gesamtkante vorkamen.
   Kein Chart überschritt die Grenze von 96 Knoten oder das Ereignisbudget.
5. Für alle durchgehenden Kanten ohne Lesart prüft ein separater Lauf
   mit ACE `-O`, ob im gepackten Wald eine Wurzel verfügbar ist. In der
   TSV steht dafür `full` mit `forest=zero` bzw. `forest=ok`.
6. Für die Rangliste zählt pro Eingabe und Muster jeweils höchstens eine
   Gelegenheit und ein minimaler Ausfall. Es zählen nur Eingaben mit
   vollständiger Kantenkette und Verbindungen unterhalb der gesamten
   Textspanne. Der Pfeil weist vom Kopf zum abhängigen Wort. Nach
   ID-Präfix (dev, train, hdt) und Länge (1–7, 8–14 usw. ohne Satzzeichen)
   werden Gruppen mit mindestens drei erfolgreichen Vergleichssätzen
   herangezogen. Pro Gruppe ist der Überschuss die beobachtete Anzahl
   auffälliger Nulltreffer abzüglich der Anzahl aller prüfbaren Nulltreffer
   mal der Auffälligkeitsrate bei Treffern. Die Summe ist eine deskriptive
   Priorität. Muster können sich überlappen. Der Wert sagt keine gewinnbaren
   Sätze voraus. Die ungeschichteten Brüche beziehen auch Gruppen ohne
   ausreichende Vergleichsdaten ein.

## Was ändern gezielte Gegenproben?

Für die Nominalprobe wählt das Skript je Eingabe ein Nomen an einer
auffälligen Stelle. Bei fehlender passiver Abdeckung hat das betroffene
Wort Vorrang. Sonst kommen Kopf oder abhängiges Wort einer minimalen
Grenze infrage. Sofern verfügbar, wird separat ein weiteres Nomen
außerhalb dieser Auswahl ersetzt. Innerhalb jeder Gruppe entscheidet
der kleinste SHA-256-Wert aus ID und Tokenposition. Der Kontrolltausch
kann somit auch ein Wort im weiteren Umfeld der auffälligen Stelle betreffen.

Die Ersatzformen von *Mann*, *Frau* und *Kind* folgen dem annotierten
Kasus und Numerus sowie im Singular dem Genus. Getestet wird der gesamte
veränderte Satz unter den ursprünglichen Bedingungen mit normalem ACE.
Die Ausgangssätze scheiterten alle regulär.

| Art des Eingriffs | Eingriffe | Treffer | Nulltreffer | Limit |
|---|---:|---:|---:|---:|
| Nomen ohne passive Abdeckung | 37 | 9 | 27 | 1 |
| Nomen an einer lokalen Grenze | 504 | 15 | 488 | 1 |
| Vergleichsnomen | 476 | 0 | 475 | 1 |

In 473 vollständig ausgewerteten Paaren half 23-mal ausschließlich der
gezielte Austausch. In den übrigen 450 Paaren half keiner der Eingriffe.
65 Sätze boten kein Vergleichsnomen. Drei Paare erreichten auf einer
Seite das Limit. Die Kandidaten unterscheiden sich in Häufigkeit, Länge
und syntaktischer Funktion. Die Auswahl ist auch durch die verfügbaren
UD-Merkmale beschränkt. Eine Präzisionsschätzung für alle Fehler oder
eine garantierte Steigerung der Abdeckung lässt sich daraus nicht ableiten.

Besonders ergiebig pro Versuch sind die **Nomen ohne passive Abdeckung**.
Etwa bei `dev-s143` ermöglicht der Austausch von *Lob* gegen *Kind*
eine Analyse. Hier lohnt sich zuerst der Blick auf die verfügbare
Wortform und die lexikalische Filterung. Unter den häufigen syntaktischen
Mustern verdienen Präpositionalgruppen die erste Untersuchung.

Eine weitere explorative Probe setzt bei direkt benachbarter Präposition
und singularischem Nomen ohne annotierten Determinierer einen bestimmten
Artikel ein. Die 64 Varianten liefern 12 Treffer, 49 Nulltreffer und
3 Limits. Zwei Varianten beruhen auf auffälligen Nominativangaben.
Ohne sie bleiben 11 Treffer auf 62 Varianten. Bei `train-s2169`
erzeugt die Nominativannotation *unter der Parteichef* und ACE findet
dennoch eine Lesart. Das ist ein Kandidat für einen Negativtest.
Auch *zu dem Abend* kann die Konstruktion von *zu Abend essen* verändern.
Die Rohdaten behalten solche Fälle zur Überprüfung. Kein Gegenversuch
zählt als neuer Treffer der Originalgrammatik auf dem Originalsatz.

## Reproduktion

Die Eingabedateien liegen lokal im ACE-Build. Die folgenden Befehle laufen
aus dem GG-Verzeichnis. Für weitere CoNLL-U-Dateien kann das Manifest
entfallen. Die IDs müssen eindeutig sein. Für einen neuen Lauf ein frisches
Ausgabeverzeichnis verwenden. Der Analysemodus benötigt den begleitenden
ACE-Quellstand mit `gg-diagnose.h`. Die Gegenproben verwenden normales ACE.

```sh
(cd ../ace-fork && bash apple-silicon/build.sh --diagnose)
a=../ace-fork/build
d=build/diagnosis
python3 -B scripts/chart_diagnosis.py --ace "$a/ace-diagnose" --image "$a/gg.dat" \
  --manifest docs/nominal-heads.tsv --out "$d" "$a/coverage/gsd-train.conllu" \
  "$a/coverage/gsd.conllu" "$a/coverage/hdt.conllu"
python3 -B scripts/localize.py "$d" --ace "$a/ace" --image "$a/gg.dat"
python3 -B scripts/determiner_probe.py "$d" --ace "$a/ace" --image "$a/gg.dat"
python3 -B scripts/root_probe.py "$d" --ace "$a/ace" --image "$a/gg.dat"
python3 -B scripts/diagnosis_report.py "$d"
python3 -B tests/test_localization.py
python3 -B tests/diagnostic_ace.py "$a/ace" "$a/ace-diagnose" "$a/gg.dat"
```

Die Standardgrenzen liegen bei 14 Sekunden und je 900 MiB für Chart
und Entpacken. Die Ausgaben `index.html`, `sentences.tsv` und `ranking.tsv`
liegen in `$d`. Positionen sind nullbasierte Zeichenindizes mit exklusivem
Ende. Für Kandidaten sind Anfang, Beginn des rechten Teils und Ende angegeben.
Die lokal verwendeten Eingaben haben folgende SHA-256-Prüfsummen.

```
6cb1b600029292fb7bf60531a1d6d7824544791d732c0f7abae8102a2ac337bf  gsd-train.conllu
01e8e674973592747ffe9a8c77fcf9d2f5936a8484e731ad4f76254318a8952c  gsd.conllu
4f5572e341b2333d069643215247c767a75dbbbe6977efa95091ac459e9a7231  hdt.conllu
```
