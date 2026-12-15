# Wann schläft er, und wo?

GG 1324 im Vergleich zu GG 1323, Patch 25 vom 15. Dezember 2026.

## Warum die Reihung von Nomen bereits gelang

In *Er sah Frauen, Männer und Kinder.* steht die ganze Reihe an einer Objektposition. Die GG hat dafür bereits `recursive-nom-coord`. Für *Wann, wo und warum schläft er?* muss die Grammatik drei offene Werte mit einem Ereignis verbinden. Und in *Wann schläft er, und wo?* ist der erste Teil schon eine vollständige W-Frage, als die zusätzliche Ortsfrage hinzukommt.

[Przepiórkowski et al. (2025)](https://doi.org/10.1007/s10828-024-09159-5) diskutieren die Koordination verschiedener grammatischer Funktionen im Deutschen, darunter W-Phrasen. [Sag und Nykiel (2011)](https://doi.org/10.21248/hpsg.2011.11) entwickeln eine HPSG-Analyse für isolierte W-Ausdrücke im Kontext. Zur allgemeinen Rolle des sprachlichen Kontexts bei einer Koordinationsellipse siehe [IDS grammis](https://grammis.ids-mannheim.de/vggf/2257?termini=term). Diese Arbeiten motivieren die Unterscheidungen. Die hier gewählte Konstruktion und ihre MRS sind ein eigener Implementierungsvorschlag. Insbesondere ist nicht jede koordinierte W-Frage ein Fall von Sluicing.

## Zwei Strukturen

**Nachfrage.** Die linke Tochter von `wh-followup` muss die Beschränkungen der bestehenden `wh-h-rule-type` erfüllen. Das schliesst auch eine nominale W-Phrase im Vorfeld ein, etwa *Wer hat ihn gesehen und wann?*. Die rechte Tochter enthält ein ausgesprochenes *und* und einen gesättigten W-Modifikator. Er benötigt einen verbalen Bezug, eine tatsächlich nichtleere, abgeschlossene QUE-Liste und darf keine offene Relativ- oder Extraktionsabhängigkeit mitbringen. So fällt die relative Lesart von *wem* in *mit wem* weg. Die Präposition regiert weiterhin den Kasus. *Mit wen* und *mit ihm* liefern hier keine Nachfrage. Es gibt weder ein frei einsetzbares leeres Verb noch einen pauschalen Anschluss beliebiger Fragmente.

Die folgende vereinfachte Darstellung verwendet symbolische Variablennamen. Im ersten Beispiel trägt das Verb den Ereignisindex e. Die beiden Fragequantoren binden t und p.

```text
schlafen(e, er)
unspec_loc(q1, e, t)    time(t)    wh(t)
unspec_loc(q2, e, p)    place(p)   wh(p)
und(question, e, q2)
```

Der zweite Modifikator bezieht sich über ARG1 auf e. Die Konjunktion verweist über ihre Indizes und Handles auf die linke Frage und die rechte offene Prädikation. Die Gesamtstruktur trägt SF ques. Das ist eine Lesart mit gemeinsamem Ereignis. Der Ansatz erzeugt kein zweites unabhängiges Schlafereignis. Sind beide Verben ausgesprochen, greift die normale Satzkoordination. Im Explorer führt die Verbindung bei „Bezüge“ vom ausgesprochenen Verb zur Nachfrage. Der Semantikbereich zeigt die Frageziele beim gemeinsamen Vorgang und lässt die einzelnen Relationen zugänglich.

**Vorfeld.** Die letzte Zweiergruppe wird regulär koordiniert. Bei verschiedenen Kategorien wie *wann und mit wem* oder *mit wem und wann* teilt `wh-mixed-rule` nur den Ereignisbezug. Die Liste wächst nach links. `wh-series` setzt vor eine schon koordinierte W-Gruppe einen einzeln abgeschlossenen W-Modifikator mit Komma. Jeder solche Schritt fügt eine implizite Koordinationsrelation hinzu. Die allgemeine Regel für temporallose Ereignisreihen mit TENSE none erhält eine leere QUE-Liste. Sonst konnte etwa *Heute, wann und wo schläft er?* über diese Regel eine neutrale koordinierte W-Frage bilden. Die vorhandene Zweierregel kann bei Adverbien den Index der Modifikatoren teilen. Unabhängig bleiben die erfragten Variablen und die Labels der Teilrelationen. Der Test kontrolliert die Identität des Ereignisses und die Verschiedenheit der Fragevariablen.

**Zeitgrenzen.** Das normale *wann* modifiziert ein Ereignis. Hinter einer grenzsetzenden Präposition wird ein Zeitpunkt benötigt. Ein eigener lexikalischer Typ liefert die Fragevariable mit Zeitrestriktion. Nur die präpositionale Konstruktion kann diesen speziellen Kopf aufnehmen. Die Klasse `wh-boundary-rel` umfasst *seit*, *ab* und *bis*. Dies funktioniert auch in *Seit wann wohnt sie hier?*. Die Regel erfindet keinen freien nominalen Zeitbegriff als Subjekt oder Objekt.

## Komma

Massgeblich sind [§§ 70 und 71 des amtlichen Regelwerks](https://grammis.ids-mannheim.de/rechtschreibung/6201). § 71 E3 behandelt die fakultative Gliederung selbständig möglicher Satzteile. Die Anwendung auf eine selbständige elliptische Nachfrage ist eine Analyseentscheidung. Das Regelwerk nennt dieses konkrete Beispiel nicht.

| Konstruktion | Zeichensetzung im neutralen Lesekontext |
| --- | --- |
| *Wann und wo schläft er?* | Kein Komma vor *und*. |
| *Wann, wo und warum schläft er?* | Komma zwischen *wann* und *wo*. Kein Komma vor *und*. |
| *Er sah Frauen, Männer und Kinder.* | Gleiche Kommaregel für die Nominalreihe. |
| *Wann schläft er und wo?* | Integrierte Lesart ohne Komma. |
| *Wann schläft er, und wo?* | Abgesetzte Nachfrage, die auch als *Und wo?* stehen kann. |
| *Wann schläft er, und wo schläft sie?* | Zwei selbständige Sätze, Komma fakultativ. |

Die GG behält `strictpunct`. Das Merkmal `--OVERT-COMMA` unterscheidet die Kommaregel vom unmarkierten Wortende. Dadurch reichen kompatible, unterspezifizierte Interpunktionstypen für die neue Listenregel nicht aus. Die bestehende Vorverarbeitung `semicolon_hack_tmr` in [tmr.tdl](../tmr.tdl) normalisiert satzintern auch Semikolon und Doppelpunkt zum Komma. So läuft *er;* durch dieselbe lexikalische Regel wie *er,*. Diese allgemeine Normalisierung und andere Analysen vorhandener Nominalreihen bleiben unverändert.

## Gegenproben

Die [127 Fälle](../tests/wh_coordination.py) sind gezielt konstruiert. Die ersten beiden Zeilen prüfen die neue Abdeckung, die dritte nennt die Zahl fälschlich akzeptierter Eingaben.

| Gruppe | Eingaben | GG 1323 | Mit Patch 25 |
| --- | ---: | ---: | ---: |
| Nachfragen mit und ohne Komma | 30 | 0 | 30 |
| Vorfeld, darunter 48 Permutationen | 54 | 0 | 54 |
| Negativkontrollen | 33 | 2 | 0 |
| Vergleichsfälle einschliesslich drei Zeitgrenzen | 10 | 7 | 10 |

Die 94 positiven Eingaben liefern 101 Bäume. Unter anderem hat *Was hat er gekauft und warum?* beide Analysen des ersten Teils, Perfekt und partizipiale Sekundärprädikation. Die zusätzliche Frage erzwingt hier keine Auswahl. In einer separaten Abdeckungsprobe aus 799 GSD- und 800 HDT-Eingaben blieb die Ergebnisklasse pro Satz gleich. 430 wurden analysiert, 800 blieben ohne Analyse und 369 scheiterten am Lexikon. Das prüft keine vollständige Gleichheit der Lesarten.

Die Analyse deckt additive W-Modifikatoren ab. Ein einzelnes *wen* oder *wem* braucht eine anderweitig lizenzierte Argumentstelle. Auch eingebettete Nachfragen, kontrastive Wiederholungen mit eigener Ereignisreferenz und frei wechselnder Skopus sind damit nicht allgemein rekonstruiert. Gleichartige Frageziele können im Kontext sinnvoll sein und werden nicht anhand der Wortform verboten. Die Plausibilität einer Richtung beim konkreten Verb bleibt eine separate Frage.
