# Welche Konstruktionen fehlen im Nachrichtendeutsch?

Die [Messmethode](news-coverage.md) verwendet die ersten 5.000 Zeilen
der vorab permutierten Entwicklungshälfte von Leipzig 2023. Die
Prüfhälfte bleibt unberührt. Auch Überschriften, orthografische Fehler
und Ressourcenabbrüche stehen im Nenner. Ein Treffer verlangt eine
vollständige ACE-Ableitung mit einem der drei Satzstartsymbole und
strikter Interpunktion. Die automatische Dependenzanalyse dient nur der
Diagnose. Sie liefert der Grammatik keine Kanten und keine Treffer.

## Arbeitsweise für das 55-Prozent-Ziel

Der [Lauf QF2](#stand-qf2-am-1-januar-2027) erreichte das Ziel
von mindestens 2.750 vollständig analysierten Eingaben. Die größten
syntaktischen Fehlerklassen werden gemeinsam bearbeitet. Für jede Klasse formulieren wir zuerst eine linguistisch
begründete Bedingung, erwartete Rollen und minimale Gegenbeispiele.
Verwandte Änderungen kommen gemeinsam in ein Grammatikabbild.

1. Zuerst laufen die betroffenen Konstruktionen und ihre Nachbarklassen.
   Die Tests prüfen sowohl die erwünschten Ableitungen und Rollen als
   auch unzulässige Kasus-, Kongruenz-, Valenz- und Interpunktionsvarianten.
2. Gezielte Nachläufe auf bisherigen Fehlern und passenden früheren
   Treffern dienen der Diagnose. Ihre Trefferquote ist keine Korpusmessung.
   Wir prüfen, ob neue Ableitungen die beabsichtigte Konstruktion nutzen.
3. Für die bisherigen Bilanzen galt ein vollständiger Lauf mit unveränderter Auswahl,
   strikter Interpunktion, den drei Satzstartsymbolen, vier Prozessen,
   14 Sekunden und je 900 MiB. Wir vergleichen gleiche Satz-IDs, trennen
   neue Treffer, Verluste und Abbrüche und untersuchen die Verluste.
   Ein Nachlauf ersetzt keinen Abbruch in der Bilanz.

Eine Beschleunigung der Kompilierung muss die Regelfilter erhalten.
Bei Änderungen ihrer Berechnung werden die Tabellen gegen die
Ausgangsfassung geprüft. Ein früheres Grammatikabbild bleibt während
der Kontrollmessung unverändert.

### Speicher bei den Entwicklungsläufen

Die Worker teilen sich ein Grammatikabbild auf der Platte. Jeder
ACE-Prozess hat zusätzlich seinen eigenen Satzspeicher. Das Suchlimit gilt
je Prozess. Es betrug zunächst 900 MiB und liegt jetzt bei 1.536 MiB. Es begrenzt weder den gesamten
Arbeitsspeicher des Rechners noch die Summe über alle Worker. Bei
Speicherdruck reduzieren wir zuerst die Parallelität und kompilieren
nur ein neues Abbild zur Zeit. Für ältere lokale Versuchsabbilder genügt
ein verlustfrei komprimiertes Archiv.

Die Auftragswarteschlange enthält höchstens 32 Sätze pro Worker.
Die Ausgabe bleibt in der Reihenfolge des Korpus. In einer isolierten
Messung mit Python 3.9, vier Threads und 50.000 synthetischen Aufträgen
sank der Spitzenwert der von `tracemalloc` erfassten Python-Allokationen
von 103,65 auf 0,30 MiB. ACE war an diesem Test unbeteiligt.
Beim Einlesen eines Entwicklungsausschnitts bleiben außerdem nur die
kleinsten N Sortierschlüssel mit ihren Zeilen im Speicher. Der gesamte
Datenstrom wird validiert. Bei N = 5.000 sank der gemessene Spitzenwert
dieses Schritts von 37,33 auf 3,27 MiB. Die beiden vollständigen
Partitionen sowie die Präfixe mit 1, 5.000 und 50.000 Zeilen stimmten
bei der Kontrolle in Text, IDs und Reihenfolge mit dem bisherigen
Verfahren überein.

`scripts/news_coverage.py --report-memory` ergänzt die Konsolenausgabe
um die Zahl der Zeilen mit ACE-Speicherangabe, deren Mittel und Maximum
in KiB sowie die Zahl der Eingaben mit Speicherwarnung, Zeitwarnung
und beiden Warnungen. Fehlende Speicherangaben gehen nicht mit null in
den Mittelwert ein. Die Zähler betreffen den Satzspeicher von ACE.
Die JSONL-Datei und die Trefferdefinition bleiben gleich.

## Was die Häufigkeiten aussagen

Im Arbeitsstand nach den ersten Korrekturen an Nominalreihen und
Adjektivparadigmen lieferte der Diagnoselauf 1.907 Satztreffer.
Für 50 Prozent fehlen auf diesem Ausschnitt 593 Treffer. Die folgende
Rangfolge berücksichtigt die Satzlänge und vergleichbare Kontexte in
erfolgreichen Analysen. Pro Klasse wird jede Zeile höchstens einmal
gezählt. Ein Signal bezeichnet eine im Chart fehlende Teilspanne, die
die automatische Annotation nahelegt.

| Beobachtung | erfolglose Zeilen | erfolgreiche Zeilen mit demselben Signal |
|---|---:|---:|
| Präposition und nominaler Kopf | 237 | 46 |
| Adjektiv und Nomen | 120 | 12 |
| Determinierer und Nomen | 111 | 10 |
| Nominale Koordination | 135 | 33 |
| Nominale Apposition | 110 | 15 |
| Vereinigung der fünf Gruppen | 593 | 114 |

114 der 593 erfolglosen Zeilen zeigen mehrere der fünf Signale.
284 zeigen zusätzlich Signale außerhalb der fünf Klassen. Die
Teilgruppen können sich überschneiden. Beispielsweise kann die
falsche Flexionsklasse eines Nomens zugleich die Bildung der NP und
der übergeordneten PP verhindern. Eine automatische Analyse von
*in Berlin und in Hamburg* als Verbindung zweier Nomen kann eine
fehlende Kante melden, obwohl zwei PPs zu koordinieren sind. Deshalb
lässt sich aus der Tabelle kein erwarteter Gewinn ableiten.

## Ergebnisse auf denselben Eingaben

| Arbeitsstand | Satz | ohne Ableitung | Wortlücke | Limit | Anteil |
|---|---:|---:|---:|---:|---:|
| Ausgangslauf mit Chartdiagnose | 1.907 | 2.388 | 528 | 177 | 38,14 % |
| Themenrahmen, Rollen-PPs, Attribute, erste Namen und artikellose Lesarten | 1.935 | 2.351 | 528 | 186 | 38,70 % |
| Weitere Namen, Maßangaben und erste Paradigmenkorrekturen | 1.945 | 2.335 | 528 | 192 | 38,90 % |
| Flexion, Zeitangaben und erste Verbrahmen | 1.960 | 2.325 | 528 | 187 | 39,20 % |
| Prädikative, reflexive Verben und Komposita | 1.966 | 2.316 | 526 | 192 | 39,32 % |
| Komposita, Ortsangaben, Quellen und Vergleiche | 1.975 | 2.298 | 526 | 201 | 39,50 % |
| Berufsbezeichnungen, Anteilskonstruktionen, Werktitel und strengere Namensanalyse | 1.972 | 2.302 | 526 | 200 | 39,44 % |
| Satzanschlüsse, Einheiten und produktive Erstglieder | 1.984 | 2.284 | 525 | 207 | 39,68 % |
| Ortsnamen, verbale Rektion und Anschluss nach Modifikatoren | 2.010 | 2.254 | 524 | 212 | 40,20 % |
| Kontrolle, Aufforderungen, modales *es gibt* und feste Verb-PP-Verbindungen | 2.014 | 2.241 | 524 | 221 | 40,28 % |
| Regionen, Anteile, weitere Namen und prädikative Adjektive | 2.029 | 2.223 | 523 | 225 | 40,58 % |
| Bezugsgrößen, Pluralbildung und nachgestellte Inhalte | 2.039 | 2.209 | 523 | 229 | 40,78 % |
| Adjektivkomposita, komplexe Präpositionen, gemeinsame Extraktion | 2.053 | 2.224 | 505 | 218 | 41,06 % |
| Regierte Pronominaladverbien und zusätzliche Nominalparadigmen | 2.061 | 2.208 | 503 | 228 | 41,22 % |
| Erste vorangestellte Zitate, koordinierte Bezugsgruppen, Untertitel und Komposition | 2.060 | 2.210 | 499 | 231 | 41,20 % |
| Redebegleitsätze, Objektsprädikative, Themen und Typografie | 2.080 | 2.198 | 484 | 238 | 41,60 % |
| Zwischenstand vor der konstruktionsbezogenen Arbeitsphase | 2.084 | 2.197 | 484 | 235 | 41,68 % |
| Schlussmessung nach der Arbeit mit grammatischen Kontrasten | 2.138 | 2.173 | 429 | 260 | 42,76 % |
| Satzkomplemente und Korrelate | 2.127 | 2.150 | 429 | 294 | 42,54 % |
| Koordination vollständiger Sätze, Nummern, Valenz und lexikalische Vorprüfung | 2.149 | 2.140 | 449 | 262 | 42,98 % |
| Prädikate, Mengen, Satzrelativa und Rückfragen vor Korrektur der Verbletztkoordination | 2.144 | 2.139 | 449 | 268 | 42,88 % |
| Nach Korrektur der gemeinsamen Subjektlücke bei Verbletztstellung | 2.148 | 2.125 | 449 | 278 | 42,96 % |

### Schlussmessung und Qualität der Ableitungen

Zuerst wurden die Konstruktionsregeln an selbst gebildeten Kontrasten
entwickelt. Erst im Anschluss wurde das Ergebnis am Entwicklungsausschnitt
gemessen. Dieser Ausschnitt war bereits in früheren Arbeitsphasen in
Gebrauch. Er erlaubt keine unabhängige Schätzung für neue Texte.
Die Differenz umfasst auch lexikalische Änderungen. Sie isoliert
weder eine einzelne Regel noch den Effekt der Arbeitsweise.

| Vorher, je Satz-ID | jetzt Treffer | ohne Ableitung | Wortlücke | Limit |
|---|---:|---:|---:|---:|
| Treffer | 2.071 | 5 | 0 | 8 |
| ohne Ableitung | 49 | 2.132 | 0 | 16 |
| Wortlücke | 16 | 34 | 429 | 5 |
| Limit | 2 | 2 | 0 | 231 |

67 neue Treffer und 13 Verluste ergeben 54 zusätzliche Treffer
und einen Zuwachs von 1,08 Prozentpunkten. Von 55 geschlossenen
Wortlücken führen 16 zur vollständigen Ableitung. Zum Ziel von
2.500 Treffern fehlen 362. Selbst wenn alle 260 Abbrüche zu
Treffern würden, ergäben sich erst 47,96 Prozent.

Für alle 67 neuen Treffer wurde die erste ausgegebene Ableitung auf
die beteiligten Regeln hin gesichtet. Nachvollziehbar sind etwa
die Dativpostposition in *den Angaben nach* (25019, 79179), die
Abstandsmessung in *einen Tag später* (44599), der Artikel in
*im Norden und Süden* (36661), die reduzierte Quellenangabe
*wie angekündigt* (94682) und die Infinitivgruppe bei *es ist
schwierig* (50224). Das bestätigt jeweils eine Teilstruktur.

Für 14 auffällige Fälle wurden bis zu 64 Ableitungen pro Satz
auf konkurrierende Analysen geprüft. Die Reihenfolge bezeichnet die
Ausgabe von ACE. Bei *ist … geworden* (98924) erscheint die Analyse
mit Perfekthilfsverb an dritter Stelle, bei *hatte … gehalten* (82560)
an Stelle 33 und beim Passiv *werden … angegeben* (18176) an Stelle 49.
Bei *ist … vorbeigeflogen* (35413) enthalten alle 40 gelieferten
Ableitungen eine nominale Kopula statt des erwarteten Hilfsverbs.
Auch bei *hatte … angekündigt* (11237) fehlt das Perfekthilfsverb
unter den ersten 64 Ergebnissen. Hier kann eine spätere passende
Analyse nicht ausgeschlossen werden. Der rohe Zuwachs lässt sich
daher nicht mit 54 zusätzlichen korrekten Analysen gleichsetzen.

Bei einer Wiederholung der 13 Verluste mit denselben Grenzen meldete
ACE achtmal ein Speicherlimit beim Entpacken. Bei fünf Eingaben blieb
die Suche regulär ohne Ergebnis (26507, 32397, 4081, 11015, 52003).
Eine Einschränkung betrifft zitierte Satztitel. Der Schutz vor einer
Sprecherangabe ohne Doppelpunkt verlangt einen geeigneten nominalen
Kopf. Bei 32397 ermöglicht der Austausch von *Postulat* gegen *Buch*
eine Titelapposition. Bei 4081 reichte der Austausch von *Thema* gegen
*Motto* nicht aus. Für die übrigen Verluste ist die Ursache offen.
Keine dieser veränderten Eingaben zählt zur Messung.

Zehn gezielte Regressionsgruppen mit 706 Fällen bestanden. Hinzu
kommen [200 systematisch kombinierte Kontraste](../tests/transfer_contrasts.py)
zu Dativrektion, Infinitivkontrolle und Fokus. Alle 94 positiven
Varianten erhielten eine Ableitung, alle 106 negativen blieben ohne
Ableitung. Weitere 105 historische Kontrollfälle erfüllten ihre
Vorgaben. Diese Tests begrenzen bekannte Fehlanalysen. Sie liefern
keinen allgemeinen Nachweis gegen Übergenerierung.

Der Lauf lässt sich mit dem in der [Messmethode](news-coverage.md)
genannten Archiv und dem kompilierten Grammatikabbild wiederholen.

```sh
python3 scripts/news_coverage.py "$ARCHIVE" "$IMAGE" "$OUTPUT" \
  --development 5000 --sentences --ace ../ace-fork/build/ace-compact \
  --workers 4 --timeout 14 --memory 900
```

### Frühere Zwischenstände

Der Stand mit 2.080 Treffern behält 2.058 der vorigen 2.060 Treffer.
14 reguläre Ablehnungen und acht Lücken der Wortabdeckung werden zu
Treffern. Zwei bisherige Treffer und fünf zuvor regulär abgelehnte
Sätze erreichen ein Ressourcenlimit. Sieben Fälle mit zuvor fehlender
Wortabdeckung werden jetzt regulär abgelehnt. Der Lauf liegt vor den
zusätzlichen Vornamen und den Korrekturen bei Maßangaben.

Der Schritt von 2.053 auf 2.061 behält 2.047 Treffer. 13 reguläre
Ablehnungen und ein Abbruch werden zu Treffern. Zwei bisherige
Treffer scheitern regulär und vier am Limit. Der folgende Lauf
behält 2.055 dieser 2.061 Treffer. Vier reguläre Ablehnungen und eine
Wortlücke gehen in Treffer über. Fünf bisherige Treffer scheitern
regulär, ein weiterer am Limit. Bei drei der fünf regulären Verluste
hatte die Analyse zwei Sätze koordiniert, obwohl ein Zitat die
Inhaltsstelle des Redeverbs besetzen sollte. Ein weiteres Beispiel
analysierte *Bühnenmitte* als Namen. Der rohe Trefferanteil misst
weder Präzision noch den Anteil vollständig korrekter Lesarten.

Der Stand mit 2.053 Treffern behält 2.027 der 2.039 früheren Treffer.
Zwölf neue stammen aus regulären Ablehnungen, sechs aus Lücken der
Wortabdeckung und acht aus Ressourcenabbrüchen. Elf frühere Treffer
scheitern regulär und einer erreicht ein Limit. Darunter sind auch
bisherige Fehlanalysen wie ein vermeintliches Kompositum aus
*Sumatra-Tigern die Namen*. In diesem Lauf fehlen noch die
Ortsmarken, die neue Analyse der Demonstrativa und die ergänzte
Valenz von *einbringen*. Die Differenz ist keine Präzisionsmessung.

Im Zwischenstand mit 2.039 Treffern sind 2.024 der 2.029
früheren Analysen erhalten. Die 15 neuen Treffer stammen aus
regulären Ablehnungen. Drei bisherige Treffer liegen am Limit.
Die zwei übrigen Verluste betreffen koordinierte Adjektive und
einen Relativsatz mit koordinierten Prädikaten. Die folgenden
Abschnitte dokumentieren die getrennten Ursachen.

Der Schritt auf 2.029 gewinnt 18 Sätze und verliert drei. Ein Satz
erreicht das Limit, zwei verlieren eine Zirkumposition mit *vom*.
Die nachfolgende Korrektur erhält den lexikalischen Typ von *von*
auch in der Verschmelzung. Die [Gegenproben](../tests/setting_grounds.py)
verlangen ausdrücklich einen Anschluss von *an* oder *aus* an die PP.

Beim Schritt von 1.907 auf 1.935 blieben 1.903 frühere Treffer
erhalten. 32 neue kamen hinzu. Vier
frühere Treffer und fünf zuvor regulär erfolglose Zeilen erreichten
eine Ressourcengrenze. Der zweite Lauf benutzt den regulären Parser
ohne Chartprotokoll. Rechenlast und Diagnoseaufwand können die
Grenzfälle beeinflussen. Die Differenz von 28 Treffern umfasst
mehrere Änderungen. Sie ist weder eine isolierte Effektgröße für
eine einzelne Regel noch eine Messung der Präzision.

Der dritte Lauf hat gegenüber dem ersten 47 zusätzliche Treffer,
sieben frühere Treffer am Limit und zwei reguläre Verluste. Beide
verlorenen Ableitungen interpretierten einen Doppelpunkt als
Koordinationskomma. Eine erläuternde Spezifikation und ein Titel
mit Untertitel brauchen eine andere Analyse. Der dritte Stand ist
ein Zwischenstand vor der Absicherung gebundener Familiennamen
gegen unerwünschte Koordination.

Im vierten Lauf kamen gegenüber dem ersten 58 zuvor regulär
erfolglose Eingaben und eine vormals am Limit hinzu. Vier frühere
Treffer erreichen ein Limit, die beiden Doppelpunktfälle bleiben
offen. Den nächsten Verbrahmen mit *als* und den neuen
Komposita geht dieser Lauf noch voraus.

Der fünfte Stand gewinnt gegenüber dem vierten elf reguläre
Treffer. Vier der früheren Treffer stoßen an ein Limit. Ein weiterer
verliert eine Fehlanalyse, bei der *Kommissionsmehrheit* einen
Eigennamen bildete und *die zuständige* allein stand. Der korrekte
Satz bleibt eine Lücke. Gegenüber dem ersten Lauf sind es netto
59 zusätzliche Treffer, zum Ziel fehlen 534. Dieser Stand geht
den weiteren Kongruenzkontrollen, Orts- und Quellenangaben voraus.

Im sechsten Lauf gelangen vierzehn zuvor regulär erfolglose Sätze
und einer von der Ressourcengrenze. Zwei frühere Treffer erreichen
jetzt das Limit. Von den vier regulären Verlusten beruhen drei auf
einem vorangestellten Bindestrich, den ACE als Teil eines geratenen
Eigennamens las. Bei *Nintendo-Konsolen und -Spiele* fehlt die
Analyse des gemeinsamen Erstglieds. Ein vierter Verlust betrifft
einen Filmtitel ohne inneres Satzzeichen. Der Fehler ließ sich
anschließend isolieren und beheben. Zum Ziel fehlen in diesem Lauf
525 Treffer.

Beim Schritt von 1.975 auf 1.972 blieben 1.957 Treffer erhalten.
Zwölf Eingaben wechselten von regulärer Ablehnung zu einer Analyse,
16 in die Gegenrichtung. Drei weitere Treffer kamen vom Limit und
zwei gingen ans Limit. Ein Teil des Rückgangs erklärt sich durch
die Einschränkung von Eigennamen. Insbesondere lieferte die bisherige
Ersatzanalyse für fehlende Komposita in *drei Einzelpartien* keinen
Hinweis auf die lexikalische Bedeutung von *Partie*.

Beim Schritt auf 1.984 blieben 1.959 Treffer erhalten. 24 Eingaben
wechselten von regulärer Ablehnung zur Analyse und zehn in die
Gegenrichtung. Ein Treffer kam vom Limit und drei gingen ans Limit.
Neun der zehn regulären Verluste enthalten einen Doppelpunkt. Die
ältere Analyse verwechselte diese Grenze mit einem Koordinationskomma.
Beim zehnten fehlte die Ortslesart eines zugleich als Kompositum
analysierbaren Namens.

Im Lauf mit 2.010 Treffern bleiben 1.981 der vorherigen Treffer
erhalten. 28 reguläre Ablehnungen und ein Abbruch werden zu Treffern,
drei Treffer gehen ans Limit. Bei einer weiteren Wortlücke erreicht
der Parser jetzt die Syntax, findet aber keine vollständige Ableitung.
Zum Ziel von 2.500 fehlen noch 490. Dieser Messpunkt liegt vor den
Ergänzungen zum Imperativ und zum modalen *es gibt*. Der Parserlauf
zählt Treffer unabhängig von der Richtigkeit einzelner Lesarten.

Beim folgenden Lauf mit 2.014 Treffern kamen zehn vormals reguläre
Ablehnungen hinzu. 2.004 Treffer blieben erhalten, sechs wurden
abgebrochen. Vier Ablehnungen gingen ans Limit, ein Abbruch wurde
zu einer regulären Ablehnung. Es fehlen noch 486 Satztreffer.
Dieser Messpunkt liegt vor den neuen Gradangaben, Regionen,
gebundenen Familiennamen, prädikativen Adjektiven und den
satzwertigen Objekten der Funktionsverbgefüge.

Eine zweite Auswertung isoliert die vorab durch `frames_and_attributes`
ausgewählten 4.841 Entwicklungszeilen. Die Auswahl ist angereichert
und kann sich mit dem allgemeinen Ausschnitt überschneiden.
Beim Vergleich der ersten beiden Arbeitsstände blieben alle 1.057
Treffer erhalten, 178 kamen hinzu. Davon waren 175 zuvor regulär
erfolglos, zwei am Limit und einer lexikalisch gescheitert. Die Zahl
der Abbrüche stieg von 264 auf 269. Diese Teilmenge darf weder
zum allgemeinen Ausschnitt addiert noch auf die Prüfhälfte
hochgerechnet werden.

### Ableitungen über die ganze Eingabe

Eine vollständige Spanne kann eine unvollständige Valenzliste
enthalten. Zudem prüft ACE beim Entpacken Bedingungen, die beim
Zusammenfassen ähnlicher Teilanalysen noch offen waren. Für die
365 erfolglosen Zeilen mit voller Spanne aus der Ausgangsdiagnose
wurden in einem späteren Arbeitsstand die Konflikte bei der Wahl
des Startsymbols und beim Entpacken getrennt protokolliert.
Bei allen 174 Zeilen mit einem Konflikt in `got-rpunct-msgpred`
trat auch mindestens ein Konflikt beim Entpacken auf. Eine
Vereinfachung der Zeichensetzung folgt daraus nicht. Der Befund
betrifft verschiedene Ableitungsversuche zum selben Satz. Die
Diagnoseausgabe ist pro Satz und Fehlerquelle auf 128 Meldungen
beschränkt.

## Die Arbeitsteilung zwischen Lexikon und Syntax

### Themenrahmen und Interpunktion

Nach dem [amtlichen Regelwerk zum Doppelpunkt](https://grammis.ids-mannheim.de/rechtschreibung/6207)
kann eine Ankündigung einen selbstständigen Satz einleiten.
Die GG verbindet eine nominativische Themenangabe, einen Doppelpunkt
und einen vollständigen Hauptsatz. Der Hauptsatz bestimmt die
Satzart. In *Die Wahl: Wer gewinnt?* bleibt die Frage erhalten.
`frame_topic_rel` verknüpft das Ereignis in ARG1 mit dem Thema in
ARG2. Bei *Wahl: Wer gewinnt?* lizenziert die Konstruktion lokal den
fehlenden Artikel und bindet den Referenten mit einem Quantor.
Die Beschränkung auf den Nominativ ist eine konservative Entscheidung
der GG. Bei einer vorangestellten PP wie *In der Stadt: Peter schläft.*
verlangt die Regel eine vollständige verbmodifizierende PP. Ihr
erstes Argument ist das Ereignis des folgenden Satzes.

Die ältere Tokenabbildung behandelt auch Doppelpunkte stellenweise
wie Kommata. Ein Merkmal am rechten Rand bewahrt den Unterschied
für die asyndetische Nominalkoordination. Andernfalls könnten die
beiden Singularformen in *Berlin: Peter schlafen.* ein gemeinsames
Pluralsubjekt bilden. Die Regeln für Redewiedergabe, Aufzählungen
und Satzverbindungen bleiben eigenständig.

### Präpositionsselektion und Artikellosigkeit

Die [Analyse artikelloser Präposition-Nomen-Verbindungen von Kiss](https://proceedings.hpsg.xyz/article/view/692/868)
motiviert die Trennung von Präpositionswahl, Nominalklasse und
Erweiterung. Bei *unter ärztlicher Leitung* und *unter Leitung der
Polizei* verlangt der ausgewählte Prozess eine Erweiterung.
*Unter Anleitung* erlaubt die unerweiterte Form. Die auf eine Bitte
oder Aufforderung bezogene Verwendung von *auf* verlangt Akkusativ.
Die normalen Präpositionalphrasen mit Artikel bleiben verfügbar.

Für unabhängige artikellose Lesarten sammelt das
[Diagnoseskript](../scripts/news_nominal_evidence.py) Evidenz aus
einer Million Nachrichtenzeilen von 2022. Es trennt Mengenwörter,
Satzanfang vor finitem Singular, mögliche Objektkontexte und PPs.
Identische Zeilen zählen einmal. Die Oberflächenmuster können sich
irren. Die Aufnahme erfordert eine lexikografische Entscheidung.
79 Lesarten wie *Übung* oder *Treibstoff* erhalten die bestehende
Möglichkeit einer nicht individuierenden Singularlesart. Fälle mit
eigener Präpositionsselektion wurden zurückgestellt. Für die
Nominalgruppe bleiben Kongruenz und Kasus verbindlich.

### Attribut, Partizip und Verbvalenz

Das [Partizip I](https://grammis.ids-mannheim.de/terminologie/1996)
kann im Attribut weiterhin Argumente des Verbs verlangen. Die
[Unterscheidung von Partizip und Adjektiv](https://grammis.ids-mannheim.de/sgt/2240)
ist hier wichtig. Die beiden Verwendungen von
[*überholen*](https://www.duden.de/rechtschreibung/ueberholen_ueberholt)
erklären *das überholende Fahrzeug* und *das den Bus überholende
Fahrzeug*. Bei [*entgegenkommen*](https://www.duden.de/rechtschreibung/entgegenkommen)
sind die Bewegungslesart ohne Dativ und die Verwendung mit Dativ
jeweils mit *sein* vereinbar. Andere transitive Verben behalten ihre
Objektanforderung.

Für 109 zusätzliche Adjektive prüft der bestehende
[Generator](../scripts/property_adjectives.py) die starken,
schwachen und gemischten Formen anhand der Wörterbuchdaten.
Vier weitere lexikalisierte Attribute stehen im Ergänzungslexikon,
darunter [*packend*](https://www.duden.de/rechtschreibung/packend).
Die Bildung dieser Lesarten setzt keine allgemeine Regel zur
Tilgung von Objekten voraus.

### Namensbestandteile und Referenz

Ein [Eigenname](https://grammis.ids-mannheim.de/terminologie/504)
verweist konventionell auf einen Träger. Auch ein Ausdruck mit
einem gewöhnlichen Substantiv als Homograph kann Bestandteil eines
Namens sein. *Thomas Mann schläft* allein ist als Ja-Nein-Probe
ungeeignet. Die GG kann *Thomas* bereits als Genitiv von *Thoma*
lesen. Die neue Probe verlangt beide Namenswerte, die Relation
zwischen ihnen und den richtigen Subjektindex von *schlafen*.

Das [Inventar](../scripts/name_homographs.py) verbindet drei Quellen.
Vornamen stammen aus den [Berliner Daten](https://github.com/berlin/haeufige-vornamen-berlin)
und [US-Statistiken](https://www.ssa.gov/oact/babynames/limits.html),
Familiennamen aus [Wikidata](https://names.toolforge.org/). Mindestens
vier verschiedene Zeilen des Jahrgangs 2022 müssen eine einschlägige
Kombination belegen. Eine manuelle Sichtung schließt Fehlkandidaten
wie *Green Deal* aus. Die Schwelle ist eine Heuristik. Die GG speichert
23 gebundene Vornamen und 190 gebundene Familiennamen. Sie kann
diese auch mit anderen belegten Partnern verbinden.

Die ältere Behandlung eines gebundenen Bestandteils als Eigenname
mit gesperrtem Nullartikel ließ Umwege über Attribute, Koordination
und Apposition zu. Deshalb erhält ein gebundener Bestandteil eine
eigene Kopfkategorie. Erst die Paarbildung mit einem lexikalisch
verankerten Namen liefert die Nominalkategorie. Das Vorkommen des
Nachnamens *Kind* ermöglicht dadurch keinen zusätzlichen Weg zur
artikellosen Verwendung von *Kind* als Gattungswort.

Bei unmodifizierten Vornamen fordert der Nullartikel Singular.
*Peter schlafen.* scheitert, *Zwei Peter schlafen.* und *Peter und
Karl schlafen.* bleiben möglich. Bei *Hans* ist zusätzlich ein
[Plural von Han](https://de.wiktionary.org/wiki/Han) belegt.
Die Probe prüft deshalb das konkrete Lexem. Für adjektivisch
flektierende Eigennamen gelten die
[amtlichen Großschreibungsregeln](https://grammis.ids-mannheim.de/rechtschreibung/6195).
Das Inventar enthält 98 zusätzliche flektierte Formen.

### Maß, Inhalt und Kongruenz

Die GG unterscheidet [Maßkonstruktionen](https://grammis.ids-mannheim.de/fragen/29)
von freien temporalen Angaben. In *Er hat drei Jahre Erfahrung*
kann *drei Jahre* die Erfahrung quantifizieren. Die ältere Lesart
als Dauer des Habens allein stellt diese Beziehung nicht her.
Die neue Analyse verlangt eine gebundene Zeitangabe, einen
passenden Inhaltskopf und Kasusübereinstimmung. 17 zusätzliche
Nominalverwendungen lizenzieren Zeitmaße. Punkte bilden eine
eigene Skala für Vorsprung, Rückstand und Abstand.

Wie bei den [anderen Maßkonstruktionen](news-coverage.md)
steht im Nominativ die Kongruenz mit der pluralischen Einheit neben
der mit dem singularischen Inhalt. Die Varianten sind durch die
[IDS-Darstellung der Kongruenz](https://grammis.ids-mannheim.de/systematische-grammatik/1626)
motiviert. Die Tests unterscheiden *mit zwei Punkten Vorsprung* von
*mit zwei Punkte Vorsprung* und schließen *zwei Liter Vorsprung* aus.

### Nominale Flexion

Für 26.403 einfache Schreibungen mit explizitem Genus und
Flexionsklasse wurden die Angaben der GG mit der deutschen und
englischen Wiktionary-Ausgabe und dem deutschen
[HDT-Training](https://github.com/UniversalDependencies/UD_German-HDT/tree/r2.17)
verglichen. Zwei übereinstimmende Datenquellen bei fehlendem
Widerspruch der dritten ergaben 103 Kandidaten. Beide
Wiktionary-Ausgaben können voneinander abhängen. Genusvarianten,
abweichende Bedeutungen und substantivierte Adjektive erfordern
eine Einzelfallentscheidung.

Die [Prüftabelle](../scripts/reviewed_paradigms.tsv) dokumentiert
56 Korrekturen, zwei weitere Paradigmen für *Aus* und *Globus*
und 188 weitere Nomen mit zuvor offenem Genus und offener
Flexionsklasse. Für diese 188 Einträge führt die GG Genus und
Flexion auf das bereits ausgewählte Wort zurück. Die Prüfung ordnet
die Entscheidung dem jeweiligen Prädikat zu, damit sie bei
Homonymie nur die überprüfte Bedeutung erfasst.
Die drei Positionen der Spalte `sources` stehen für das deutsche
Wörterbuch, das englische Wörterbuch und HDT. Der
[Generator](../scripts/reviewed_paradigms.py) übernimmt die
Kasusformen des geprüften Lexems mit der bereits vorhandenen
Wörterbuchflexion. So kann *Star* in der Personenlesart den Plural
*Stars* bilden, ohne den Vogelplural *Stare* zu übernehmen.
Die technische Kleinschreibung der Tabellenschlüssel ist mit dem
Filter für großgeschriebene Nomina in der Eingabe verbunden.

Für 54 als Plural gespeicherte Formen wie *Jungs* und *Baukosten*
gilt die vollständige Form bereits in allen vier Kasus. Die
lexikalische Klasse verhindert eine weitere Pluralendung.
*Er kennt die Gewölbe* ist als Plural möglich. Der Gegenversuch
*Er kennt eine Gewölbe* erzwingt die zu prüfende Singularform.

### Institutionen und Spielbezeichnungen

Ein [Vereinsname](https://gfds.de/4-anstoss-fuer-die-namenkunde-typische-vereinsnamen/)
kann die Benennung der Organisation mit Ort, Beiname oder
Gründungsjahr verbinden. Für die [Genuswahl](https://grammis.ids-mannheim.de/systematische-grammatik/2271)
ist die Langform wichtig, etwa *der Fußballclub* und
[*die Sportgemeinschaft*](https://www.duden.de/rechtschreibung/Sportgemeinschaft).
Im deduplizierten Jahrgang 2022 standen vor FC 671-mal *der*,
531-mal *den* und 469-mal *des*. Bei TSG standen 83-mal *die*
und 59-mal *der*, keinmal *des*. Der Artikel allein identifiziert
wegen des Kasussynkretismus kein Genus. Die Belege dienen der
Kontrolle der Langformen. Zwei Lexeme für SG erhalten sowohl
*die Sportgemeinschaft* als auch *das Sozialgericht*.

Die Zahl in *Schalke 04* ist Teil des Namens. Die zusätzliche
Tokenspur für eine zweistellige Zahl nach großgeschriebenem Wort
kann nur ein dafür eingetragener Mehrwortname nutzen. Sie lässt
die regulären Zahl- und Jahreslesarten bestehen. Ortsnamen und
[Einwohnerbezeichnungen](https://www.duden.de/rechtschreibung/Bayer)
haben getrennte Einträge. Bei *Die Bayern gewinnen* ist ein
Plural möglich, bei *in Bayern* genügt der geografische Name.

Auch die Sportart hat eine andere Distribution als das Spielgerät.
Der [Basketball](https://www.duden.de/rechtschreibung/Basketball)
ist in der Spielartlesart typischerweise artikellos, der
[Handball](https://www.duden.de/rechtschreibung/Handball) als
Spielgerät zählbar. *Er spielt gegen den Meister Schach* kombiniert
eine Gegnerangabe mit der artikellosen [Spielbezeichnung](https://www.duden.de/rechtschreibung/Schach).
Daher kann die GG in *gegen den FC Bayern* weiterhin eine Grenze
nach FC annehmen. Diese Restmehrdeutigkeit ist keine Grundlage,
die Kombination aus Gegnerangabe und Objekt generell zu sperren.

Ein Gegenversuch mit *zwei Fußball* deckte eine unabhängige
Fehlanalyse auf. Die GG ergänzte vor der isolierten Zahl ein
stummes *um*. Die freie Zeitangabe verlangt jetzt eine zusätzliche
Kennzeichnung der Uhrzeit. Ein explizites *um* lizenziert nach
wie vor *um zwei*, auch *zwei Uhr* und *halb drei* behalten ihre
eigenen Lexeme. Das ist eine konservative Entscheidung für
geschriebenes Standarddeutsch.

### Lexikalische Alternanzen

Die [Einbettung von Fragen](https://www.leibniz-zas.de/fileadmin/Archiv2019/mitarbeiter/schwabe/papers/Schwabe___Fittler_question_embedding_2009_a.pdf)
hängt von der Bedeutung des Matrixverbs ab. In *Er erklärt dem
Mann, warum das so ist* führt der vorhandene GG-Typ für Verben
mit Dativ und indirekter Frage den Adressaten in ARG2 und das
Handle der Frage in ARG3. Beim Typ ohne Adressaten steht das
Handle in ARG2. Die zusätzlichen Einträge verwenden eine
geschlossene Auswahl von 14 Verben, zehn davon auch mit Adressat.
Die Deklarativlesarten behalten ihren bisherigen Rahmen.

Die neue Reihe mit zwei nominalen Objekten unterscheidet den
[Dativ des Nutznießers](https://grammis.ids-mannheim.de/terminologie/2023)
und den [Pertinenzdativ](https://grammis.ids-mannheim.de/terminologie/1148)
von den Adressaten eingebetteter Fragen. Die GG setzt für
*jemandem eine Suppe kochen* und *jemandem die Hände waschen*
jeweils das Thema in ARG2 und die betroffene Person in ARG3.
Die MRS stellt damit die Person dar. Die genaue Besitzbeziehung
bei Körperteilen ist noch nicht als eigene Relation kodiert.
Beide Objektstellen sind in dieser Variante obligatorisch. Die
einfache transitive Variante bleibt verfügbar.

Für [*sich fühlen*](https://grammis.ids-mannheim.de/verbvalenz/400617)
teilt das prädikative Adjektiv seinen externen Referenten mit dem
Subjekt. Daneben gibt es ein persönliches Zustandspassiv als
Komplement. Ein Partizip muss dabei einen zum Subjekt gewordenen
Patienten liefern. Das erklärt *Er fühlt sich bedroht* und den
Ausschluss von *Er fühlt sich geschlafen*. Das transitive
Wahrnehmungsverb in *Er fühlt sich selbst* bleibt unabhängig.
Das [unpersönliche *es handelt sich um*](https://grammis.ids-mannheim.de/verbs/view/400549)
konkurrierte bisher mit der Warenlesart von *handeln*. Letztere
verlangt jetzt ein eigenständiges Objekt. *Er handelt mit Aktien*
und *Er handelt schnell* erlauben die [Verwendung ohne Akkusativ](https://www.duden.de/rechtschreibung/handeln_tun).

[Prädikativkomplemente](https://grammis.ids-mannheim.de/terminologie/202)
können sich auf Subjekt oder Objekt beziehen. Im Beispiel
*Der Mann betrachtet die Frau als klug* verbindet ARG3 des
Verbs die Eigenschaft mit dem Verb und ARG1 von *klug* verweist
auf die Frau. Bei *gelten* und *sich erweisen* ist das Subjekt
der Träger der Eigenschaft. Für den nominalen Fall regiert das
Verb den Kasus der Beschreibung. Eine artikellose Beschreibung
wie *als guter Freund* benutzt die bestehende lokale Lizenzierung
von Präposition und Nomen. Die [Vergleichskonstruktion](comparatives.md)
erhält diese Lizenz nicht.

### Komposition und Anführungszeichen

Das [Fugenelement](https://grammis.ids-mannheim.de/systematische-grammatik/551)
gehört zur Wahl der Kompositionsform des Erstglieds. Der
[Generator](../scripts/news_joins.py) prüft feminine Einträge auf
*-ung, -heit, -keit, -schaft, -ität* und *-ion* mit eindeutigem
nominalem Prädikat im ausgewerteten Lexikon. Bei schon eingetragenen
Formen mit oder ohne *s* bleibt die bisherige Entscheidung erhalten.
Für die übrigen verlangt er im unabhängigen Jahrgang 2022 mindestens
vier verschiedene im Lexikon bekannte rechte Formen und zusammen
mindestens zehn Belege. Identische Zeilen und identische Paare pro
Zeile zählen nur einmal. Das ergibt 380 weitere Kompositionsformen.
Die Schwellen sind konservative Auswahlkriterien. Sie garantieren
keine korrekte Segmentierung jedes Belegs.

Die Flexion bleibt beim rechten Nomen. Die Prüfung einer
unzulässigen Fuge erzeugt keine Lesart. Sie blockiert nur eine
Ersatzanalyse als Name bei erkanntem Grundwort. Eine Prüfregel
fasst bis zu 20 gleich lange Präfixe zusammen. Bei der Zerlegung
kann deshalb pro Regel höchstens ein Präfix zutreffen. Das Lexikon
behält Vorrang für eingetragene Vollformen wie *Durchsuchungsbericht*.
Die Speichergröße für den Bau der Grammatik ist auf 1.400 MiB
gesetzt. Die Messgrenzen im Parser bleiben unverändert.

Bei [zitierten Erstgliedern](https://grammis.ids-mannheim.de/rechtschreibung/6211)
verlangt die GG ein vollständig analysiertes nominales Zitat,
zusammengehörige Anführungszeichen und einen unmittelbar folgenden
Bindestrich mit großgeschriebenem Nomen. In *den „Tatort“-Zuschauern*
liefert *Zuschauern* Dativ und Plural. Der schon quantifizierte Titel
ist ARG2 von `compound_rel`, der Kopf ARG1. Eine ungebundene
Wortfolge im Zitat bleibt ausgeschlossen. Ein abgetrenntes
*-Zuschauer* erhält keine Ersatzlesart als Eigenname. Die Korrektur
von *das Raum* betrifft unabhängig davon acht Einträge, deren
lexikalisches Genus die Kongruenz bisher nicht erreichte.

Auf dem Stand vor der Komposition bestanden 5.062 gezielte
Prüfungen. Die [Fugentests](../tests/compound_joins.py) umfassen
1.463 erlaubte und unerlaubte Formen aus 498 Familien. Die
[zusätzlichen Tests](../tests/news_compounds.py) kontrollieren
Kongruenz, Interpunktion, Genitiv, innere Abhängigkeiten und
den Vorrang gespeicherter Wörter. Es handelt sich um gezielt
ausgewählte Fälle. Die Zahl solcher Tests ist kein Schätzer der
Fehlakzeptanz in frei geschriebenen Texten.

### Ortsangaben und Namenszusätze

Eine [Adverbphrase](https://grammis.ids-mannheim.de/kontrastive-grammatik/5932)
kann ein Nomen erweitern. Für *die Menschen dort* verbindet die GG
das bereits für *Die Menschen sind dort* verwendete Prädikat mit dem
Referenten von *Menschen*. Es steht im Restriktor des Artikels.
Diese Analyse setzt ein lexikalisch geeignetes Ortsprädikat voraus.
Ein gewöhnliches prädikatives Adjektiv reicht dafür nicht aus.
*Er arbeitet vor Ort* hat weiterhin eine Analyse mit Bezug auf das
Arbeiten.

Die [lokale Deixis](https://grammis.ids-mannheim.de/systematische-grammatik/524)
mit *hier* oder *dort* kann einer genaueren Ortsangabe vorausgehen.
Die GG erlaubt in dieser Konstruktion höchstens einen solchen
Verweis und höchstens eine nähere Angabe. *Die Kinder hier oben*
bleibt möglich. Zwei unmittelbar aufeinanderfolgende Verweise wie
*hier dort* sind gesperrt. Die Begrenzung ist eine Arbeitshypothese
für unkoordinierte, nicht durch Interpunktion abgesetzte Angaben.

Die enge Apposition hinter *Freie Universität*, *Technische Universität*
und *Technische Hochschule* verlangt einen lexikalisch belegten
geografischen Namen. Der Artikel und das flektierte Adjektiv drücken
den äußeren Kasus aus. Der Ortsname bleibt unverändert. Die Regel
bestätigt keine tatsächliche Existenz der Institution am genannten Ort.

Nach der [Beschreibung der Kongruenz bei Firmennamen](https://www.duden.de/sprachwissen/sprachratgeber/Genus-und-Numerus-bei-Firmennamen)
kann eine Rechtsform den Kopf einer Firmenbezeichnung bilden. Die GG
modelliert diese Variante mit *AG*, *GmbH* und *KG* und einem
vorausgehenden Eigennamen. Die Rechtsform trägt den Kasus, *appos_rel*
verknüpft sie mit dem Namen. Bei *Siemens* bleiben zwei lexikalische
Einträge mit unterschiedlichen semantischen Sorten. Die Analyse
der Rechtsform als weglassbarer Zusatz zu einem schon selbständigen
Kopf ist damit noch offen. [Regressionen](../tests/postnominal.py)
prüfen unter anderem Genus, Zahl und Kasus sowie das Bezugswort
der Ortsangabe.

### Quellenangaben und Vergleiche

Die [Satzparenthese](https://grammis.ids-mannheim.de/systematische-grammatik/1951)
kann die Herkunft einer Information angeben. Im Vorfeld von
*Wie die Polizei mitteilt, kommt er morgen* fehlt dem finiten
Verb am Ende der Quellenangabe noch sein Inhalt. Dieser Inhalt
ist die folgende Aussage. Die Grammatik verbindet das offene
Argument mit deren oberstem Label. Die Relation
`v1-parenthesis_rel` enthält beide Ereignisse. Das finite Verb
des folgenden Satzes steht direkt hinter der Quellenangabe.
Ein unvollständiger Hauptsatz genügt nicht. Die
[Kommasetzung](https://grammis.ids-mannheim.de/rechtschreibung/6205)
für diesen voll ausgebildeten Nebensatz gilt unabhängig von den
Möglichkeiten bei formelhaften Verkürzungen wie *wie angekündigt*.
[31 Proben](../tests/fronted_sources.py) prüfen Valenz,
Verbstellung, Satzart und das tatsächliche Trennzeichen.

Ein [Vergleich](https://grammis.ids-mannheim.de/kontrastive-grammatik/5603)
kann einen Referenten oder eine Situation als Maßstab nennen.
Bei *Er liest mehr als ich* ist die Vergleichsgröße der Referent
von *ich*. Bei *Er liest mehr als gestern* führt
`comparison_event_rel` ein Ereignis ein, auf das sich *gestern*
bezieht. Die temporale Angabe soll nicht den Zeitpunkt des aktuellen
Lesens festlegen. Die GG lässt bei diesem Muster 19 Zeit- und
Ortsangaben zu. Das ist eine partielle Analyse. Sie rekonstruiert
kein vollständiges getilgtes Prädikat. Die Mehrdeutigkeit von
*früher* mit einer elliptischen Adjektivgruppe bleibt offen.
Eine allgemeine Pflicht zur Großschreibung nach Rollen-*als*
würde auch *als solcher* ausschließen.
[Proben zu den Vergleichsgrößen](../tests/degree_standards.py).

### Isolierte Nominalgruppen und Präpositionalgruppen

`scripts/news_constituents.py` projiziert vollständige Teilbäume
mit zwei bis zehn Wörtern aus den automatisch annotierten Zeilen
des fünften Laufs. Die Proben übernehmen die Wortformen. Eine
projizierte Subjektgruppe erhält *kommt* oder *kommen*, eine
vorangestellte PP erhält *arbeitet er*. Überlappende Ausschnitte
werden nicht als unabhängige Sätze gewertet. Bei den Objektgruppen
fehlt oft die Kasusannotation. Eindeutige Akkusativproben sind
zu selten für eine Aussage zur Objektabdeckung.

Von 8.912 Projektionen ergeben sich 8.211 verschiedene Testeingaben.
Die Tabelle zählt Projektionen einschließlich Wiederholungen.
Der Nenner enthält jeweils auch Wortlücken. Es gibt acht solche
Projektionen bei den erfolglosen Sätzen und vier bei den Kontrollen.

| Herkunft | ohne Analyse oder Wortzugriff | mit Analyse |
|---|---:|---:|
| Satz ohne Ableitung | 1.093 | 3.919 |
| Kontrollsatz mit Ableitung | 170 | 3.730 |

865 der 2.316 Sätze ohne Ableitung enthalten mindestens eine
auffällige Projektion. Bei 191 Sätzen enthält die auffällige
Gruppe eine Namensverbindung, bei 179 eine Koordination, bei 156
ein Adjektivattribut. Für diese Aufschlüsselung zählt innerhalb
einer Projektion zuerst Koordination, dann Name, Apposition,
Zahlwort und Adjektiv. Eine Zeile kann mehrere Projektionen
enthalten. Eine PP kann z. B. nur zu einem bestimmten Verb passen,
das im Testrahmen fehlt. Deshalb zählen diese Resultate ausschließlich
für die Fehlersuche.

### Zusammengehörende Namen und Berufsbezeichnungen

Die [Bedeutung von Eigennamen](https://grammis.ids-mannheim.de/systematische-grammatik/1792)
und die [Appositionsstruktur](https://grammis.ids-mannheim.de/systematische-grammatik/1676)
motivieren den Unterschied zwischen einer Person mit mehreren
Namensbestandteilen und mehreren Personen mit demselben Nachnamen.
Ein individuell gebrauchter Vorname schränkt die Kongruenz des
Gesamtnamens und seines Klassifikators ein. *Die Lehrer Peter Müller
schlafen* scheitert. *Die Brüder Grimm*, *die Lehrer Peter und Paul*
und *zwei Peter* bleiben möglich. Dieselbe Kopfposition erhält den
engen Namenszusatz nur einmal. Damit konkurriert die Zerlegung in
zwei aufeinanderfolgende Namenszusätze nicht mehr mit *Peter Müller*.

`scripts/news_titles.py` ermittelt im getrennten Jahrgang 2022
1.960 Kandidaten vor mindestens drei verschiedenen mutmaßlichen
Vor- und Nachnamenpaaren. Beispielsweise hat *Manager* 90, *CEO* 89,
*Landrat* 79 und *Obmann* 77 verschiedene Kontexte. Auch *Auch*
erscheint 408-mal in dieser Auswertung. Sie allein legitimiert
keinen Eintrag. Manuelle Prüfung, feminine Entsprechungen und
verwandte Berufsbezeichnungen wie *Rallyefahrer* ergänzen das
Inventar um 202 auf 357. Für [CEO](https://www.duden.de/rechtschreibung/CEO_Vorstandsvorsitzender)
gibt es daneben die reguläre Verwendung mit Artikel.

Für einen als Vorname registrierten Wortlaut, der auch ein
gewöhnliches Nomen sein kann, genügt alternativ eine Verteilung
über sechs belegte Familiennamen, mit mindestens zwei wiederholt
belegten Kombinationen. Das ist eine konservative Heuristik für
die manuell geprüfte Liste in `scripts/name_homographs.py`.
Sie erlaubt *Ken* als gebundenen ersten Bestandteil. Der Eintrag
kann allein keine NP bilden. Die [Namensproben](../tests/titled_people.py)
prüfen auch Numerus, Apposition und die Identität des Referenten.

### Anteile und ihre Bezugsmenge

Die unveränderte Einheit nach einer Zahl und der zählbare Plural
*Prozente* haben unterschiedliche Verteilungen
([Duden](https://www.duden.de/rechtschreibung/Prozent)).
Für *drei Prozent der Stimmen* ist die Einheit bereits quantifiziert.
`fraction_of_rel` verbindet den Anteil in ARG1 mit der Bezugsmenge
in ARG2. Die Bezugsmenge steht unabhängig vom äußeren Kasus im
Genitiv. Eine unmittelbar folgende unmarkierte Maßangabe liefert
diesen Kasus nicht. Bei *ein Prozent* kongruiert der Artikel mit
dem Neutrum. Bei einem kardinalen Mehrzahlwert mit Genitiv verlangt
die Analyse vorerst den Plural. [Kongruenzvarianten bei Maßangaben](https://grammis.ids-mannheim.de/systematische-grammatik/1626)
sind noch nicht in allen Kontexten modelliert.

*Cent* und *Pfund* haben neben der Zähllesart einen unveränderten
Plural nach Zahlwörtern. Die Maßangabe *Pfund Butter* ist von der
Währung unterschieden. Die [Tests](../tests/proportions.py)
unterscheiden zudem eine falsche schwache Flexion von *Musiker*
von einer anderen möglichen Segmentierung. *Musikeren* kann der
Parser weiterhin als *Musik* und das regionale Nomen
[Eren](https://www.duden.de/rechtschreibung/Eren) analysieren.
Für die Plausibilität solcher Neubildungen fehlt ein eigenes Modell.

### Zitierte Werktitel

Die [Regelung der Anführungszeichen](https://grammis.ids-mannheim.de/rechtschreibung/6211)
unterscheidet die Interpunktion des Zitats von jener des Trägersatzes.
Satzförmige Titel können auch ohne inneres Satzzeichen erscheinen.
Ein nominaler Titel in Zitierform behält seinen Nominativ, während das
Bezugsnomen den äußeren Kasus trägt. Für die nominale Konstruktion
sind 50 Lexikoneinträge aus dem Bereich Werke und Veranstaltungen
freigeschaltet. Der Titel braucht eine eigene vollständige Ableitung.
`title_rel` verbindet Werk und Titel. Die [Tests](../tests/work_titles.py)
prüfen die Argumentrichtung und die passenden Begrenzungszeichen.

### Verbprojektionen als Gegenprobe

[Die Verbdiagnose](../scripts/news_predicates.py) vereinfacht das
Subjekt, hält die Verbform fest und erzeugt für unklare Objekte
getrennte Kasushypothesen. Ausgewertet wird je Ausgangszeile, ob
mindestens ein vollständig gemessener Rahmen analysierbar war.
Die Spalten beziehen sich auf den Stand mit 1.975 Treffern.

| Verbform | Ablehnung im Korpus und allen Proben | Ablehnung nur im Korpus | Erfolg im Korpus, alle Proben scheitern | Erfolg auf beiden Seiten |
|---|---:|---:|---:|---:|
| Finit | 98 | 470 | 58 | 625 |
| Infinitiv | 8 | 97 | 11 | 128 |
| Partizip | 10 | 70 | 5 | 95 |
| Passiv | 15 | 86 | 4 | 149 |

Auch 78 erfolgreiche Sätze verlieren ihre Analyse unter der
Vereinfachung. Insbesondere kann ein fehlendes Argument die
Projektion ungrammatisch machen. Ein gescheiterter Rahmen allein
rechtfertigt daher keine neue Valenz.

### Mitteilung, Ankündigung und abhängiger Verbzweitsatz

Für den [Doppelpunkt](https://grammis.ids-mannheim.de/rechtschreibung/6207)
unterscheidet die Grammatik eine vom Verb ausgewählte Mitteilung
von einer selbstständigen Ankündigung. Im ersten Fall besetzt
der zweite Satz eine Inhaltsstelle des Verbs. Im zweiten Fall
verbindet `announcement_rel` zwei eigenständige Ereignisse. Die
[Regressionen](../tests/announcements.py) prüfen unter anderem
die Satzart, Großschreibung und die Unabhängigkeit der Valenzen.

Für *Er sagt, er schlafe* ist das Komma eine andere Grenze. Die
Verteilung eingebetteter Verbzweitsätze hängt vom einbettenden
Prädikat und seinem diskursiven Gebrauch ab
([Meinunger](https://www.leibniz-zas.de/fileadmin/Archiv2019/mitarbeiter/meinunger/V2-discourse.pdf),
[Untersuchung zu Objektsätzen](https://staff.germanistik.rub.de/wp-content/uploads/sites/22/2020/10/2013_Akkusativobjektsaetze.pdf#page=9)).
Die GG nutzt dafür ihre vorhandene lexikalische Auswahl von
V2-Komplementen. Eine vollständige Aussage mit leerer Fernabhängigkeitsliste
kann nach einem echten Komma diese Stelle besetzen. Die Inhaltsstelle
teilt ihr Handle mit dem eingebetteten Satz. Bei *Er glaubt, sie kommt
und er geht* kann der gesamte koordinierte Satz den Inhalt bilden.

Bei einem frisch gesättigten oder extrahierten Subjekt verwendet die
GG für die abhängige V2-Aussage die Nachfeldregel. Nach einem
Modifikator wie *gestern* in *Er sagte gestern, er komme* kann
der direkte Anschluss nötig sein. Ein lokales Merkmal am Kopf
sperrt diesen zweiten Weg, solange die erste Ableitung verfügbar ist.
Der Imperativ kann dieses Merkmal nicht durch eine scheinbare
Modifikation umgehen. Andere
Wortstellungen und die kontextuelle Lesart einzelner Prädikate sind
damit nicht entschieden. Eine unabhängige asyndetische Koordination
bleibt bei zwei selbstständig vollständigen Äußerungen möglich.
Die [53 Proben](../tests/v2_contents.py) unterscheiden daher zwischen
Satzakzeptanz und der tatsächlich gewählten Konstruktion.

### Bestimmte Beträge und abgeleitete Nomina

In *die fünf Euro* liefert der Artikel den Quantor, während die
Zahl dieselbe Variable wie die Einheit modifiziert. Die Nominalgruppe
teilt ihre Syntax mit Zählnomina, ohne deren Beschränkung auf eine
einzige lexikalische Relation zu erben. Eine weitere Kardinalzahl ist
ausgeschlossen. Für [*statt*](https://grammis.ids-mannheim.de/praepositionen/299317)
sind der gewöhnliche Genitiv und der seltenere Dativ in einer
unterspezifizierten Kasusforderung zusammengefasst.

Für 124 geprüfte nominale Erstglieder liegen unabhängige
Zusammensetzungen im Leipziger Nachrichtenjahrgang 2022 vor.
Die Nullfuge gilt jeweils für das eingetragene Erstglied. Die
[Eigenschaften des Zweitglieds](https://grammis.ids-mannheim.de/systematische-grammatik/591)
bestimmen weiterhin Genus und Flexion des Gesamtworts. *Orts-* und
*Schneefall-* haben eigene Formen. *Die Wehr* erhält neben dem
Neutrum eine [feminine Lesart](https://www.duden.de/rechtschreibung/Wehr_Verteidigung).
Für *Einzel-* und *Doppel-* setzt die GG versuchsweise gebundene
Eigenschaftslesarten an. Ihr Argument ist der Index des nominalen
Kopfes. Die [Kontrollen](../tests/news_compounds.py) unterscheiden
diese Analyse, gewöhnliche Nominalkomposition und gespeicherte
Gesamtwörter. Die Produktivität einer Fuge sagt noch nichts über
die pragmatische Plausibilität jeder möglichen Neubildung aus.

### Satzwertige Ergänzungen und Kontrolle

Die [Auswertung des HDT](../scripts/news_clause_evidence.py) benutzt
die vier Trainingsdateien aus UD German HDT 2.17. Für *auffordern*
ergeben sich 85 Fälle mit Akkusativ und Infinitiv, verteilt über
78 verschiedene eingebettete Köpfe. Für *hoffen* sind es 128
Infinitivbelege ohne eigenes Objekt mit 84 Köpfen. Die Zählung liefert
Kandidaten. Aus einer Abhängigkeitskante folgt weder, dass sie eine
Ergänzung ist, noch wer die nicht ausgedrückte Subjektstelle besetzt.
Die Einträge stützen sich daher zusätzlich auf die Valenzbeschreibung
und auf Kasus-, Aktiv- und Passivproben.

* Bei [*auffordern*](https://grammis.ids-mannheim.de/verbs/view/400313/1)
  identifiziert die GG das Objekt mit dem verstandenen Subjekt der
  [Infinitivkonstruktion](https://grammis.ids-mannheim.de/terminologie/909).
  Die Variante mit *dazu* und die nominale *zu*-Ergänzung haben eigene
  Valenzrahmen. Der Akkusativ gehört zum Typ für strukturelle Objekte.
  Im Passiv bekommt der promovierte Teilnehmer den Subjektkasus.
  Ein lexikalisch regierter Dativ wie in *Sie wirft ihm vor, zu spät
  zu kommen* bleibt davon getrennt.
* Bei [*hoffen*](https://grammis.ids-mannheim.de/verbs/view/400674/1)
  stellt das Matrixsubjekt den Handelnden. *Sie hofft, gesehen zu
  werden* enthält dagegen ein Passiv mit *werden*. Die unmarkierte
  Konstruktion *Das Buch ist zu lesen* darf keine zweite passive
  Analyse von *Sie hofft, zu lesen* erzeugen.
* [*Erzählen*](https://grammis.ids-mannheim.de/verbs/view/400570/1)
  kann eine Adressatin im Dativ nennen. Der abhängige Inhalt bleibt
  ein eigenes Argument. Die GG sperrt die Analyse als freie
  *dass*-Angabe bei den alternativen Rahmen, die sonst ein unpassendes
  Objekt zuließen. Die [Kontrollfälle](../tests/news_control.py)
  prüfen unter anderem den Index des Handelnden und den Skopus der
  einbettenden Relation.

Bei einem abgetrennten Verbzusatz kann ein Objekt vor der Partikel und
der Infinitiv hinter ihr stehen. Die GG teilt die beiden Argumente mit
der ursprünglichen Valenzliste. Nur die Reihenfolge beim syntaktischen
Aufbau wechselt. Das Prädikat des Infinitivs behält seinen eigenen
Beitrag zur Bedeutung.

### Direkte Rede, Aufforderung und Platzhalter

Die [Regeln zum Doppelpunkt](https://grammis.ids-mannheim.de/rechtschreibung/6207)
und die [Regeln zu Anführungszeichen](https://grammis.ids-mannheim.de/rechtschreibung/6211)
motivieren getrennte Satzzeichen für Trägersatz und Rede. Die GG
unterscheidet einen durch ein Verb ausgewählten Inhalt von einer
eigenständigen Erläuterung. Bei *Er sagt: Geh!* ist das Gehen
Inhalt von *sagen* und behält die Satzkraft `comm`. Der neue Typ
`command-cf` liegt außerhalb der üblichen Formen für abhängige
Aussagen und Fragen. Der grammatische Imperativ hat kein Tempus.
Die allgemeine Finitheitsanforderung an gewöhnliche Komplementsätze
bleibt deshalb in deren eigenem Typ. Nur abgeschlossene Projektionen
mit leerer Liste offener Skopusstellen dürfen die Aufforderung bilden.

In *Es folgen Titel* bindet das erste Wort keine Extraktionslücke.
Die vorhandene Regel für Vorfeld-*es* lässt sich als Trägerin der
Aussage nach dem Doppelpunkt verwenden. *Titel* bestimmt die Kongruenz.
Die [Tests](../tests/announcements.py) prüfen auch fehlende
Anführungszeichen, Großschreibung und unerlaubte Einbettungen.

### Gleichlautende Ortsnamen und Komposita

Die [Ortsnamengenerierung](../scripts/multiword_places.py) vergleicht
den fixierten [GeoNames-Datenbestand](https://download.geonames.org/export/dump/)
mit produktiven Erstgliedern und zwölf Siedlungs- und Landschaftsbezeichnungen.
93 zusätzliche einteilige Namen aus Deutschland, Österreich, der Schweiz
und Liechtenstein bestehen diese Auswahl. Die Wortform allein erzeugt
keinen neuen Ort. *Schneeberg* kann im Kontext von *in Schneeberg* einen
Ort bezeichnen, während *den Schneeberg* die produktive Nominalanalyse
behält. Das Filtermerkmal für konkurrierende Lexikoneinträge unterscheidet
diese Herkunft von den bisher bevorzugten Namensformen.

Bei *in Schutzbach* konkurriert ein Familienname. Die GG schließt bei
einer wörtlichen Ortsangabe mit *in* an einem Aufenthaltsverb einen
explizit menschlichen Personennamen als räumlichen Behälter aus. Der
Ansatz hat Grenzen bei metaphorischen Verwendungen. Die Regel greift
weder bei *Frau Schutzbach* als Objekt noch bei *Er lebt in mir*.
Die [Inventarprüfung](../tests/multiword_places.py) kontrolliert für
alle 1.172 Namen die Verknüpfung der Ortsangabe mit der Namensrelation.

### Modales es gibt

[E-VALBU, *geben, es*, Lesart 9](https://grammis.ids-mannheim.de/verbs/view/400648/9)
unterscheidet das modale *es gibt* von der bloßen Existenzbehauptung.
Die GG bildet zunächst die transitive Teilklasse ab. Das obere Verb
hat ein expletives Subjekt und kein eigenes Akkusativobjekt. Das
aktive Verb im zweiten Status liefert das Objekt. In *Es gibt ein
Buch zu lesen* ist das Buch Gegenstand des Lesens. Das Modalprädikat
nimmt Skopus über das Lesen. Die [Proben](../tests/modal_infinitives.py)
umfassen Objektvoranstellung, falschen Kasus, Kongruenz und intransitive
Verben. Absolute Verwendungen wie *Es gibt zu essen* brauchen eine
gesonderte lexikalische Begründung.

### Wie zuverlässig findet der Austausch einer Wortgruppe den Engpass?

[Die Austauschprobe](../scripts/news_interventions.py) nimmt nur
regulär abgelehnte Originalsätze des Laufs mit 2.010 Treffern auf.
Sie nutzt die früheren Trägersätze aus dem Abschnitt über isolierte
Nominalgruppen. Pro Satz wird die kürzeste ersetzbare, im Trägersatz
gescheiterte Wortgruppe ausgetauscht. Die neue NP übernimmt nach
Möglichkeit Kasus, Numerus, Genus und eine vorangehende Präposition.
Die Kontrollprobe ersetzt im selben Originalsatz eine andere,
überschneidungsfreie Gruppe, die im Trägersatz gelungen war.

Von 818 Eingriffen führten 299 zu einem Satztreffer, 507 zu keiner
Ableitung und zwölf zu einem Abbruch. Für 612 Fälle gab es auch eine
Kontrollprobe. Bei 600 vollständig ausgewerteten Paaren gelang nur
die Zielprobe 229-mal, beide scheiterten 371-mal. Keine Kontrollprobe
ergab einen Treffer. Die anderen zwölf Paare enthalten mindestens
einen Abbruch. Der Befund spricht für die Priorisierung der Zielgruppen.
Die Austauschprobe kann zugleich die Selektionsbedingungen ändern.
Zwei weitere Einschränkungen sind die automatische Kasuszuweisung und
die Auswahl besonders kurzer Spannen. Kein veränderter Satz zählt zur
Abdeckung.

### Verb und feste Präpositionalgruppe

Das [Extraktionsprogramm](../scripts/news_support_evidence.py) sucht
im Trainingsteil der Hamburg Dependency Treebank nach wiederkehrenden
Verb-PP-Kombinationen. Unter der Mindestbedingung von zwei verschiedenen
Sätzen ergaben sich 181 Kandidaten. Die Objektannotation hilft bei der
Sichtung. Ob eine feste Verbindung vorliegt, bleibt eine lexikografische
Entscheidung. Die [IDS-Beschreibung der Funktionsverbgefüge](https://grammis.ids-mannheim.de/vggf/2202)
motiviert die Unterscheidung von Zustand, Zustandswechsel und Verursachung.
So kann *in Schwung* mit *kommen* oder *bringen* stehen. Nur das zweite
Verb hat zusätzlich einen Verursacher. Die GG bindet die ausgewählte
Nominalbedeutung und die Präpositionsform über den Valenzrahmen.
Eine falsche Kreuzung wie *in Mitleidenschaft bringen* soll dabei
keinen Eintrag von *in Mitleidenschaft ziehen* erben.

Bei *in Kauf nehmen*, *in Betracht ziehen* und *in Aussicht stellen*
kann das Thema ein dass-Satz sein. Die [Korrelatfunktion von es](https://grammis.ids-mannheim.de/systematische-grammatik/395)
ist vom referenziellen Objekt zu trennen. Die gesonderte Valenzliste
für *es in Kauf nehmen, dass …* fordert ein expletives *es*. Den Inhalt
liefert der Satz. *Ihn* kann an dieser Stelle keinen zweiten Inhalt
eröffnen. Die [Tests](../tests/news_support.py) prüfen außerdem
Voranstellung, Kasus und die Zuordnung des nominalen Arguments.

### Kontrolle und unpersönliche Phasenverben

Das Subjekt eines persönlichen Phasenverbs wird mit dem unausgedrückten
Subjekt der eingebetteten Tätigkeit identifiziert. Daneben verlangt
[aufhören](https://grammis.ids-mannheim.de/verbs/view/400316/6)
bei [Witterung](https://grammis.ids-mannheim.de/verbs/view/400317/1)
wie [beginnen](https://grammis.ids-mannheim.de/verbs/view/400219)
auch einen Rahmen mit expletivem Subjekt. Die GG unterscheidet
*Er hört auf zu arbeiten* und *Es hört auf zu regnen*. In
[anbieten](https://grammis.ids-mannheim.de/verbs/view/400286/3)
bleibt der Adressat vom Träger der angebotenen Handlung getrennt.
Die Partikel wird durch die bestehende Verbkomplexregel angebunden.
Ein zweiter Weg für denselben Partikelanschluss entfällt.

### Gradangaben und Regionen

[PP-Modifikation](https://grammis.ids-mannheim.de/systematische-grammatik/1423)
kann sich auf eine räumliche oder zeitliche Region beziehen. Vier
Einträge wählen über den Relationstyp der PP eine Region (*direkt*,
*unmittelbar*), einen Bereich mit innerer Ausdehnung (*mitten*) oder
eine gerichtete Achse (*weit*). Bei *in* und *unter* können beide
Eigenschaften zusammentreffen. Ausgeschriebene und verschmolzene
Präpositionen erhalten dieselbe Klassifikation. Die Einteilung ist
eine prüfbare Arbeitshypothese. Beispielsweise kann *durch* auch
kausal gebraucht werden. Diese beiden Bedeutungen sind im alten
Lexikon noch nicht getrennt.

Bei *knapp einem Drittel der Gäste* ist das Drittel die Zielgröße
des Modifikators. Die Bezugsmenge bleibt ein eigenes Argument.
Bei *jeweils drei Frauen* setzt die Verteilung an der Zahl an.
Daneben kann eine [Fokuspartikel](https://grammis.ids-mannheim.de/systematische-grammatik/408)
wie *allein* eine ganze NP hervorheben. Die
[Kontrollen](../tests/region_degree.py) trennen die drei Umgebungen.

### Ergänzung schon vorhandener Wortarten

Die [zweite Gruppe gebundener Familiennamen](../scripts/name_homographs.py)
verlangt eine Wikidata-Schreibung und mindestens vier verschiedene
Vornamen in den unabhängigen Meldungen von 2022. Die Formen wurden
gesichtet, da auch Bestandteile von Institutionen nach Vornamen
vorkommen. Die neuen Einträge sind keine selbständigen NPs. Steht ein
lexikalischer Vorname rechts in einer komplexen Namensverbindung,
gilt die Singularbedingung jetzt auch dort.

Die [attributive und prädikative Verwendung](https://grammis.ids-mannheim.de/terminologie/6)
eines Adjektivs ist getrennt zu belegen. Für 63 bisher nur attributiv
erfasste Wörter wie *wachsam* liegen mindestens zwei Belege am Ende
einer kopulaähnlichen Sequenz im deduplizierten Jahrgang 2022 vor.
Nach manueller Auswahl prüft der [Generator](../scripts/property_adjectives.py)
die Flexion und die explizite prädikative Form in der unabhängigen
englischen Wiktionary-Ausgabe. Der Eintrag P ergänzt nur die
prädikative Verwendung. Daraus folgen weder ein neues Adverb noch
ein zweiter attributiver Eintrag.

### Präpositionen mit adverbialem Bezugspunkt

Ein [Direktivkomplement](https://grammis.ids-mannheim.de/terminologie/63)
kann mit *von dort* erfragt bzw. wiedergegeben werden. Die GG macht
Orts- und Zeitangaben für ausgewählte Präpositionen zugänglich.
Das interne Adverb bleibt eine lexikalische Angabe mit einem offenen
Argument. Die Präposition bindet es an einen Ort oder eine Zeit.
Im Beispiel *von dort* bezeichnet ARG2 von *von* denselben Ort, den
*dort* erläutert. Damit wird die Handlung selbst nicht fälschlich dort
verortet. Eine eigene Quantorenrelation bindet die neue Variable.
Der Bezugspunkt ist außerhalb der PP keine freie Nominalphrase.

*Von* ist auch in *vom* enthalten. Für eine nachgestellte zweite
Präposition in *vom ersten Tag an* oder *vom Bahnhof aus* ist die
lexikalische Identität der Ausgangspräposition entscheidend. Die
Klassifikation von Regionen darf diese Information nicht überschreiben.

Das [Adverb](https://grammis.ids-mannheim.de/kontrastive-grammatik/3995)
kann auch einen nominalen Ausdruck näher bestimmen. Für *die Sitzung
gestern* nutzt die GG denselben Anschluss wie für *die Menschen hier*.
Eine direkt angefügte Zeitangabe verlangt dabei einen zeitlich
interpretierbaren Referenten. Bei *die Zeitung von gestern* stellt
die Präposition die zeitliche Relation her. Der Unterschied wird
[anhand der Argumente geprüft](../tests/setting_grounds.py). Die
ontologische Einschränkung ist vorläufig. Zeitlich kontrastierte
Personenbeschreibungen und komplexe Adverbphrasen wie *von dort oben*
benötigen eine eigene Untersuchung der Anbindung.

### Ein nachgestellter Inhaltssatz mit nominalem Bezug

[Attributsätze](https://grammis.ids-mannheim.de/systematische-grammatik/1114)
können im Nachfeld stehen. Die [Untersuchung von Bildhauer und
Weber](https://grammis.ids-mannheim.de/korpusgrammatik/6931)
unterscheidet dabei zwei Realisierungen eines nominalen Inhalts,
einen dass-Satz und eine Infinitivgruppe. Die GG-Erweiterung erfasst
hier zunächst den finiten Typ. Die Datenbank der Untersuchung wurde
nicht in die GG übernommen.

Bei *Er zieht die Möglichkeit in Betracht, dass er kommt* ist die
verbale Valenz schon mit dem Akkusativobjekt und der festen PP
gesättigt. Die Erweiterung orientiert sich an
[Crysmanns Behandlung ausgelagerter Relativsätze](https://www.dfki.de/fileadmin/user_upload/import/3558_bc.pdf).
Sie ist ein neuer Vorschlag für Inhaltssätze. Der vorhandene
Ankermechanismus der GG führt die geeigneten Bezugsgruppen mit.
Der Anker enthält zusätzlich das nominale Prädikat. Nur eine
lexikalisch für propositionalen Inhalt ausgewiesene Lesart erlaubt
die neue Verbindung. Die Wahl des Ankers und seine Zugänglichkeit
unterliegen denselben Binderegeln wie beim Relativsatz. Der neue
Anschluss verlangt ein Komma und einen vollständigen dass-Satz.

Die MRS führt eine Relation `nominal_content_rel` mit dem Index des
Nomens in ARG1 und dem Handle des Inhaltssatzes in ARG2 ein. Der
Explorer zeigt den Bezug auch bei einer intervenierenden PP an.
Der direkt angeschlossene lokale Satz in *die Idee, dass er kommt*
bleibt dagegen ein Argument des Nomens selbst. Die
[Regressionstests](../tests/content_anchors.py) unterscheiden beide
Fälle und prüfen Verwechslungen mit gewöhnlichen Objekten.

[Frei angeschlossene Finalsätze](https://grammis.ids-mannheim.de/konnektoren/407098)
und [Konsekutivsätze](https://grammis.ids-mannheim.de/systematische-grammatik/2103)
können ebenfalls mit einfachem *dass* eingeleitet werden. Eine
allgemeine Forderung nach einem vorausgehenden *so* wäre zu streng.
Die semantische Plausibilität von Ziel und Folge lässt sich mit
den hier geprüften syntaktischen Bedingungen allein nicht sichern.

Eine besondere Fehlerquelle waren offene Differenzlisten bei
unflektierten Wörtern. In *Wir müssen uns beeilen, dass wir den Zug
noch erreichen* konnte der Abruf selbst einen fehlenden Anker und
damit eine ungebundene Variable für ein angebliches Bezugsnomen
erzeugen. Die Listen starten deshalb schon beim lexikalischen Wort
leer. Der Aufbau der Nominalphrase führt weiterhin einen wirklichen
Anker ein. Die [Tests](../tests/content_anchors.py) schließen
zusätzliche nominale Bezüge bei finalen und konsekutiven Sätzen aus.
Eine versuchsweise Beschränkung aller freien dass-Sätze auf den
extrapolierten Anschlusstyp verwarf auch *Er läuft so schnell, dass
er den Bus erreicht* und wurde zurückgenommen.

Bei *Die Frau zieht in Betracht, zu kommen* dagegen ist der Infinitiv
ein ausgewähltes Argument der Verbverbindung. Das Subjekt des Infinitivs
teilt seinen Index mit dem Subjekt des finiten Verbs. Die feste PP hat
einen eigenen Index. Die Erweiterung nutzt die bestehende Kontrollsemantik
für *in Betracht ziehen*, *in Aussicht stellen* und *in Kauf nehmen*.
Die [Tests](../tests/news_support.py) verlangen zusätzlich die
Skopusbeziehung zwischen ARG3 und dem Infinitiv. Für Korrelat-*es* mit
Infinitiv ist die Analyse noch offen.

### Getrennte Proben für Trägersatz und Nebensatz

Das [Diagnoseprogramm](../scripts/news_clauses.py) prüft auf dem Stand mit
2.014 Treffern jeweils zwei Eingriffe. Es ersetzt den Nebensatz durch
einen einfachen gleichen Typs und setzt den ursprünglichen Nebensatz in
einen kurzen Trägersatz. Die folgende Tabelle beschränkt sich auf regulär
abgelehnte Eingaben und zwei vollständig ausgewertete Proben. Die Einheit
ist der Nebensatz. Mehrere Nebensätze können derselben Zeile entstammen.

| Typ | beide gelingen | nur Nebensatz gelingt | nur Trägersatz gelingt | beide scheitern |
|---|---:|---:|---:|---:|
| Adverbialsatz | 0 | 34 | 21 | 9 |
| dass-Satz | 0 | 43 | 34 | 14 |
| ob-Satz | 0 | 3 | 1 | 3 |
| Relativsatz | 6 | 42 | 26 | 25 |

Bei 61 von 62 auswertbaren dass-Sätzen aus erfolgreichen Eingaben
gelingen beide Proben. Bei den W-Ausdrücken scheitert der Ersatz durch
*wann er kommt* dagegen schon bei 27 von 38 erfolgreichen Eingaben.
Insbesondere freie Relativsätze und abhängige Fragen brauchen
unterschiedliche Ersatzformen. Diese Gruppe bleibt deshalb außerhalb
der Tabelle. Auch bei Relativsätzen sind einzelne Träger mögliche
Fragmente. Ein Treffer in beiden Proben ist kein Beweis für einen
Fehler an der ursprünglichen Satzgrenze.

### Mengen, Verteilung und Ziele

Die Unterscheidung von adnominalem und adverbialem *jeweils* folgt
der Diskussion von [Zimmermann bei Cable](https://people.umass.edu/scable/LING753-SP12/Handouts/16.Zimmermann-2002.pdf)
und [Champollion](https://platform.openjournals.nl/PAC/article/download/22513/24088).
Bei *jeweils bis zu drei Männern* selektiert der Verteiler die
Kardinalkonstruktion über deren Kategorie und semantischen Schlüssel.
Eine Forderung nach genau einer Elementarprädikation würde die
Obergrenze ausschließen. Die MRS bildet die Kette vom Verteiler über
die Obergrenze zur Zahl mit zwei qeq-Bedingungen ab. Das Argument
der Zahl ist der Index von *Männern*. Die [Tests](../tests/quantity_scope.py)
überprüfen diese Kette, Dativ, Kongruenz und die Sperre für doppelte
Verteilung. Der Ansatz legt den Träger der Verteilung im weiteren
Kontext noch nicht fest. Bei *je einem Euro* liefert die ganze
quantifizierte NP die einzelne Einheit.

Für *Richtung Berliner Straße* kommen die unveränderliche Ortsableitung
und ein einfacher lokaler Kopf zusammen. Die Beschränkung gehört zum
Attribut in dieser Konstruktion. Die Köpfe koordinierter Adjektive
müssen sie nicht teilen. Die [Kontrollen](../tests/route_labels.py)
enthalten *am deutschen und Schweizer Ufer*, den regulären Genitiv
*in Richtung der Berliner Straße* und unpassende Zielbezeichnungen.

### Nomen und ihre Plurale

Der [Wortausgang kann beim en-Plural entfallen](https://grammis.ids-mannheim.de/fragen/10).
Eine eigene Klasse ersetzt *-um* bzw. *-on* durch *-en* und schließt
das einfache Anhängen derselben Endung aus. Der lexikalische Eintrag
bestimmt die Klasse. Die Endung allein genügt nicht. [Stadien](https://www.duden.de/rechtschreibung/Stadien)
hat zwei mögliche Grundformen, *Stadion* und *Stadium*. *Bus* und
die Komposita mit diesem Kopf erhalten das zweite s vor der Endung
in *Busse*, *Bussen*, *Busses* und im traditionellen Dativ *Busse*.
Bei *Utensil* liefert das vollständige Wörterbuchparadigma den
Plural *Utensilien*. Die [Proben](../tests/number_allomorphy.py)
prüfen die konkrete nominale Relation. Eine mögliche Analyse als
Name bleibt davon getrennt. *Bussen* kann auch der schweizerisch
geschriebene Plural von *Buße* sein.

### Mehrteilige Namen und Berufsangaben

[Einzelproben](../scripts/news_slots.py) mit der Option `--names`
setzen zusammenhängende Kandidaten in einen Akkusativrahmen.
Bei mindestens drei Bestandteilen wird die Folge ohne das erste
Wort getrennt geprüft. Die Klassifikation als Name ist unsicher.
Insbesondere können vorangestellte Attribute und weggelassene
Artikel den Test verfälschen. Von 147 dreiteiligen Gruppen ohne
erkannten Determinierer aus regulär abgelehnten Zeilen des Stands
mit 2.029 Treffern scheitern 83 als Ganzes und 39 ohne das erste
Wort. In den 60 entsprechenden Kontrollgruppen sind es neun bzw.
sechs. Diese Zählung betrifft Gruppen, keine geretteten Sätze.

Die [Belegprüfung](../scripts/news_titles.py) sucht in Leipzig 2022
für 560 geprüfte Komposita jeweils mindestens zwei verschiedene
Folgen aus registriertem Vornamen und weiterem Namenskandidaten.
Sie speichert nur die Anzahl der verschiedenen Paare. Für transparente
Köpfe mit etablierter Gegenform wird auch die zugehörige Berufsbezeichnung
gebildet. Die [Titelliste](../scripts/occupation_titles.py) bleibt
geschlossen. Die Konstruktion verlangt weiterhin einen Personennamen.

Die Ableitung aus einem Ortsnamen ist eine Eigenschaft des jeweiligen
Modifikators. Die Köpfe koordinierter Attribute müssen sie nicht
teilen. Damit sind *am deutschen und Schweizer Ufer* und die umgekehrte
Reihenfolge möglich. Bei einem Kompositum mit Bindestrich stammt die
rechte Interpunktion vom Zweitglied. Andernfalls kann die Grammatik
bei *Telekom-Chef Hans Müller schlafen* ein ungeschriebenes Komma
ansetzen und die Apposition als Pluralsubjekt deuten.

### Einheiten und mehrteilige Präpositionen

Der Eintrag für [*je* beim IDS](https://grammis.ids-mannheim.de/praepositionen/299650)
dokumentiert die Variation des Kasus bei Maßeinheiten. Der neue Eintrag
für den Nenner einer Rate verlangt eine zählbare singularische
Nominalprojektion ohne Artikel. *Je Aktie* kann am Betrag oder am
Prädikat stehen. Das konditionale *je nach* verlangt einen Dativ.
Neben einer vollständigen NP steht ein eigener Zugang für artikellose
Einheiten. Die Vorgabe eines substantivischen Kerns verhindert das
Abtrennen eines allein stehenden deiktischen *dem* in *je nach dem Wetter*.
Demonstrative mit ergänzendem Relativsatz und die Konjunktion *je nachdem*
brauchen eine eigene Untersuchung.

Die feste Folge *in Begleitung von* regiert den Dativ. *In Begleitung*
ohne *von* verlangt eine als Genitiv erkennbare Ergänzung. Die gleich
aufgebauten Folgen *in Zusammenhang mit* und *in Einklang mit*
bewahren die Rektion des letzten Gliedes. Die [Regressionen](../tests/rate_phrases.py)
prüfen die Kasusformen, Großschreibung und Verknüpfung mit dem
richtigen Bezugswort.

### Adjektive mit nominalem Erstglied

Nach der [Beschreibung der Nomen-Adjektiv-Komposita beim IDS](https://grammis.ids-mannheim.de/systematische-grammatik/969)
sind verschiedene semantische Verhältnisse zwischen den Gliedern
möglich. Die GG führt deshalb ein Prädikat für das Gesamtwort. Die
[Wortliste](../scripts/compound_properties.py) enthält 357 geprüfte
Paare einschließlich der jeweiligen Fuge. Für 350 findet die Option
`--check-evidence` mindestens eine passende Form in Leipzig 2022.
Sieben weitere Paare stammen aus der Entwicklung. Die automatische
Belegsuche weist die Form nach. Sie entscheidet weder über die
Lesart noch über die Zulässigkeit jeder flektierten Form.

Für die Steigerung ist das rechte Glied maßgeblich. Die neue Klasse
verbindet Umlaut mit dem Superlativ auf *-st* bei *-arm*, *-schwach*
und *-stark*. Bei bestehenden Wörterbucheinträgen verlangt die
Zuordnung beide vollständig ausgewiesenen Steigerungsformen. Die
[Formproben](../tests/adjective_compounds.py) prüfen die attributive
und die prädikative Verwendung in konstanten syntaktischen Umgebungen.
Die Kombination mit *Haus* dient der Formkontrolle. Sie ist kein
Urteil über die Plausibilität der Aussage.

### Gemeinsame Lücken und lokale Bezugswörter

Bei [Across-the-board-Extraktion](https://refubium.fu-berlin.de/bitstream/handle/fub188/46334/478-M%C3%BCllerEtAl-2024.pdf?isAllowed=y&sequence=1#page=608)
kann dieselbe Abhängigkeit in beiden Konjunkten vorliegen. In *der
Mann, der das Buch liest und den Film sieht* teilen die Verben das
Subjekt. Die Objekte müssen unabhängig bleiben. Umgekehrt teilen
sie in *das Buch, das der Mann kauft und die Frau liest* das Objekt.

In der GG trägt die extrahierte Phrase eine offene Differenzliste
für mögliche Bezugswörter nachgestellter Sätze. An ihr Listenende
wurden bei Kopffinalität die lokalen Ergänzungen angeschlossen.
Die gemeinsame SLASH-Struktur identifizierte dann auch diese
Ergänzungen. Das Unifikationsprotokoll zeigt den Konflikt unter
`SLASH.LIST.FIRST.ANC.INERT.LAST.FIRST.--NOM-PRED`. Ein solcher
Pfad greift bereits jenseits des eigentlichen Listensegments zu.

Die neue Anordnung für Valenz, Modifikation und Verbalkomplexe
führt die aktive Liste der Kopftochter zuletzt. Die Zugänglichkeit
von SELF und INERT bleibt richtungsabhängig. Die drei möglichen
Bindungspositionen bleiben unverändert. Bei mehr als drei Kandidaten
kann sich durch die Reihenfolge die Auswahl ändern. Die
[Proben für gemeinsame Extraktion](../tests/shared_extraction.py)
prüfen die Verbargumente sowie Kasus, Kongruenz und Interpunktion.
Die [Proben für Inhaltssätze](../tests/content_anchors.py) prüfen
die Bindung an das Bezugsnomen.

### Freie und attributive Relativsätze

[Fuß und Grewendorf](https://staff.germanistik.rub.de/eric-fuss/wp-content/uploads/sites/131/2019/12/GGSFreiburgHANDOUTKurz.pdf)
beschreiben die unterschiedliche Distribution der freien Relativsätze
mit d- und w-Pronomen. In der GG lizenzierte ein Komma eine zweite
Struktur für *der Mann, der schläft*. Die Verbindung aus NP und
freiem Relativsatz ergab ein Pluralsubjekt, das sogar *lachen*
als Matrixverb zuließ. Die GG nimmt für diese Konkurrenz eine eigene
Beschränkung an. Ein freier d-Relativsatz eröffnet nach einem bloßen
Komma kein neues Glied einer nominalen Liste. Ein ausgesprochenes
*und* ist möglich. Das ist eine konservative Analyse für geschriebenen
Text. Sie kann bei einer gemeinten unmarkierten Aufzählung mit einem
freien d-Relativsatz zu eng sein.

Für *dem, der mir hilft* gibt es eine selbständige Konstruktion
mit einem Demonstrativpronomen als Kopf. Der Dativ stammt vom
äußeren Prädikat, der Nominativ von *helfen*. Die Indizes sind
identisch. Bei einer asyndetischen Fortsetzung mit unausgesprochenem
Subjekt fordert die GG Übereinstimmung in Person und Numerus mit
dem vorangestellten Subjekt. Der Vergleich greift nur, wenn beide
Stellen Subjektlücken sind. Die [Regressionen](../tests/shared_extraction.py)
enthalten Subjektwechsel und Auslassungen eines Objekts.

### Resultat und Empfänger

Die [Beschreibung von *einbringen*](https://www.duden.de/rechtschreibung/einbringen)
belegt einen Empfänger im Dativ und einen Ertrag oder eine Folge im
Akkusativ. Das vorhandene zweistellige Verb bleibt für die Variante
ohne Dativ zuständig. Der ergänzte Eintrag verlangt beide Objekte
und selektiert dieselbe Verbpartikel. Die [Kontrollen](../tests/relative_heads.py)
prüfen die Rollenbindung, den Kasus und die Unterscheidung von
*reinbringen*.

### Ortsmarken

Die [journalistische Spitzmarke](https://journalistikon.de/spitzmarke/)
kann die Herkunft einer Meldung angeben. Das berichtete Geschehen
kann anderswo stattfinden. Die GG analysiert einen geografischen
Eigennamen, einen Gedankenstrich und einen grammatisch eigenständigen
Satz. Ein unbekanntes großgeschriebenes Wort reicht nicht aus. Die
Relation `dateline_rel` verknüpft das Ereignis der Meldung mit der
Ortsmarke. Die eigene Ortsangabe des Verbs bleibt davon unabhängig.
Das gilt auch in der deutschen und englischen Ansicht des Explorers.

Die Tokenklassifikation berücksichtigt den neuen Satzanfang nach
einem oder zwei großgeschriebenen Wörtern in Anfangsstellung.
Die syntaktische Ortsmarke verlangt zusätzlich einen belegten
Ortsnamen. Ortsmarken mit Agenturkürzel in Klammern oder Schrägstrich
sind damit nicht allgemein erfasst. Die [Tests](../tests/report_datelines.py)
umfassen Meldungen, Fragen, Eigennamen, Kleinschreibung, Fragmente
und die üblichen Verwendungen von Doppelpunkt und Gedankenstrich.

### Regierte Pronominaladverbien und prädikative PPs

Die [Beschreibung der Pronominaladverbien beim IDS](https://grammis.ids-mannheim.de/systematische-grammatik/523)
motiviert die Unterscheidung von Präposition und Verweiselement.
Die vorhandenen lexikalischen Regeln erhalten weitere Formen der Reihen
*da(r)-* und *hier-*. Die Selektion durch das Verb bleibt erhalten.
*Darunter leiden* hat eine Analyse mit regiertem *unter*. *Hierunter*
verwendet denselben Rahmen mit proximalem Verweis. Für die Frage
*Worunter leidet er?* bindet das Fragewort die passende Leerstelle.
*Hierüber* enthält nur ein r. Für *wo-* und *da-* richtet sich die
Form nach dem Anlaut der Präposition.

*Für* und *gegen* regieren in der Stellungnahme den Akkusativ.
Die pronominalen Prädikate *dafür* und *dagegen* haben keinen weiteren
nominalen Anschluss. Der neue Schnittmengentyp erlaubt am fertigen
Pronominaladverb ein Satzschlusszeichen. Eine Präposition mit noch
offenem Komplement erhält diese Eigenschaft dadurch nicht.
Die [Proben](../tests/pronominal_prepositions.py) trennen valenzgebundene
Lesarten von bereits vorhandenen adverbialen Verwendungen.

### Eine Wortform kann ihre nominale Lesart vermissen lassen

Der frühe Wörterbuchabgleich hatte bereits eine einzige erkannte Form
als Grund für das Überspringen eines Paradigmas gewertet. Das trifft
auch auf Homographen wie *Vorhersage* und *Leihe* zu. Die neue
[Messung](../scripts/nominal_coverage.py) untersucht vollständige
passive Wortkanten nach einem vorgeschalteten Artikel. Das vermeidet
die Sonderbehandlung des Satzanfangs. Auch eine nominale Kante beweist
noch keine richtige Lesart. Sie kann auf Konversion beruhen.

Von 14.681 auswertbaren Paradigmen hatten 257 gar keine Nominalkante
und 125 nur bei anderen Formen als dem Lemma eine solche Kante.
Die [Auswahl](../scripts/orthographic_nouns.py) beschränkt sich auf
161 geprüfte Lemmata mit übereinstimmendem Genus in beiden Ausgaben
von Wiktionary und ohne widersprechenden Genusbeleg in HDT. Beide
Wörterbuchausgaben können dieselben Quellen benutzen. Die Flexion und
die 388 Bedeutungen werden über den vorhandenen Generator in die
gemeinsame GG übernommen. Die [Satzproben](../tests/recovered_nominals.py)
prüfen pro Lemma das nominale Prädikat, einen Genuskontrast und die
Pluralverteilung. Eine Wortform mit anderer Bedeutung darf dabei
weiterhin eine Analyse haben.

### Mitteilung im Vorfeld

Die [amtliche Regel zu Anführungszeichen](https://grammis.ids-mannheim.de/rechtschreibung/6211)
unterscheidet die Satzzeichen der angeführten Äußerung von denen des
Trägersatzes. Vor einem nachgestellten Redebegleitsatz entfällt der
innere Schlusspunkt. Fragezeichen und Ausrufezeichen bleiben erhalten.
Die [Proben](../tests/quoted_messages.py) verlangen das äußere Komma
und zueinander passende Anführungszeichen. Bei einer Aussage können
auch zwei koordinierte Teilsätze den zitierten Inhalt bilden.

Eine erste Fassung sättigte direkt die letzte SUBCAT-Stelle des
Begleitsatzes. Das gelang bei *sagt er*. Bei *hat er gesagt* muss
die Satzklammer aber vor der Kombination mit dem Vorfeld geschlossen
sein. Die GG benutzt dafür die bestehende Komplementextraktion.
Der lokale Wert des Zitats bindet genau eine offene SLASH-Stelle.
Das Berichtsprädikat wählt die Satzart und teilt sein Inhaltsargument
mit dem Label der Äußerung. Die früher mögliche Analyse als asyndetische
Koordination mit einem hinzugedachten Pronomen entfällt.

Die Auswahl orientiert sich an der Verteilung abhängiger Verbzweitsätze
bei [Meinunger](https://www.leibniz-zas.de/fileadmin/Archiv2019/mitarbeiter/meinunger/V2-discourse.pdf).
Die Einzelentscheidungen zu berichtenden Verben sind überprüfbare
lexikalische Hypothesen. So kann *schildern* eine Aussage wiedergeben,
während für *fragen* eine Frage nötig ist. Ein Perfekt oder ein
abgetrennter Verbzusatz ändert diese Auswahl nicht. Die Extraktion
erhält auch den Hinweis auf den Grad einer Handlung. Dieser kann einen
zusätzlichen [Konsekutivsatz](https://grammis.ids-mannheim.de/systematische-grammatik/2103)
lizenzieren, etwa bei *so laut gesagt, dass alle ihn hören*.

### Bezugsgruppen und nominale Bezeichnungen

Bei einem [Relativsatz](https://grammis.ids-mannheim.de/terminologie/611)
zu einer Koordination
ist die gesamte gesättigte Gruppe ein möglicher Bezugspunkt. Die
bestehende Regel für bereits bestimmte Bezugsgrößen hat deshalb
einen zweiten Untertyp. Er identifiziert den Index der ganzen
Koordination mit dem Bezug des [Relativpronomens](https://grammis.ids-mannheim.de/terminologie/1890). Der Kasus im
Relativsatz bleibt unabhängig. Die [Tests](../tests/relative_heads.py)
unterscheiden einen Pluralbezug von einem Bezug allein auf das letzte
Glied.

Für die [engen Verbindungen von Nomen und Namen](https://dict.leo.org/grammatik/deutsch/Satz/Satzgliedbau/Nomen/Apposition.xml?lang=de)
erprobt die GG zwei getrennte Analysen. Bei *Zweitligist Hansa
Rostock* bezeichnet die Spielklasse denselben Referenten wie der
lexikalisch belegte Vereinsname. Die Konstruktion teilt ihre
Grundstruktur mit Personenbezeichnungen. Die Spielklasse erlaubt
weder die beliebige Kombination von zwei Großschreibungen noch den
artikellosen Gebrauch von *Zweitligist* allein. Die Zugehörigkeit zu
einer bestimmten Liga ist veränderliches Weltwissen.

Bei *zum Thema Bildung* bestimmt das linke Nomen die externe
Flexion. Der Inhalt steht in Zitierform und hat einen eigenen Index.
Die Relation `topic_label_rel` verbindet beide. Die vorläufige
Regel verlangt einen klassifizierenden Kopf im Singular aus einer
geschlossenen Klasse und eine einteilige nominale Bezeichnung ohne
eigene offene Komplemente. Eine allgemeine Apposition beliebiger
Nomen würde unter anderem *das Haus Bildung* erlauben. Die
[Kontrastproben](../tests/nominal_labels.py) prüfen auch den
Unterschied zu einem Genitivattribut und zu einer Berufsbezeichnung.

Bei [Titeln mit Untertitel](../tests/subtitles.py) verlangt die GG
innerhalb der Anführungszeichen zwei eigenständige nominale
Zitierformen und dazwischen einen Gedankenstrich. Der Untertitel
gehört zum Haupttitel. Die gesamte Folge kann die Titelstelle einer
Werkbezeichnung besetzen. Die neue Zwischenkategorie kann weder frei
als Argument noch als Satz auftreten.

### Prädikative und Vergleichsgrößen

Die [Valenzbeschreibung von *bezeichnen*](https://grammis.ids-mannheim.de/verbs/view/401503/3)
und der [Überblick zu Prädikativen](https://grammis.ids-mannheim.de/terminologie/202)
motivieren getrennte Selektionsrahmen. Bei *Er bezeichnet sie als
klug* ist die Objektvariable zugleich das externe Argument von
*klug*. Bei *halten* ist dafür *für* erforderlich. Ein nominales
Prädikativ folgt dem strukturellen Kasus seines Controllers. Im
persönlichen Passiv steht es deshalb im Nominativ. Genusgleichheit
ist keine Voraussetzung. Der Bezug zwischen Kasus und Diathese
wird im morphologischen Kasuswert ausgedrückt. Der Ereigniswert
`--PSV` bleibt im semantischen Export atomar.
[Proben zur Selektion](../tests/selected_predication.py).

Bei *mehr als* und *weniger als* unterscheidet die GG eine Schranke
für ein Maß von einem [Vergleich](https://grammis.ids-mannheim.de/systematische-grammatik/2117)
mit einem anderen Handlungsträger. Die Kennzeichnung für eine echte
Maßeinheit ist enger als die allgemeine Verträglichkeit mit einem
Zahlwort. So darf *Er arbeitet mehr als drei Männer* einen Vergleich
ausdrücken. In *Er hilft weniger als zehn Kindern* begrenzt *weniger
als* die Anzahl der Empfänger. Bei *zehn Kinder* ist nur der
Nominativvergleich mit anderen Helfern möglich. Die
[Mengenproben](../tests/quantity_bounds.py) prüfen die Verknüpfung
der Zahl mit dem Nomen und die Valenz der Vergleichslesart.

### Zusammensetzungen und Schreibvarianten

Die [Validierung der Erstglieder](../scripts/nominal_families.py)
benutzt Leipzig 2022. Pro geprüftem Erstglied verlangt sie
mindestens zehn Belege aus deduplizierten Zeilen und je nach
Fugentyp mindestens acht, zwölf oder 22 verschiedene rechte Lemmata.
Mehrere Flexionsformen eines Lemmas zählen nur einmal. Links wird
eine eindeutige Prädikatszuordnung im gefilterten Inventar verlangt.
Die 477 zusätzlichen Formen laufen durch die bestehende Komposition.
Der Nachweis einer produktiven Wortfamilie garantiert weder die
Lesart jedes Kompositums noch die Zulässigkeit einer artikellosen
Verwendung im Satz.

Die [Schreibproben](../tests/news_typography.py) trennen kanonisch
äquivalente Umlautschreibungen, gruppierte Zahlen, Temperaturangaben
und Apostrophe an lizenzierten Kurzformen. Die Zifferngruppen
müssen vollständig sein. Bei Tausenderpunkten verlangt die neue
Normalisierung mehrere Gruppen, damit ein einzelner Punkt nicht
vorschnell als Tausendertrennung gelesen wird. Großschreibung,
Satzschluss und die Auswahl der Startsymbole bleiben eigenständige
Bedingungen.

### Belegte Vornamen vor einem möglichen Nachnamen

[Wikidata Names](https://names.toolforge.org/) von Sascha Brawer
liefert Schreibungen von Vornamen und Familiennamen unter CC0.
Die beiden Listen enthalten auch Homonyme. Eine Zeile in der
Vornamenliste genügt daher nicht zur Aufnahme. Die
[Validierung](../scripts/news_given_names.py) verlangt zusätzlich
mindestens zwei Kombinationen mit einem belegten Familiennamen in
Leipzig 2022, höchstens drei Belege der kleingeschriebenen Form und
eine gesichtete Liste. Pro Zeile zählt dieselbe Kombination höchstens
einmal. Gespeichert werden nur die 727 ausgewählten Schreibungen.
Die Daten sind auf konkrete Prüfsummen festgelegt, da der Anbieter
die Dateien regelmäßig aktualisiert.

Die Tokenspur bleibt gebunden. Sie kann zusammen mit einem eigenen
Nachnamen eine einzelne Person bezeichnen. Dass *vital* ein Adjektiv
ist, schließt die Namenslesart von *Vital* in einer solchen Folge
nicht aus. Das Subjekt aus Vorname und Nachname verlangt als Ganzes
den Singular. Bei der Koordination mehrerer Namen greift wiederum
die gewöhnliche Koordinationskongruenz. Die
[Kontrastproben](../tests/news_persons.py) prüfen die beiden Namen
auch in der semantischen Darstellung. Sie unterscheiden den
Genitiv in *Marios Tisch* von einer Lesart mit *Tisch* als Nachnamen.
Der [Rollenkatalog](../scripts/occupation_titles.py) wird getrennt
davon gepflegt. Kein Titel kann allein eine Folge beliebiger Nomen
zu einem Personennamen machen.

### Getrennte Prüfung nominaler Konjunkte

Die [Paarprobe](../scripts/news_conjuncts.py) beschränkt sich auf
zwei nominale Köpfe, eine explizite Konjunktion, eine zusammenhängende
Projektion und höchstens 18 syntaktische Wörter ohne Verb. Sie prüft
die gesamte Wortgruppe und beide Teile im gleichen Kasus. Bei
Subjekten wird die Verbform an den Numerus angepasst. Der Sonderfall
*oder* bleibt bei Subjekten außer Betracht. Eine einfache gemeinsame
Präposition wird für den zweiten Teil wiederholt. Ein verschmolzener
Artikel lässt sich nicht zuverlässig auf das zweite Glied übertragen.
Geteilte Determinierer und fehlerhafte Dependenzen können bewirken,
dass nur die Gesamtgruppe analysierbar ist. Erfolgreiche Originalsätze
bilden deshalb eine eigene Kontrollgruppe. Diagnostische Sätze zählen
in keiner Messung als zusätzliche Korpustreffer.

Für den Durchgang mit den ursprünglichen Satzurteilen des Stands
mit 2.061 Treffern und der Diagnosegrammatik vor der Singularbindung
der neuen Vornamen ergaben 336 Paare 999 verschiedene Probesätze.
Die Zeilen zählen Paare, nicht verschiedene Originalsätze.

| Original | alle drei | nur Gesamtgruppe oder ein Teil zusätzlich | nur linkes Glied | nur rechtes Glied | keines | beide Glieder einzeln, nicht gemeinsam | Wortlücke oder Limit |
|---|---:|---:|---:|---:|---:|---:|---:|
| keine Analyse | 92 | 19 | 41 | 19 | 15 | 6 | 6 |
| analysiert | 111 | 20 | 2 | 3 | 0 | 0 | 2 |

Nur sechs der 198 Paare aus Sätzen ohne Analyse legen isoliert ein
Problem des Verknüpfens nahe. Unter den sechs sind auch fehlerhafte
Projektionen wie *in der Causa Stanisic und keinen Kontakt zu
Leverkusen*. Eine pauschale Lockerung der Koordination ist durch
diese Stichprobe nicht begründet.

### Namen mit unabhängiger Evidenz und Verblesarten

Die zusätzliche [Namensliste](../scripts/corroborated_names.tsv)
enthält 2.593 Ortsnamen aus Deutschland, Österreich, der Schweiz und
Liechtenstein sowie 422 Nachnamen. Der [Generator](../scripts/corroborated_names.py)
prüft die Orte gegen [GeoNames](https://download.geonames.org/export/dump/)
und die Nachnamen gegen [Wikidata](https://names.toolforge.org/).
Unabhängig davon muss im Nachrichtenmaterial von 2022 ein lokaler
Kontext bzw. zweimal die Verbindung mit demselben möglichen Vornamen
belegt sein. Kleingeschriebener Gebrauch spricht gegen die Aufnahme.
Die Auswahl ist konservativ. Ein Ortsname kann trotzdem auch eine
Person bezeichnen. Die Personennamen verlangen die passende Großschreibung
und tragen Singularmerkmale. Ein gebundener Vorname kann mit einem
vorhandenen Nachnamen kombiniert werden, auch wenn ein gleichlautendes
Wort eine andere lexikalische Analyse hat. Die Filter entfernen dabei
die konkurrierende Namenshypothese aus der Großschreibung.

Für Verben des Mitteilens kann ein Verbzweitsatz den Inhalt ausdrücken.
*Sie gab zu, sie habe ihn gesehen* und *Sie gab zu, dass sie ihn gesehen
habe* teilen eine Argumentstelle. Die [Proben zur Redewiedergabe](../tests/quoted_messages.py)
kontrollieren auch die Bindung des Inhalts an das Verb und die Stellung
des Redebegleitsatzes. Bei [Partikelverben](../tests/particle_frames.tsv)
sind Partikel, Hilfsverb, Stammwechsel und Ergänzungen Eigenschaften
des jeweiligen Lexems. Für die Flexion von *braten* geht die vollständige
Stammform der Anwendung eines kürzeren Musters für *raten* vor.

### Ein Artikel für koordinierte nominale Köpfe

In *im alten Haus und neuen Garten* kann die Endung von *im* beide
Artikelstellen abdecken. Die beiden Nomen bezeichnen verschiedene
Dinge. Entscheidend ist, dass für jedes Glied dieselbe Realisierung
des [Artikels](https://grammis.ids-mannheim.de/systematische-grammatik/371)
möglich ist. Im Dativ Singular fallen Maskulinum und Neutrum bei *dem*
zusammen. Ein gemeinsamer Genuswert würde *Haus und Garten* ausschließen.
Eine gemeinsame Kasusforderung ohne Prüfung der Artikelform würde
dagegen auch *im Haus und Küche* zulassen. Adjektive müssen in jedem
Glied mit der [Flexion nach bestimmtem Artikel](https://grammis.ids-mannheim.de/progr%40mm/4063)
verträglich sein.

Die konkrete HPSG-Analyse ist eine Hypothese der GG. Die Koordination
hält die beiden lokalen Kongruenzwerte zugänglich. Eine eigene Selektion
verhindert, dass eine gewöhnliche Nullartikelregel die offene Stelle
besetzt. Jedes Glied erhält eine definite Quantifikation mit seiner
eigenen Restriktion. Die Präposition bezieht sich auf den Index der
Gruppe. Die [Regression](../tests/shared_articles.py) prüft diese
Verknüpfungen und das Fortbestehen unabhängiger PPs. Die Konstruktion
gilt zunächst für zwei singularische Glieder bei verschmolzenem Artikel.

### Referenzzeit, Zeitdauer und zeitlicher Abstand

Die [zeitliche Einordnung](https://grammis.ids-mannheim.de/systematische-grammatik/1318)
kann sich am Sprechzeitpunkt oder an einer kontextuell gegebenen Zeit
orientieren. In *kommende Woche* erhält ein zeitliches Nomen eine
deiktische Lesart. Die gewöhnliche Bedeutung des Partizips in *der
kommende Zug* bleibt erhalten. Für diese Verwendung folgt die Flexion
dem [adjektivischen Muster im Genitiv](https://grammis.ids-mannheim.de/fragen/36).
*Nächstes Jahr* und *Anfang nächsten Jahres* verlangen verschiedene
Endungen. Das gilt auch für die entsprechend gebildeten längeren Stämme.

In *zwei Stunden später* messen die Stunden die Verschiebung gegenüber
der Referenzzeit. In *er schläft zwei Stunden* messen sie die Dauer des
Schlafens. Der erste Fall bildet mit dem rechten Kopf eine Einheit, die
allein im Vorfeld stehen kann. Die Maßgruppe muss im Akkusativ stehen
und eine Zeiteinheit enthalten. Bei einer vollständigen PP verlangt die
Abstandslesart einen zeitlichen oder situativen Bezugspunkt. Die PP
sättigt ihren Dativ selbst. Die Messung darf nicht erneut auf dieselbe
PP angewendet werden. In der MRS verweist ARG1 von `measure_rel` auf
die Abstandsrelation, ARG2 auf die Maßgruppe. Die Abstandsrelation
verbindet das Matrixereignis mit dem gegebenenfalls ausgesprochenen
Bezugspunkt. Die gewöhnliche nominale Lesart bleibt für Kontexte wie
*die zwei Tage nach der Wahl* verfügbar.

### Präpositionen innerhalb erweiterter Attribute

Der Unterschied zwischen *in dem Garten* und *im Garten* betrifft
die Realisierung des Artikels in der [Präpositionalphrase](https://grammis.ids-mannheim.de/terminologie/209).
Eine [Partizipialphrase](https://grammis.ids-mannheim.de/terminologie/639)
kann beide als Modifikator enthalten. Die GG hatte für die Kurzform
am Ziel des Modifikators zusätzlich `PRD +` verlangt. Die gemeinsame
lexikalische Regel `event-pp-modifier-rule` lässt den Wert von PRD
beim Ziel offen. Sie verlangt weiterhin einen verbalen, adjektivischen
oder partizipialen Kopf und ein Ereignisargument. Kasus, Ergänzungen
und Determination bleiben lokal. Die [Minimalpaare](../tests/attributive_pp.py)
prüfen unter anderem, dass *im Garten* in *der im Garten schlafende
Mann wartet* an das Schlafen anschließt. Die Dativforderung von
*helfen* und die Objektforderung von *fällen* bleiben erhalten.

### Geltung, Wert und unpersönliche Notwendigkeit

Das [Bedeutungsspektrum von gelten](https://www.duden.de/rechtschreibung/gelten)
erklärt, weshalb eine rein morphologische Lösung für *die Regeln gilt*
ungeeignet ist. Der seltene Imperativ ist belegt. Den Fehler erzeugte
die Annahme eines beliebigen Akkusativobjekts. Das Wertprädikat
selegiert eine Währung, einen Grad oder einen pronominalen Ausdruck
für eine Menge. Der Rahmen für *es gilt einen Versuch* hat ein
Expletivum. In *das gilt es zu prüfen* stammt das vorangestellte Objekt
vom Infinitiv. Die allgemeine Regel für kohärente Verbindungen liefert
diese Stellung aus demselben Lexemeintrag, der die abgesetzte Gruppe
in *es gilt, das Problem zu lösen* lizenziert. Dativ, Anwendungsbereich
und Geltungsdauer behalten ihre bisherigen Analysen.
Bei einem verneinten Währungsbetrag trägt *kein* die Kongruenzmerkmale
derselben Einheit wie *ein*. Siehe die [Kontraste](../tests/value_frames.py).

### Temporale Grenzangaben

*Ab sofort* und *bis dahin* lassen sich über einen von der Präposition
selegierten Zeitpunkt erklären. Für den anaphorischen Ausdruck *dann*
sind beide Randpositionen möglich. Die [Grenztypen](../tests/boundary_adverbs.py)
sind Beschränkungen der jeweiligen lexikalischen Lesart. Sie erzeugen
keine frei einsetzbaren Nominalgruppen. Der Zeitindex in der MRS wird
von der Präposition und der Zeitangabe geteilt. Die Intervallregel
kann auch *von gestern bis heute* bilden. Hat die rechte PP ein solches
Zeitadverb als Endpunkt, muss der linke Bezug mit einem Zeitintervall
vereinbar sein.

### Zitierte Einzeltitel und selbständige Ausdrücke

Die Kombination eines Werknomens mit einem [Titel](../tests/work_titles.py)
kann innerhalb der Anführungszeichen eine Nominalprojektion mit offener
Artikelstelle sättigen. Die Konstruktion verlangt Singular, Zitiernominativ
und gegebenenfalls starke Adjektivflexion. Die Beschränkung auf diese
Kombination schützt vor einer allgemeinen Freigabe artikelloser
zählbarer Nomen. Außerhalb solcher Konstruktionen setzt die Wurzel
für nichtverbale Äußerungen lexikalische Vollständigkeit voraus. Damit
genügt etwa ein gebundener Berufstitel allein noch nicht als Fragment.

Auch ein finiter Satz kann ein Titel sein. Dafür muss das Bezugsnomen
ein Werk oder eine benennbare sprachliche Einheit bezeichnen. Die
Einschränkung gilt ebenso für den Fragmentsatzstart. Andernfalls könnte
die Sprecherangabe in *Peter „Ich komme.“* ohne den Doppelpunkt durch
eine Titelanalyse ersetzt werden. Die [Kontrollen zur direkten
Rede](../tests/attributed_turns.py) und die [Titelproben](../tests/work_titles.py)
prüfen die Lesarten getrennt.
Der Abschluss der Anführung unterscheidet das titelinterne Satzzeichen
von einem äußeren Satzzeichen. Für die Variante mit äußerem Satzzeichen
muss die entsprechende Interpunktionsregel tatsächlich angewandt sein.

### Wer handelt im Infinitiv?

In *Er ist bereit, das Buch zu lesen* liest die durch das Subjekt
bezeichnete Person. In *Ihr gelingt es, das Buch zu lesen* liefert
der Dativ den Bezug. In *Sein Ziel ist es, das Buch zu lesen* ist das
Ziel kein Leser. Die drei Valenzmuster unterscheiden sich sowohl
syntaktisch als auch in der [semantischen
Kontrolle](../tests/infinitive_arguments.py). Ein Kontrolleur teilt
seinen Referenzindex mit dem unausgedrückten Subjekt des Infinitivs.
Die Kasusmerkmale bleiben unabhängig. Bei einer Inhaltsangabe verweist
die übergeordnete Relation auf das Label der Handlung. Das Nomen
wird dadurch kein Argument der Handlung. Vgl. [IDS zu
Infinitivkonstruktionen](https://grammis.ids-mannheim.de/terminologie/909)
und [Müller zur HPSG-Analyse komplexer
Prädikate](https://hpsg.hu-berlin.de/~stefan/Pub/complex.pdf#page=70).

Eine lexikalische Alternation bei *gelingen*, *glücken*, *misslingen*
und *missglücken* erlaubt eine Infinitivgruppe als Subjekt oder ein
[Korrelat](https://grammis.ids-mannheim.de/systematische-grammatik/395).
Das Korrelat ist auch im Vorfeld ein Argument. Das verhindert eine
zusätzliche Analyse mit reinem Vorfeldfüller und erlaubt Modifikatoren
zwischen Dativ und Infinitiv. Ohne expliziten Dativ bleibt der Handelnde
implizit. *Leichtfallen* und *schwerfallen* nutzen für die getrennte
Partikel die vorhandene Regel für Kontrolle mit rechter Satzklammer.
Für die Auswahl der Hilfsverben siehe [gelingen](https://www.duden.de/rechtschreibung/gelingen),
[misslingen](https://www.duden.de/rechtschreibung/misslingen) und
[glücken](https://www.duden.de/rechtschreibung/gluecken).

Die Lexeme für [schaffen](https://grammis.ids-mannheim.de/verbs/view/400845/1)
und [lieben](https://grammis.ids-mannheim.de/verbs/view/400763/2)
selegieren bei nachgestelltem Infinitiv ein Akkusativkorrelat.
*Vermeiden* verfügt zusätzlich über die Variante ohne Korrelat.
Unbetontes Akkusativ-*es* kann keine asyndetische Objektreihe eröffnen.
Eine eigenständige korrelierte Infinitivgruppe kann nicht zugleich
in den Verbalkomplex integriert werden.

### Satzwertige Infinitive und Zeichensetzung

Die Unterscheidung in [§ 73 E1, E2 und E4](https://grammis.ids-mannheim.de/rechtschreibung/6203)
betrifft den Projektionsstatus der Gruppe. Wo ein Nomen, ein Adjektiv
oder ein Korrelat einen eigenständigen Infinitiv verlangt, erfordert
eine unmarkierte linke Grenze eine lexikalische Projektion. *Der Plan
zu kommen* und *der Plan, zu kommen,* sind so möglich. Eine erweiterte
eingeschobene Gruppe wie *der Plan, morgen zu kommen,* erfordert beide
Kommas. Für ein extrapoliertes Subjekt gilt dieselbe Bedingung zur
Paarung der Satzzeichen wie für ein extrapoliertes Komplement.
Die [kohärente Konstruktion](https://grammis.ids-mannheim.de/systematische-grammatik/1618)
bleibt für die dafür zugelassenen Verben verfügbar. Bewertende Adjektive
wie *wichtig* ergeben hier keine zweite, kommalose Lesart als freie
sekundäre Prädikate eines modalen *sein*.

Ein weiterer Kontrast betrifft die rechte Grenze von Aufzählungen
und lockeren Appositionen. In *Es gelingt ihm, dem Mann zu helfen*
können zwei Dative nebeneinander stehen. Ein abgetrennter Zusatz zu
*ihm* bräuchte hier einen Abschluss vor *zu*. Damit fällt die
Fehlanalyse weg, bei der *ihm, dem Mann* zusammen den Kontrolleur
bilden. Eine Konjunktion wie in *Es gelingt Peter und Maria zu lesen*
bildet eine eigenständige abgeschlossene Gruppe.

### Fokus und Vorfeld

In *schon gestern*, *schon im Garten* und *schon als er kam* steht
jeweils die ganze Gruppe im Vorfeld. Der [Bezugsausdruck einer
Fokuspartikel](https://grammis.ids-mannheim.de/systematische-grammatik/408)
kann also verschiedenen Kategorien angehören. Die Analyse trifft eine
konservative Auswahl zusammenhängender Fälle. Sie erfasst keine freie
Assoziation über Distanz und rekonstruiert keinen Akzent.

Bei einem deiktischen Adverb muss die Partikel dessen lexikalische
Projektion auswählen. Bei einem Adverbialsatz kann sie sich einmal
auf die Relation des Subjunktors beziehen. Die Regel teilt die
Kopfinformation, den Bezug zum Hauptsatz und die Interpunktion mit
dem eingebetteten Satz. Eine normale freie Modifikation von
Komplementsätzen bleibt ausgeschlossen. Die semantische Unterscheidung
ist in *Sie kommt, auch wenn er schläft* und *Sie kommt auch, wenn er
schläft* unmittelbar überprüfbar. Die [Fokusproben](../tests/adjunct_focus.py)
prüfen dazu den Argumentbezug der Partikel, die Verbstellung und
die Interpunktion. Das bestehende Testprogramm für die [nominalen
und präpositionalen Fälle](../tests/focus_particles.py) behandelt
auch mehrteilige Prädikatnamen im Suchmuster als wörtliche Zeichenfolge.

### Bezugsmaßstab und verkürzte Nebensätze

Bei [nach](https://grammis.ids-mannheim.de/praepositionen/299663)
unterscheiden sich Vor- und Nachstellung. *Nach dem Essen* liefert
einen Zeitpunkt, *meiner Einschätzung nach* den Bezugsmaßstab für
eine Aussage. Die postpositionale Variante selegiert eine vollständige
Dativgruppe mit einer Lesart als Einschätzung, Informationsgrundlage
oder Norm. Die Auswahl ist eine lexikalische Hypothese. Sie erklärt
auch die Possessivflexion und die Möglichkeit, die Gruppe zu
erweitern, etwa in *ihrer eigenen Aussage nach*. Es gibt keine neue
Stellungsmöglichkeit für temporales oder direktionales *nach*.

Für eine Quellenangabe im Vorfeld sind zwei Formen zu unterscheiden.
Ein finiter Satz erfordert ein Komma. Bei einer [formelhaften
Verkürzung](https://grammis.ids-mannheim.de/rechtschreibung/6205)
kann die Kennzeichnung fehlen. Eine Analyse als Partizip setzt
eine offene propositionale Argumentstelle voraus. Die vorhergehende
Teilstruktur darf weder ein Subjekt noch ein zusätzliches Komplement
eines unausgedrückten Finitums realisieren. Damit bleibt die
Kommapflicht bei *wie die Polizei berichtet* trotz des Zusammenfalls
von Partizip und Präsens bestehen. Das Ziel der Verknüpfung ist das
Berichtsereignis selbst. Der Satzinhalt wird weiterhin durch das
Prädikat des Hauptsatzes geliefert. Beim Empfänger eines Verbs wie
[mitteilen](https://grammis.ids-mannheim.de/verbs/view/400794)
muss auch im reduzierten Fall die lexikalische Kasusforderung gelten.

*Wenn nötig* und *falls möglich* bilden einen anderen Fall. Für die
Verkürzung im Vorfeld muss der Einleiter eine Bedingung ausdrücken
und das prädikative Adjektiv die Möglichkeit oder Notwendigkeit einer
Handlung bewerten können. Die Konjunktion behält ihre Skopusrelation.
Die Relation `condition_anaphora_rel` bezieht das unausgesprochene
Argument der Bewertung auf die Handlung im Hauptsatz. Dies ist eine
Analyse der häufigen ereignisbezogenen Lesart. Ein Kontext, in dem
sich die Bedingung auf einen anderen Sachverhalt bezieht, kann eine
andere Auflösung erfordern. Die Konstruktion lizenziert hier die
Vorfeldvariante. Die [Regressionen](../tests/reduced_adjuncts.py)
prüfen den Bezug, beide Kommavarianten und die Satzgrenzen.

### Lesarten bei den Gegenproben

*Er sagt dazu, er komme* besitzt zwei mögliche Analysen. In der einen
ist *dazu* ein Pronominaladverb mit eigenem Bezugsobjekt. In der
anderen ist es die Partikel des Verbs
[dazusagen](https://www.duden.de/rechtschreibung/dazusagen).
Die Perfektformen *er hat dazu gesagt* und *er hat dazugesagt*
unterscheiden die beiden. Der [Test für eingebettete
Verbzweitsätze](../tests/v2_contents.py) verlangt jeweils die passende
Struktur und im getrennten Präsens beide.

Bei *Peter hätte schon gestern kommen müssen* treten zwei zusätzliche
Ableitungen mit dem lokalen Fokus auf *gestern* auf. Der Kontrollfall
prüft den Bezug direkt. Bei *der Mann, der von der Frau gesehen wurde,
schläft* entfielen drei Ableitungen mit einer [nominalen
Aufzählung](../tests/attachment_roots.py) an der Grenze zum Relativsatz.
Die verbleibende Mehrdeutigkeit enthält weiterhin Unterschiede
zwischen Satz- und Fragmentwurzeln.

*Fenster* war im Lexikon als Gegenstand und Zeitangabe zugleich
eingetragen. Dadurch konnte *gestern* bei *das Fenster gestern
geöffnet* direkt das Gegenstandsnomen modifizieren. Die zeitliche
Sortierung sitzt jetzt auf dem bereits vorhandenen Eintrag
*Zeitfenster*. Diese Entscheidung betrifft den gewöhnlichen Gebrauch.
Die kontextuelle Verkürzung von *Zeitfenster* zu *Fenster* kann
weiterhin eine zeitliche Lesart nahelegen, die durch diese
lexikalische Unterscheidung allein nicht erschlossen wird.

### Satzmodus und Zitatgrenzen

Eine zitierte Frage kann Teil einer Aussage oder einer weiteren
Frage sein. In *Der Film „Wer kommt?“ beginnt.* trägt nur das Ereignis
des Kommens den Modus `ques`. In *Beginnt der Film „Wer kommt?“?*
haben ihn beide Ereignisse. `title_rel` verbindet den Referenten des
Werks mit dem Index des Zitats. Die binären Regeln teilen die äußeren
Interpunktionsbedingungen. Die darüber hinausgehende Identifikation
von `--PUNCT` beider Töchter gilt für die gewöhnliche Kombination,
während an der Titelgrenze nur der Kopf den Modus weitergibt.
Paarigkeit und Satzschlusszeichen bleiben getrennt überprüfbar.

Das Zitat modifiziert den nominalen Kopf vor der Sättigung seiner
Artikelstelle. Deshalb sind *zum Thema „Wer kommt?“* und *zu dem
Thema „Wer kommt?“* möglich. Nominale Bezeichnungen von Fahrzeugen
und Sonden lizenzieren allein noch kein satzförmiges Zitat. Eine
Nummer in *die Raumsonde „Voyager 2“* ist Teil der Bezeichnung.
Planetennamen können als zweites Glied der bereits vorhandenen
engen Apposition auftreten. Das entspricht der Unterscheidung
zwischen [Eigenname](https://grammis.ids-mannheim.de/terminologie/504)
und [appositiver Verbindung](https://grammis.ids-mannheim.de/terminologie/28).

### Inhalt und Folge im Nachfeld

*Gestern hat die Ministerin Anna Müller angekündigt, dass er kommt*
hat eine Lesart mit einer benannten Sprecherin und einer Mitteilung.
Der DASS-Satz kann bei Verben dieser Klasse eine Inhaltsstelle
besetzen. Ist diese Stelle nominal besetzt, kann das Nomen selbst
den Inhalt lizenzieren, etwa *den Plan, dass …*. Für die Lesart
als [Folge](https://grammis.ids-mannheim.de/systematische-grammatik/2103)
prüft die Grammatik bei diesen Mitteilungsrahmen eine Gradanzeige
wie *so laut*. Eine herausgestellte Zeit- oder Ortsangabe reicht
dafür nicht. Das ist eine lokale Beschränkung bestimmter Lesarten,
keine notwendige Bedingung für sämtliche deutschen *dass*-Sätze.
Insbesondere gibt es auch [finale Verwendungen](https://grammis.ids-mannheim.de/konnektoren/407098).
Die Kontraste stehen in `tests/predicate_boundaries.py`.

### Bewegungsereignis, Partikel und Hilfsverb

Die [Hilfsverbwahl](https://grammis.ids-mannheim.de/kontrastive-grammatik/4147)
ist eine Eigenschaft der jeweiligen Verblesart. Ein bewegtes Subjekt,
ein bewegtes Objekt und ein resultierender Zustand sind voneinander
zu unterscheiden. Das gilt auch dann, wenn ihre Partizipien gleich
aussehen. Die Gegenproben in `tests/lexical_perfect.py` prüfen die
Prädikate und bei eindeutigen Fehlern die vollständige Zurückweisung.
Beispielsweise ist *hat in die Tasche gelangt* eine Form von *langen*.
Daraus folgt keine Variante mit *haben* für *gelangen*.

Die Richtungslesarten belegen die vorhandene VCOMP-Stelle. Das
erfasst *läuft ihm nach*, *nachgelaufen* und *dass er ihm nachläuft*
mit einer Valenz. Für *nach*, *hinterher* und *entgegen* führt die
hier geprüfte Lesart den Bezugspunkt als Dativargument. Für *vorbei*
kann er fehlen. Bei Voranstellung kann *an der Tür vorbei* als ganze
Phrase auftreten. Die Präposition verlangt dabei den Dativ.
Zur Behandlung von Verbpartikeln im Prädikatskomplex siehe
[Müller, German Particle Verbs and the Predicate Complex](https://www.dfki.de/en/web/research/projects-and-publications/publication/3323).
Die Liste der Kombinationen in GG ist lexikalisch beschränkt.
Sie stellt kein Produkt aus allen Verbstämmen und Partikeln dar.

Zwei Verben können im rechten Satzrahmen getrennt stehen, etwa
*stehen geblieben*. Dafür verwendet die Grammatik bei sechs
ausgewählten Erstverben die Getrenntschreibung der VCOMP-Verbindung.
Die [amtliche Regelung zu Verbverbindungen](https://grammis.ids-mannheim.de/rechtschreibung/6153)
unterscheidet dabei auch übertragene Bedeutungen. Die Grammatik
entscheidet nicht für jedes Vorkommen, ob eine übertragene Bedeutung
und damit eine zusätzliche Zusammenschreibung vorliegt.

### Strecke und Leistung

Das [IDS-Valenzwörterbuch zu *laufen*, Lesart 3](https://grammis.ids-mannheim.de/verbs/view/400730/3)
belegt einen Streckenakkusativ, ein persönliches Vorgangspassiv
und das Perfekt mit beiden Hilfsverben. In GG trägt die Lesart
mit Streckenargument daher den unterspezifizierten Hilfsverbtyp
`auxf`, dessen beide Untertypen *haben* und *sein* sind. Das
Prädikat `_laufen_v_n-a_rel` bewahrt die Teilnehmerstruktur.
Die freie Bewegung ohne Streckenargument und das resultative
*die Schuhe kaputt laufen* behalten ihre eigene Hilfsverbwahl.

Die Selektion nutzt den semantischen Typ des Bezugsnomens. Eine
Strecke, ein Weg und ein Marathon können ein Laufereignis bestimmen.
Ein Personenname, ein gewöhnliches Gegenstandsnomen oder eine
Geldsumme liefern dafür keine hinreichende Information. Ein
Pronomen wie *ihn* kann auf den Marathon zurückverweisen. Für
die Lesart als sportliche Leistung kommen etwa *einen Rekord*
und *Bestzeit* in Betracht. *Bestzeit* ist dabei kein frei
verfügbarer Zeitmodifikator. Die Übertragung der Leistungslesart
auf das sportliche Gehen ist eine eigene Hypothese. Der
[Bericht des DLV](https://www.leichtathletik.de/aktuelles/news/news-detail/drei-normen-fuer-rio-dlv-geher-in-bestform)
belegt die Verbindung mit *in neuer Bestzeit*, nicht unmittelbar
den präpositionslosen Akkusativ.

Für Verben ohne entsprechendes Streckenargument verbindet
`distance-v-mod` eine vollständige akkusativische Längenangabe
mit einem Ereignis, dessen lexikalischer Rahmen einen zurückgelegten
Weg und ein bewegtes Individuum vorsieht. `distance_rel` hat das
Ereignis als ARG1 und die Maßangabe als ARG2. Die modifizierende
Regel kann bei expliziter Länge auch im Vorfeld greifen. Die
Kombination mit einem anschließenden Dimensionswort wie *weit*
hat Vorrang. Subjektextraktion und das Öffnen der Satzklammer
dürfen diese Nachbarschaft nicht unterbrechen. Die Kontrollen
in `tests/measured_paths.py` prüfen hier auch die Zahl der Analysen.
Der Explorer zeigt den Messwert in beiden Konstruktionen als
Strecke und lässt die verschiedenen MRS-Belege sichtbar.

Auch Modus und Ereignistyp schränken den Bezug ein. In *Er kann
drei Meter springen* muss die Entfernung zum Sprung gehören. Das
Modalverb hat einen eigenen Index, auf den sie sich nicht beziehen
darf. Andernfalls würde auch *Er kann drei Meter schlafen* eine
Ableitung bekommen. Eine Kopulaprädikation drückt ihrerseits keine
zurückgelegte Wegstrecke aus. Wenn ein Pronomen sich auf einen Weg
bezieht, kann seine Länge aber selbst das Prädikat bilden.
Zwei mehrdeutige Kontrollen in `tests/traversed_distance.py`
verbieten daher die Bewegungsrelation und lassen die Interpretation
als nominales Prädikat offen.

Eine ältere unabhängige Fehlerquelle betraf das Maßnomen selbst.
Bei *ein Kilo Freiheit* wurde der Inhalt als Bezeichnung wie in
*das Thema Bildung* zugelassen. Bei Maß- und Behältereinheiten
schließt jetzt schon der nominale Relationstyp diese Auswahl aus.
Die Gegenproben zur regulären Inhaltsangabe stehen in
`tests/measure_content.py`.

### Kontrollierte Kontraste der zweiten Arbeitsphase

Diese Gruppen wurden auf der Grundlage der Konstruktionsanalysen
zusammengestellt. Die Beispiele sind Teil der Entwicklung. Die
Zahlen messen den Effekt an diesen Beispielen und erlauben keine
Hochrechnung auf die Nachrichtentexte. Der Ausgangsstand ist das
Abbild der letzten Messung mit 2.138 Satzanalysen. Gezählt wird
jeweils, ob mindestens eine vollständige Ableitung existiert.
Bei den Negativbeispielen sind kleinere Zahlen besser.

| Gruppe | Positive Fälle | vorher erkannt | jetzt erkannt | Negative Fälle | vorher akzeptiert | jetzt akzeptiert |
|---|---:|---:|---:|---:|---:|---:|
| Hilfsverbwahl | 109 | 50 | 109 | 15 | 10 | 0 |
| Namen, Zitate und Prädikatsgrenzen | 88 | 57 | 88 | 16 | 2 | 0 |
| Weg und Strecke | 70 | 26 | 70 | 60 | 18 | 0 |
| Verbpartikeln und Verbindungen mit *bleiben* | 276 | 61 | 276 | 129 | 0 | 0 |
| Summe | 543 | 194 | 543 | 220 | 30 | 0 |

Die Einheiten sind Testfälle, einzelne Sätze können in mehreren
Gruppen vorkommen. Von den 850 Prüfungen der vier neuen Module
sind 85 weitere Hilfsverbkontraste und die beiden Kontrollen zur
Kopula von der binären Auswertung ausgenommen. Dort muss die
betreffende Lesart geprüft werden. Die vollständigen Prüfungen
sind in `tests/regression.py` registriert. Die binäre Auszählung
lässt sich separat ausführen.

```sh
python3 tests/construction_coverage.py "$IMAGE" --ace ../ace-fork/build/ace-compact
```

Eine korrekte Entscheidung über die bloße Analysierbarkeit schließt
falsche zusätzliche Lesarten nicht aus. Beispielsweise bleiben bei
*Er geht an der Tür vorbei* konkurrierende Analysen als Partikelverb
und als frei angeschlossene Wegangabe. Die Urteile zur syntaktischen
und semantischen Struktur gelten jeweils für die explizit geprüften
Relationen.

Am aktuellen Testabbild bestanden 2.578 Prüfungen aus 23 gezielten
Regressionsgruppen und der historischen Kontrollliste zusammen.
Die 850 neuen Prüfungen sind darin enthalten. Für den Explorer
wurden 220 Lesarten zu 143 Eingaben und die zweisprachigen
Regelhinweise für 2.541 aktive Regeln geprüft. Die Korpusmessung
oben bezieht sich weiterhin auf den vorherigen Stand.

### Korrelate und der Inhalt einer Präpositionalergänzung

Die syntaktische Stelle, die eine gewöhnliche PP besetzt, kann auch
durch ein Pronominaladverb und einen Inhaltssatz realisiert werden.
Die [IDS-Beschreibung der Korrelatkonstruktion](https://grammis.ids-mannheim.de/terminologie/727)
motiviert die Trennung von Verweis und Inhalt. Eine Vergleichsreihe
mit unverändertem Inhalt zeigt eine Lücke bei *Es geht darum, den
Mann zu finden* und *Es kommt darauf an, den Mann zu finden*. Zu
unterscheiden sind [*gehen, es*](https://grammis.ids-mannheim.de/verbs/view/400654/4)
und [*ankommen, es*](https://grammis.ids-mannheim.de/verbs/view/400292/1)
sowie die jeweilige Lesart mit abhängiger Frage.
Auch die [Abhängigkeitslesart von *ankommen*](https://grammis.ids-mannheim.de/verbs/view/400292/2)
ist hier einschlägig. Die folgenden Entscheidungen sind ein
Implementierungsvorschlag für die GG. Die IDS-Einträge motivieren die
Alternationen, sie liefern keine fertige Merkmalstruktur.

#### Ein Inhalt, zwei syntaktische Teile

Bei *Paul rechnet damit, dass Lea kommt* kann die Frage *Womit rechnet
Paul?* durch den Inhaltssatz beantwortet werden. Der Satz spezifiziert
kein zusätzliches Objekt neben *damit*. Ein Eintrag mit gewöhnlicher
PP bleibt für *Paul rechnet mit dem Besuch* und *Paul rechnet damit*
verfügbar. Für die diskontinuierliche Realisierung enthält die Valenz
ein formal regiertes Korrelat und einen gesondert zu sättigenden Satz.
Beide sind obligatorisch. Der Marker hat eine eigene PFORM und führt
keinen Gegenstand ein. Der oberste Handle des Nebensatzes besetzt
direkt eine Argumentstelle der Verbrelation. So kann weder die PP eines
beliebigen Verbs noch ein beliebiges Vorkommen von *damit* einen
Inhaltssatz nach sich ziehen.

Die Lexeme legen fest, ob ein Aussagesatz, eine abhängige Frage oder
ein kontrollierter Infinitiv möglich ist. Das ist eine Auswahl pro
Bedeutung. Insbesondere folgt aus *mit etwas rechnen* kein **ob**-Satz.
Das Subjekt eines finiten Satzes wird selbständig realisiert. Bei
*Ich rechne damit, zu gewinnen* ist der mitverstandene Gewinner der
Sprecher. Bei *Mir geht es darum, zu gewinnen* kommt der Bezug aus
dem Dativ. Ohne Dativ ist die Referenz kontextabhängig. Das formale
*es* liefert keine Person. Kasus und grammatische Funktion des Dativs
werden nicht auf den Infinitiv übertragen.

Bei Partikelverben kann die rechte Klammer im Mittelfeld zwei
Ergänzungen und anschließend das Satzkomplement verlangen. Der
Dativ im Vorfeld wird am noch unmodifizierten rechten Klammerteil als
SLASH-Abhängigkeit eingeführt. Die Ableitung erhält dieselben
Argumentstellen wie die Mittelfeldfolge. Eine bloße Analysezahl wäre
hier irreführend. Bei *Mir kommt es darauf an, dass Paul kommt* konnte
auch eine Dativstelle des unteren *kommen* den Vorfeldfüller binden.
Der Test verlangt daher eine Lesart mit dem Dativ am Matrixprädikat.

#### Grenzen der Ankerbildung

Die Wortbildungsregel für pronominale PPs und die Konversion eines
Pronominaladverbs zum Verbalmodifikator dürfen keine offenen Listen
von nominalen Antezedenten hinterlassen. Andernfalls kann die
Extraposition einen scheinbaren Bezug ohne einführendes Nomen
unifizieren. Die Listen beginnen leer und bleiben bei der Konversion
identisch. Eine anaphorische PP als Verbalmodifikator kann in den
betroffenen Fällen nur zusammen mit einem eigenständigen Gradreiz
einen freien konsekutiven *dass*-Satz stützen. Die Einschränkung
gilt am Ereignis und erzwingt keinen Ereignistyp für ein modifiziertes
Nomen. Echte nominale Anker und unabhängige Gradkonstruktionen sind
Kontrollfälle.

#### Prädikative Konstruktionen mit Infinitiv

Bei *Er ist dabei, das Buch zu lesen* und *Er ist in der Lage, das
Buch zu lesen* übernehmen die prädikativen Ausdrücke die Unterscheidung
zwischen Verlauf und Fähigkeit. Zum Verlauf siehe das
[FrameNet-Konstruktikon der HHU](https://framenet-constructicon.hhu.de/constructicon/construction?id=694).
Der Infinitiv gibt den Vorgang an. Die eingebettete Subjektstelle ist
mit dem Index des Matrixsubjekts verbunden. Die GG stellt die beiden
Bedeutungen durch verschiedene Prädikate dar. *In der Lage* ist hier
als feste Wortgruppe angesetzt. Das deckt keine interne Erweiterung
durch Adjektive und keine freie Extraktion einzelner Wörter daraus ab.
Die Regeln für räumliches *in* und für eigenständiges *dabei* bleiben
verfügbar. Einen Beleg für den Abschluss der Handlung liefert keine der
beiden Konstruktionen.

Für die Kontrolle der Akzeptabilität müssen zwei Ebenen getrennt
werden. *Er ist in die Lage, das Buch zu lesen* erlaubt in der älteren
Grammatik die Gruppierung *in [die Lage, das Buch]* mit modalem
*ist zu lesen*. Die neue Fähigkeitskonstruktion darf diese Folge nicht
lizenzieren. Eine allgemeine Beschränkung von Reihungen auf drei
Glieder wäre aber auch für *Sie kaufte Brot, Butter* wirksam.
Aus demselben Grund wird eine freie *dass*-Angabe bei einer
gewöhnlichen Kopula getrennt von der Selektion durch die
Verlaufskonstruktion geprüft.

#### Prüfkriterien

Das Modul `tests/correlated_arguments.py` enthält 97 Fälle mit
vorgegebener Argumentbeziehung, 33 weitere positive Kontrollen,
57 erwartete Ablehnungen und vier Kontrollen für einzelne Lesarten.
Die letzte Gruppe misst keine Ablehnung des Gesamtsatzes. Die
Frageeigenschaft des eingebetteten Ereignisses muss lokal bleiben.
Die Ausgabe für *Es kommt mir darauf an, wann Paul kommt* soll neben
dem Dativ die Frage als Inhalt von *darauf* erkennbar machen.

Für die binäre Auswertung ist die Gruppe über
`tests/construction_coverage.py --group correlated_arguments` auswählbar.
Gemessen wird mit denselben drei Satzwurzeln wie im Nachrichtenversuch.
Das Abbild nach der zweiten Arbeitsphase analysierte 69 von 130
positiven und fünf von 57 negativen Eingaben. Nach der Erweiterung
sind es 130 von 130 und null von 57. Diese Zählung enthält keine
Bewertung der alten Bedeutungsstrukturen. In den 97 Rollenprüfungen
am neuen Stand muss mindestens eine Ableitung den erwarteten
Zusammenhang aufweisen. Weitere Lesarten mit fingiertem nominalem
Anker gelten als Fehler. Die Beispiele wurden konstruiert und
gehören zur Entwicklung. Sie sagen nicht voraus, wie viele
Zeitungssätze zusätzlich eine vollständige Analyse bekommen.

### Schlussmessung nach der Erweiterung der Satzkomplemente

Mit identischen Satzwurzeln und den bisherigen Grenzen von 14 Sekunden
und 900 MB ergab der nächste vollständige Lauf auf den 5.000 Zeilen
2.127 Treffer (42,54 %), 2.150 regulär beendete Suchen ohne Ableitung,
429 Wortlücken und 294 Abbrüche. Gegenüber 2.138 Treffern kamen zwölf
hinzu und 23 entfielen. Von diesen 23 endeten 17 am Ressourcenlimit.
Weitere 17 zuvor erfolglose Suchen liefen ebenfalls ins Limit. Beim
Nachvollziehen der 34 zusätzlichen Abbrüche erreichten 33 die
Speichergrenze und einer die Zeitgrenze. Die Entwicklungshälfte gibt
damit einen anderen Befund als die konstruierten Positivbeispiele.

Bei den sechs verbliebenen Verlusten war jeweils eine andere Frage
zu klären. Dreimal fehlte eine Lesart mit ausgewähltem Pronominaladverb
und Inhaltssatz, zweimal eine Nummernangabe am Nomen und einmal eine
Koordination von Sätzen mit verschieden gebildeten Verbalkomplexen.
Eine wiedergewonnene Analyse ist nur dann ein Fortschritt, wenn sie
die beabsichtigte Struktur tatsächlich herleitet. Die folgenden
Änderungen sind in den 42,54 % noch nicht enthalten.

#### Welche Eigenschaften müssen Konjunkte teilen?

Bei der Kombination *Peter kann müde sein und Maria hat geschlafen*
bleibt die Wahl des Hilfsverbs in jedem Teilsatz lokal. Die Identität
der beiden vollständigen CAT-Werte verlangte bislang sogar gleiche
Werte für HEAD.AUX. Der neue Zweig `coord-comp-fin-v2` setzt auf
beiden Seiten ein finites Verb in Initialstellung unter einem besetzten
Vorfeld voraus. SUBJ, SUBCAT, VCOMP und UCOMPS sind abgearbeitet.
Satzmodus und nichtlokale Abhängigkeiten bleiben zwischen den Konjunkten
verknüpft. Die MRS-Koordination hat weiterhin zwei Ereignisindizes und
zwei Skopusargumente. Die Ergebniskategorie kommt vom linken Konjunkt.

Bei offenem linken Vorfeld und bei rechtem Nicht-V2-Satz bleibt die
Identität der Kategorien bestehen. Die drei Fälle sind durch V2 und
non_v2 disjunkt. Auch bei nichtfiniten und prädikativen Konjunkten
bleibt die bisherige Gleichsetzung erhalten. Die schon vorhandene
Sonderkonstruktion für *mit Bargeld oder Karte* verlangt Kasuskongruenz,
lässt aber die Artikelanforderungen der beiden Nomen unabhängig.
`tests/complete_conjuncts.py` prüft auch die Lesart *Maria hat die Frau
geholfen*. Die Frau hilft Maria. Ein alleinstehender Personenname
kann im Vorfeld Dativ sein.

#### Benennung durch eine Nummer

Die Nummer in *das Fenster des Hauses Nummer zwei* identifiziert
das Haus. Die Nummernangabe ist ein nummeriertes Nomen in Zitierform.
Der nominale Kopf behält seine Rektion und die Flexion des Genitivs.
Die Regel verlangt ein lexikalisch fertiges zählbares Nomen im
Singular mit offener Determiniererstelle, auch bei produktiver
Wortbildung. Die rechte Tochter enthält die Einheit *Nummer* und
ein Kardinale. `serial_label_rel` verbindet den Index des Kopfes mit
dem der Kennzeichnung. Der Explorer folgt von dort der bestehenden
Relation zur Zahl. Die Regel führt keinen zweiten Besitzer ein.

#### Explizite und implizite Beteiligte

In *Peter bringt ihr das Buch mit* hat der Dativ eine andere Funktion
als in *Mir liegt daran, das Buch zu lesen*. Im zweiten Fall kontrolliert
der Dativ das Subjekt von *lesen*. In der Empfängerlesart von
*mitbringen* ist der Dativ bei kontextuell erschließbarem Empfänger
weglassbar. Zur Unterscheidung von Realisierungsformen und semantischer
Zugehörigkeit siehe die [Komplemente in E-VALBU](https://grammis.ids-mannheim.de/systematische-grammatik/6468)
und die [Diskussion der Dativanalysen im IDS](https://grammis.ids-mannheim.de/terminologie/2023).
Die konkrete Verbauswahl und die Modellierung in der GG sind
Arbeitshypothesen.

`implicit-recipient-frame` erhält das dreistellige Prädikat mit
ungebundenem dritten Argument vom Typ *individual*. Die ausgedrückte
Sache oder Mitteilung bleibt als strukturelles Objekt erhalten. Nur
einzeln lizenzierte Lesarten der Übergabe, Präsentation und Mitteilung
haben diese Variante. Als Beispiel für die Grenze dient *Er spendiert
dem Bier*. Neben der fragwürdigen Analyse des ganzen Ausdrucks als
Dativ kommt die Gliederung *[dem] [Bier]* in Frage. Die Kontrolle
prüft den Empfänger am Demonstrativpronomen und das übergebene Gut am
Massennomen. Passiv und Partikelstellung werden unabhängig davon geprüft.

#### Notwendige lexikalische Voraussetzungen

ACE zerlegt die Pfade in `chart-dependencies` an Leerzeichen.
Ein mit Punkten geschriebener Pfad wurde als ein einziger Merkmalsname
behandelt. In der korrigierten Konfiguration werden nach der Flexion
nur Partikelformen und die eigens markierten Formen von Korrelaten
geprüft. Die Richtung der Selektion ist wesentlich. Ein Vorkommen von
*daran* setzt kein bestimmtes Verb voraus. Ein Verb mit einem obligatorischen
Korrelat setzt aber eine kompatible Form voraus. Die Vorprüfung entscheidet
weder über die Position noch über die Bindung dieses Ausdrucks.
Die bloße Forderung nach einem beliebigen PP- oder Verbkomplement
löst keine solche Prüfung aus. Die Konstruktion kann die benötigte
Kategorie selbst erzeugen. `tests/chart_dependencies.py` kontrolliert
die Aktivierung im Lexikon und die Akzeptanz ganzer Sätze getrennt.

#### Wegakkusativ und Ziel

*Er geht ihn* kann bei passendem Kontext auf den zuvor genannten
Weg verweisen. Für diese Lesart muss der Endpunkt eines zusätzlich
angegebenen Ziels räumlich interpretierbar sein. Ein kleines,
lexikalisch markiertes Inventar von Bezeichnungen für Empfindungen,
mentale Zustände und das Nervensystem schließt diese Interpretation
im normalen Gebrauch aus. So bleiben *Er geht ihn auf den Berg* und
*Sie drückt auf den Nerv* möglich. *Er geht ihm auf die Nerven*
hat einen Dativ und eine ausgewählte PP. Bei dieser Lesart gilt die
Beschränkung für den Wegakkusativ nicht. Das Merkmal betrifft weder
das allgemeine Genus und den Kasus eines Pronomens noch sämtliche
PPs mit *auf*. Spezielle räumliche Metaphern oder Erzählwelten mit
einer Reise durch den Körper können die Auswahlbeschränkung verletzen.

### Erneute Messung nach den Korrekturen

Unter denselben Bedingungen wurden 2.149 von 5.000 Zeilen analysiert
(42,98 %). Bis zur Hälfte fehlen 351 Treffer. Gegenüber 42,54 %
kamen 24 Treffer hinzu und zwei fielen weg. Gegenüber dem älteren
Höchststand von 42,76 % beträgt der Nettogewinn elf Treffer.
Eine Trefferquote misst die Existenz einer vollständigen Ableitung.
Sie bewertet weder die beste Lesart noch die Korrektheit aller Lesarten.

| Vorher | jetzt Treffer | ohne Ableitung | lexikalische Lücke | Limit |
|---|---:|---:|---:|---:|
| Treffer | 2.125 | 1 | 0 | 1 |
| Ohne Ableitung | 8 | 2.122 | 19 | 1 |
| Lexikalische Lücke | 0 | 0 | 429 | 0 |
| Limit | 16 | 17 | 1 | 260 |

Bei 20 Zeilen meldet ACE zusätzlich eine Lücke nach der Reduktion des
lexikalischen Charts. Alle 20 waren zuvor erfolglos. Der Fehlerzeitpunkt
allein beweist keinen fehlenden Wörterbucheintrag. Die beiden
verlorenen Treffer wurden separat geprüft. Bei ID 85473 ist der
Speicher ausgeschöpft. Bei ID 25268 hatte die frühere erste Ableitung
die Formen *überzeugt* und *hofft* als Imperative koordiniert.
Die beabsichtigte deklarative Analyse mit prädikativem Partizip und
geteiltem Subjekt steht noch aus.

Vor der Messung bestanden 3.784 Prüfungen aus 32 ausgewählten
Grammatikmodulen, die Kontrollen der Satzwurzeln und 105 Prüfungen
zur Zahl der Lesarten. Die Explorer-Prüfungen umfassen 225 Lesarten
aus 148 Eingaben. Positive und negative Kontrollen können Fehler
aufdecken, aber keine allgemeine Freiheit von Übergenerierung
nachweisen. Die Prüfhälfte der Nachrichtendaten wurde nicht verwendet.

Alle 24 neu analysierten Zeilen lieferten auch bei der separaten
Nachprüfung eine Ableitung. Von den acht zuvor regulär erfolglosen
Zeilen enthielten drei in der ersten Ableitung die Koordination
vollständiger V2-Sätze, drei die ergänzten Korrelatrahmen und zwei
eine Nummernangabe. Weitere 16 Gewinne kamen aus der Gruppe der
Ressourcenabbrüche. Einzelne dieser Ableitungen nutzen ebenfalls
neue Regeln. Der Vergleich trennt daher keine kausalen Effekte der
einzelnen Änderungen.

### Prädikate mit einem gemeinsamen Subjekt

Die Unterscheidung zwischen einer offenen und einer abgearbeiteten
Valenz lässt sich auf *Er hat geschlafen und will gehen* übertragen.
Die Nominativlücke gehört zur nichtlokalen Abhängigkeit. In beiden
Konjunkten hat das finite Verb jeweils seinen eigenen Verbalkomplex
gebildet. Ein Perfekt auf der linken Seite verlangt also kein Perfekt
auf der rechten Seite. Das entspricht der Trennung zwischen lokaler
Selektion und weitergereichten Abhängigkeiten in der GG.

Der frühere Nicht-V2-Zweig zerfällt hier in zwei Fälle. Bei
`sgf-lee-` bleibt die volle Kategorieidentität erhalten. Bei
`sgf-lee+` verlangt `coord-comp-fin-subject` zwei finite initiale
Köpfe mit leeren SUBJ, SUBCAT, VCOMP und UCOMPS. Die Koordination
teilt weiterhin die nichtlokalen Anforderungen und den Satzmodus.
Der Subjektausdruck muss zu beiden finiten Formen passen. In
*Er sagt, dass sie kommt, und will gehen* schließt das zweite Komma
den eingeschobenen Nebensatz ab. Der Test mit fehlendem Komma hat
bewusst ein zweites Prädikat in Erststellung. Bei *… dass sie kommt
und gehen will* kann die Koordination im Nebensatz liegen. Siehe
[amtliches Regelwerk zur Kommasetzung](https://grammis.ids-mannheim.de/rechtschreibung/6204).
Die Tests in `tests/shared_predicates.py` verfolgen auch die Referenten
bei zwei verschiedenen nachgestellten Ergänzungen.

### Wer erscheint wie und wer ist wovon überzeugt?

Die reflexiven Lesarten von [geben](https://www.duden.de/rechtschreibung/geben)
und [zeigen](https://www.duden.de/rechtschreibung/zeigen) beschreiben,
wie jemand auftritt. Das unterscheidet sie vom subjektiven Befinden
bei *sich fühlen*. Die GG analysiert die Eigenschaft jeweils als
prädikative Ergänzung. Der Träger entspricht dem Subjekt. Ein
Skopusargument verweist über qeq auf das Prädikat der Eigenschaft.
Die frühere Gleichsetzung beider Handles machte diese Bedingung bei
reflexiven Prädikaten inhaltsleer.

Der Inhalt der Überzeugung gehört zum Adjektiv. Bei *Er gibt sich
überzeugt, dass sie kommt* erhält *überzeugt* seinen zweiten Wert aus
dem LTOP des Nebensatzes. Ein freier Folgesatz braucht weiterhin einen
passenden Auslöser, etwa *so* in *Sie ist so froh, dass sie tanzt*.
Bei *Ich bin mir nicht sicher, wann Paul kommt* verlangt das Adjektiv
im reflexiven Rahmen einen Dativ mit passender Person und passendem
Numerus. Den Fragemodus trägt das eingebettete Ereignis. Die Matrix
bleibt eine Aussage. `tests/adjective_contents.py` prüft die Rollen
und die Unterscheidung der Satzmodi am Ereignisindex.

### Beteiligte am Zustand

[Gehrke, Passive states, Abschnitt 1.4](https://www.beritgehrke.com/uploads/1/0/6/4/106403025/gehrke_passivestates_oup.pdf)
unterscheidet den Bezug einer *von*-Phrase auf einen konkreten Zustand
vom Bezug auf einen Ereignistyp. Unsere Umsetzung ist eine eigene,
engere Arbeitshypothese. Bei fortbestehenden räumlichen Beziehungen
und bestimmten psychischen Zuständen kann die Präpositionalgruppe
den anderen Beteiligten der Relation ausdrücken. In *Das Haus ist von
einem Garten umgeben* ist der Garten Teil der beschriebenen Situation.
In *Er fühlt sich von dem Mann bedroht* ist der Mann Quelle der
Bedrohung. Die GG verknüpft ihn mit ARG1 von *bedrohen*. ARG2 fällt
mit dem Wahrnehmenden zusammen.

`state-participant-lrule` verlangt ein persönliches Passiv, eine
obligatorische *von*-Phrase mit Dativ und ein statives Ergebnis.
Die Instanzen wählen einzelne transitive Prädikate aus. Damit wird
weder jedes transitive Verb freigeschaltet noch jede *von*-Phrase
zwangsläufig zum Argument. Freie Lesarten bleiben bestehen. Das
Vorgangspassiv hat eine eigene Regel. Die transitive Verwendung von
*beeindrucken* und *faszinieren* benötigt einen strukturellen Akkusativ,
damit das betroffene Objekt in beiden Passiven Subjekt werden kann.
`tests/state_participants.py` trennt die Konstruktionen anhand der
Ableitungen und ihrer semantischen Rollen.

Eine weitere Einschränkung betrifft den freien prädikativen Gebrauch
von Streckenpartizipien. Das Zurücklegen eines Weges liefert für sich
allein keinen begleitenden Zustand des Weges. Die Regel für solche
freien Partizipien schließt diesen Valenzrahmen aus. Das gewöhnliche
Passiv in *Der Weg wird gegangen* bleibt verfügbar.

Bei *Es ist unsicher, ob er schläft* sind zwei Lesarten zu trennen.
Das Vorfeld kann ein Korrelat enthalten. Dann ist die Frage selbst
das Subjekt der Prädikation und belegt ARG1. Im Kontext *Das Kind
zögert* kann *es* auch das Kind wiederaufnehmen. Dann ist das Kind
Träger der Unsicherheit und die Frage steht in ARG2. Die frühere
Prüfung in `tests/question_arguments.py` verlangte ausschließlich
ARG1. Sie fordert jetzt genau eine Ableitung je Konstruktion, die
richtige Art des Pronomens, den richtigen Bezug und Fragemodus beim
eingebetteten Verb. Die Prüfung der vorangestellten Subjektfrage
bleibt unverändert.

### Grad, Menge und Zeit

Die Verteilung im Vorfeld und nach Präpositionen liefert eine Probe
für den Bezugsbereich. *Immer mehr Kinder* kann als Ganzes vor dem
finiten Verb und im Komplement von *mit* stehen. In *Er sieht immer
mehr Kinder* kann sich *immer* dagegen auch auf das Sehen beziehen.
Die vorhandene Verbadjunktion entscheidet zwischen diesen Möglichkeiten
allein durch die Wortstellung nicht zuverlässig.

Das [IDS zu Intensitätspartikeln](https://grammis.ids-mannheim.de/kontrastive-grammatik/3948)
beschreibt die unterschiedliche Verträglichkeit mit Steigerungsstufen.
Unsere Modellierung überträgt diese Unterscheidung auf Mengenvergleiche.
Sie prüft die Quantorenrelation der gesamten unmodifizierten NP und
deren referenziellen Index. Die MRS drückt eine Veränderung oder den
Umfang eines Unterschieds mit einem zusätzlichen Gradprädikat aus.
Es teilt Index und Label mit der nominalen Restriktion. Die Richtung
steckt in *mehr* oder *weniger*. Das bisher abweichende *weniger* vor
einem Stoffnamen erhält dazu denselben Quantor wie vor einem Plural.
Die Darstellung kodiert keine explizite mathematische Zeitreihe. Bei
*mehr als die Hälfte der Kinder* betrifft die Grenze die Fraktion. Die
definite Quantifizierung grenzt diese Regel gegen *mehr als ein Drittel*
ab. Ein Treffer durch die formal mögliche Pluralaufforderung bei
synkretischem *kommt* genügt für diesen Test nicht.

Die [Genitivregel nach Gallmann](https://gallmann.uni-jena.de/Wort/Wort_NP_Genitiv.pdf)
motiviert eine zusätzliche Bedingung. Ein unveränderlicher
Mengendeterminierer allein liefert keinen sichtbaren Genitiv. Bei der
Genitivlesart verlangt die GG daher eine modifizierte nominale
Projektion. Das ist eine notwendige Näherung. Die volle Sichtbarkeit
jeder möglichen Endung wird damit noch nicht überprüft. *Weniger*
kann daneben das flektierte Genitivattribut zu *wenig* sein. Diese
Ableitung in *die Eltern weniger Kinder* bleibt möglich.

Die Nachstellung von *hier* ändert den linken Rand einer Zeitangabe
nicht. Die Regel für nominale Ortsangaben reicht deshalb das vorhandene
Merkmal für den Beginn einer Dauer weiter. Damit lässt sich ein
Kasusfehler in *seit zwei Tage hier* nicht durch die Aufteilung in
eine Uhrzeit und eine Dauer verdecken. In `tests/scalar_nouns.py` wird
der substantivische Wortanfang für die Testeingabe großgeschrieben,
auch wenn der interne Nachschlageschlüssel wie bei *Schwung* klein
beginnt. Die Kleinschreibung hat eine eigene Negativprobe in
`tests/comparative_amounts.py`.

#### Umfang der Prüfungen vor der nächsten Korpusmessung

Der Arbeitsstand mit gemeinsamer Subjektlücke, Adjektivvalenz und
Zustandspassiv bestand 4.251 Fälle aus 37 ausgewählten Modulen nach
erneuter Prüfung des Moduls für eingebettete Fragen. Nach den
Änderungen zu Mengen, Genitiv und Zeitangaben bestanden 1.109 Fälle
aus 14 ausgewählten Modulen und die Explorer-Prüfungen für 229 Lesarten
aus 150 Eingaben. Die Mengen überschneiden sich. Eine neue Messung
auf den 5.000 Nachrichtensätzen steht für diese Änderungen noch aus.

### Bezug auf eine Aussage

Der [Überblick des IDS über Relativsätze](https://grammis.ids-mannheim.de/terminologie/611)
unterscheidet den nominalen Bezug vom Bezug auf den ganzen Satz.
Das ergibt ein Minimalpaar für die GG. In *Das ist das Buch, worüber
wir reden* steht das Buch zur Diskussion. In *Er schläft, worüber ich
mich freue* ist das Schlafen der Anlass zur Freude. Die Präposition
bleibt in beiden Fällen vom eingebetteten Verb ausgewählt. Die
Analyse der lokalen Lücke folgt dem Prinzip der Fernabhängigkeit
bei [Müller](https://hpsg.hu-berlin.de/~stefan/PS/hpsg-lehrbuch.2.pdf#page=98).

Die GG verwendet dafür dieselbe gesättigte pronominale PP und
dieselbe Relativsatzregel. Ein eigener Konstruktionstyp bindet den
Zusatz an eine vollständige V2-Aussage mit sichtbarem Komma und
Satzschluss am rechten Rand. Er führt einen Sachverhaltsreferenten
mit eigener Quantifizierung ein. `clausal_antecedent_rel` verbindet
diesen mit dem Ereignis der Aussage. `continuation_rel` verbindet das
Ereignis mit dem Handle des Zusatzes. So kann der Referent im Zusatz
die Stelle eines nominalen Arguments besetzen. Das Modell legt die
Skopusverhältnisse bei Negation und Fokus nicht vollständig fest.

Ein d-Pronomen erhält diese Lizenz nicht. Die [kausalen W-Formen](https://grammis.ids-mannheim.de/systematische-grammatik/2093)
sind weiter differenziert. Bei *der Grund, warum er geht* liefert das
Nomen den Bezug. *Weshalb* und *weswegen* können darüber hinaus eine
Folge der vorherigen Aussage einleiten. Bei *wissen*, *verstehen*
und *fragen* hat die Lesart mit implizitem Inhalt eine besondere
Beschränkung. Sie darf nicht allein mit dem folgenden Relativsatz
die Analyse als eingebettete Frage verdoppeln. Bei *Er weiß es,
was mich freut* ist der Inhalt bereits vertreten. Diese Entscheidung
ist eine konservative Annäherung bei Sätzen ohne Prosodie und kann
bei einer deutlichen Sprechpause auch eine beabsichtigte Lesart
ausblenden. Die Tests in `tests/continuative_relatives.py` prüfen
unter anderem die Referenten, die gewählte Präposition und den
Unterschied zwischen nominalem und satzförmigem Bezug.

### Teilmenge und Vergleichsgrenze

Bei *immer mehr der Kinder* bezeichnet das Subjekt eine Teilmenge.
Das [IDS zur Bedeutung erweiterter Nominalphrasen](https://grammis.ids-mannheim.de/systematische-grammatik/2932)
beschreibt den partitiven Genitiv. Die GG behandelt die bestimmte
Genitivgruppe und *von* mit Dativ als zwei Realisierungen der
Bezugsmenge für vergleichendes *mehr* und *weniger*. Sie trennt
den Index der Teilmenge vom Index der Bezugsmenge und verknüpft
beide durch `member_of_rel`. Der erste Index trägt die Anzahlangabe
und steht als Argument des Verbs oder einer übergeordneten
Präposition zur Verfügung. Die Bezugsmenge hat hier Plural.
Stoffmengen wie *mehr vom Wasser* verlangen eine andere Analyse.

In *mehr als jeder zweite Mann* quantifiziert *jeder* über eine
ordinal gegliederte Gruppe. Die Vergleichsgrenze setzt diese
Kombination voraus. Ordinal und Quantor müssen zum selben Index
gehören. Die Grenze teilt das Label mit dem Ordinal. Kasus und
Kongruenz bleiben erhalten. Der Unterschied ist an *Er hilft mehr
als jedem zweiten Mann* und *Er hilft mehr als jeder zweite Mann*
prüfbar. Die zweite Äußerung erlaubt den Vergleich mit einem
anderen Helfer. Die MRS repräsentiert die Komponenten der Grenze,
ohne einen Zahlenwert für den Anteil auszurechnen.
`tests/comparative_groups.py` prüft beide Lesarten sowie unter
anderem Kasus, Numerus und die Bindung der Gradangabe.

### Offene Fragen im Verbzweitsatz

Ein nicht interrogatives Vorfeld ist mit einer Ergänzungsfrage
vereinbar. *Er schläft wann?* kann zum Beispiel eine Rückfrage sein.
Zur Rolle der Prosodie bei deutschen Rückfragen
siehe [Repp und Rosin](https://idsl1.phil-fak.uni-koeln.de/sites/IDSLI/dozentenseiten/Repp/ReppRosin2015_Interspeech_Echo_final.pdf).
Die GG unterscheidet hier nur die grammatische Frage und die Aussage.
Ob der Sprecher eine Wiederholung erbittet oder etwas Neues erfahren
möchte, bleibt eine Frage des Kontexts.

Bei der Einleitung einer Lücke für das Vorfeld gibt der Kopf seine
Liste offener W-Ausdrücke (`QUE`) weiter. Die Lücke selbst steht auf
`SLASH`. Diese Trennung ist bei *Er ist wo gewesen?* entscheidend.
*Wo* ist bereits Teil des Verbalkomplexes, wenn die Subjektlücke
eingeführt wird. Bei *Er schläft wann?* kommt der Modifikator später
hinzu. In beiden Fällen muss die Liste im Moment der Vorfeldbesetzung
vollständig sein. Die normale Regel schließt eine leere Liste ab.
Die zweite Regel verlangt mindestens einen offenen W-Ausdruck und
den Satzmodus Frage. Dadurch bleiben Entscheidungsfragen mit
unmarkiertem Vorfeld auf dem bisherigen Ableitungsweg.

`tests/insitu_questions.py` kontrolliert die Satzmodi, Mehrfachfragen
und eingebettete Fragen einschließlich *ob*. Bei *Er hat wen gesehen*
und *Er hat was gesehen* bleibt die indefinite Verwendung möglich.
Eine Fragewortanalyse ist für diese Lesart unpassend. Bei *wo*
kontrolliert die Testsuite die Abwesenheit einer Fragewortanalyse mit
Punkt, ohne die Verfügbarkeit aller regionalen Indefinita zu fordern.

#### Gegenproben vor der gemeinsamen Messung

Der Arbeitsstand nach den Änderungen an Prädikaten, Mengen,
Relativsätzen und Rückfragen bestand 4.544 Fälle aus 45 ausgewählten
Modulen. Darunter waren 52 Fälle zu weiterführenden Relativsätzen
und ihren Alternativen, 57 zu Teilmengen und Anteilen sowie 50 zu
Fragen und Indefinita. Die 200 vorab kombinierten Kontraste in
`tests/transfer_contrasts.py` sind in der Gesamtsumme enthalten.
Die Summe zählt Testfälle. Einzelne Beispielsätze kommen in mehr als
einem Modul vor. Hinzu kommen die Kontrollen für Satzstartsymbole,
105 Kontrollen zu den Lesarten und die zweisprachige Explorer-Prüfung
von 238 Lesarten für 157 Eingaben. Ein bestandener Test auf Existenz
einer passenden Lesart bewertet die übrigen Analysen nicht automatisch.

### Gemeinsame Messung und Analyse der Verluste

Das Ergebnis für die beiden Arbeitsphasen zusammen beträgt 2.144
von 5.000 vollständigen Ableitungen (42,88 %). Die Differenz gegenüber
2.149 beträgt −0,10 Prozentpunkte. Bei unverändert 449 lexikalisch
blockierten Zeilen kommen neun Treffer hinzu, während 14 wegfallen.
Vier der Verluste sind Ressourcenabbrüche. Die übrigen zehn wurden
mit dem früheren und einem dazwischenliegenden Stand nachgeprüft.

| Vorher | jetzt Treffer | ohne Ableitung | lexikalische Lücke | Limit |
|---|---:|---:|---:|---:|
| Treffer | 2.135 | 10 | 0 | 4 |
| Ohne Ableitung | 9 | 2.127 | 0 | 4 |
| Lexikalische Lücke | 0 | 0 | 449 | 0 |
| Limit | 0 | 2 | 0 | 260 |

Der Zwischenstand nach den Änderungen an Prädikaten und Mengen
verlor schon sechs dieser zehn Zeilen. In der früheren ersten
Ableitung hatten alle sechs eine Koordination finiter Prädikate
unter einem Relativ- oder Frageausdruck. Die vier weiteren Verluste
zeigen in der früheren ersten Ableitung unter anderem *warum* als
freies Fragewort ohne Fragesatz (74789), *welche Partei* in einer
asyndetischen Koordination (50448) und eine Gradlesart von *wie*
bei einer eingeschobenen Quellenangabe (24880). Die Zeile 27832
hat mehrere W-Ausdrücke und einen Redebegleitsatz. Ein Wegfall
dieser Ableitungen entscheidet nicht, ob der Text eine andere
zulässige Analyse haben sollte.

### Gemeinsame Subjektlücke im Verbletztsatz

Die erste Fassung der Regel für ein gemeinsam realisiertes Subjekt
setzte die Verberststellung beider Prädikate voraus. Das war für
*Er hat geschlafen und will gehen* zutreffend, im Relativsatz *der
geschlafen hat und gehen will* aber zu eng. Die einzige andere
Möglichkeit der Koordination verlangte bereits ein leeres
`SGF.LEE`. Damit ging genau die Kombination zweier Prädikate mit
derselben noch offenen Subjektabhängigkeit im Verbletztsatz verloren.

Der gemeinsame Obertyp `shared-subject-coordination` verlangt
geschlossene lokale Valenzlisten und eine Subjektlücke. Zwei
Untertypen sichern die gleiche Verbstellung. Im ersten Fall steht
das finite Verb jeweils links, im zweiten rechts. Der relative,
interrogative oder topikalisierte Ausdruck wird erst außerhalb der
Koordination eingesetzt. Eine eigene Realisierung beider Subjekte
bleibt über die gewöhnliche Satzkoordination möglich. Der Fall der
Objektlücke in *den sie sieht und er kennt* bleibt davon getrennt.

Eine zweite Unterscheidung betrifft den Unterschied zwischen
Nominativ und der grammatischen Funktion im jeweiligen Lexikoneintrag.
Bei *was ihn ärgert und sie freut* steht das Fragepronomen nur einmal.
Die GG klassifiziert *ärgern* hier als nicht ergativ und *freuen*
als ergativ. Eine Identifikation der gesamten lokalen Information
würde `gf-subj` mit `gf-obj` gleichsetzen. Der schon vorhandene
Typ `cc-nom-atb` teilt deshalb die nominalen Eigenschaften, die
Kongruenz und die Interpretation bei getrennten Funktionen. Er ist
nun auch unter einem Frage- oder Relativausdruck verfügbar. Die
beiden spezielleren Regeln verlangen explizit entgegengesetzte
Funktionen. Bei gleicher Funktion genügt weiterhin die gewöhnliche
Koordination. Siehe auch die [Analyse der Koordination in der GG](coord-series.md).
Die Zuordnung der beiden Verben beschreibt die Lexikoneinträge der
GG und ist keine Behauptung über die einzig mögliche Klassifikation
deutscher psychologischer Verben.

### Messung nach der Korrektur der gemeinsamen Subjektlücke

Bei unveränderten Bedingungen erreichte die GG 2.148 von 5.000
Entwicklungszeilen (42,96 %). Bis 2.500 fehlen 352. Die sechs bei
der Diagnose identifizierten Zeilen (60398, 96110, 25821, 34682,
94210, 50610) haben wieder vollständige Analysen. Alle sechs
enthalten in der separat geprüften ersten Ableitung die neue Regel
`coord-comp-final-subject`. Die Zeilen 99897 und 57450 wechseln von
Treffer zu Ressourcenlimit. Acht vorher regulär erfolglose Zeilen
erreichen ebenfalls ein Limit. Gegenüber dem Zwischenstand mit
2.144 Treffern ergibt das netto vier zusätzliche Treffer.

Der Vergleich mit dem früheren Höchststand von 2.149 lautet wie folgt.

| Vorher | jetzt Treffer | ohne Ableitung | lexikalische Lücke | Limit |
|---|---:|---:|---:|---:|
| Treffer | 2.139 | 3 | 0 | 7 |
| Ohne Ableitung | 9 | 2.122 | 0 | 9 |
| Lexikalische Lücke | 0 | 0 | 449 | 0 |
| Limit | 0 | 0 | 0 | 262 |

Wegen der zusätzlichen Abbrüche und der drei verbliebenen regulären
Verluste ergibt sich kein Fortschritt gegenüber diesem Höchststand.
Selbst wenn alle 278 Abbrüche zu vollständigen Treffern würden, wären
erst 48,52 % erreicht. Es fehlen dann immer noch 74 Treffer aus der
Gruppe der grammatischen oder lexikalischen Fehlschläge.

Nach der Korrektur bestanden 1.074 gezielte Fälle aus zehn Modulen,
darunter 70 Fälle in `tests/shared_predicates.py`, 105 zusätzliche
Kontrollen der Lesarten sowie 238 Explorer-Lesarten für 157 Eingaben.
Für 2.570 aktive Regeln wurden die Erklärungen in beiden Sprachen
geprüft. Die 4.544 Prüfungen des vorherigen Arbeitsstands wurden
nach dieser Korrektur nicht alle wiederholt.

## Zeitspannen, Teilmengen und Speicherbedarf

Für diesen Schritt standen die syntaktischen Kontraste vor der Auswertung
des Entwicklungsausschnitts fest. Änderungen an ACE und an der GG haben
getrennte Kontrollen. Als Treffer zählt wie bisher eine vollständige
Ableitung unter einer der drei Satzwurzeln bei strikter Interpunktion.

### Ein Zeitintervall in drei Funktionen

Das IDS beschreibt sowohl die Erweiterung eines Tagesadverbs durch
ein Substantiv als auch die Verwendung nachgestellter Adverbphrasen
als nominale Attribute ([Adverbphrase](https://grammis.ids-mannheim.de/progr%40mm/90115)).
Die konkrete Typisierung und die semantischen Beschränkungen sind
Arbeitsannahmen der GG.

„Gestern Abend kam er“, „die Sitzung gestern Abend“ und „seit gestern
Abend“ enthalten dieselbe innere Beziehung. Der Tag schränkt die
Tageszeit ein. Beide Prädikate teilen sich das Label, und das Argument
des Tagesadverbs ist der Index der Tageszeit. Der neue Typ
`deictic-day-part-base` erfasst die gemeinsame innere Struktur einschliesslich
Singular und zusammenhängender Schreibung ohne internes Satzzeichen.

Die bisherige adverbiale Konstruktion bindet das Intervall an das Ereignis.
Für die anderen Verwendungen projiziert `day-interval` den durch genau
einen Existenzquantor gebundenen Zeitindex. `n-interval` bindet ihn an
ein temporal interpretierbares Nomen und übernimmt dessen Valenz und
Kongruenz. Bei einer Präposition ist er unmittelbar deren zweites Argument.
Der Typ ist keine frei als Subjekt oder Objekt verwendbare NP. „Die
Situation heute“ erhält eine zeitliche Interpretation über die
Sortierung des Substantivs als Situation. Die Erweiterung lokaler
Angaben umfasst deiktisches „da“ und räumliche Geltungsbereiche wie
„hierzulande“ und „weltweit“. Ihre adverbialen Verwendungen bleiben separat.

Ein Negativtest deckte einen Umweg über eine lose Apposition auf.
Die Zerlegung „[das Spiel heute] [Abend gestern]“ umging die
Reihenfolgebeschränkung für Zeitangaben. Hat die zweite,
artikellose Einheit bereits eine nachgestellte Orts- oder Zeitangabe,
braucht sie in dieser Konstruktion eine sichtbare Kommagrenze.
Der Kontrast „Die Kinder da oben spielen“ bleibt zulässig.
Die Kopula mit komplexer Tageszeit („Das Treffen war gestern Abend“)
ist durch diese beiden neuen Verwendungen noch nicht abgedeckt.

### Gruppe und Teilmenge

Ein Zusatz kann im Inneren eines Satzes oder als Nachtrag stehen.
Grundlage für die sichtbaren Grenzen sind die
[Regeln zu Zusätzen](https://grammis.ids-mannheim.de/rechtschreibung/6202).
Eine Gleichsetzung beider nominaler Referenten wäre für „drei Männer,
darunter ein Arzt“ falsch. Die GG unterscheidet die Referenten
und setzt `member_of_rel(ARG1 Mitglied, ARG2 Gruppe)`. Das Verb
behält die Gruppe als Argument. Die zweite NP kann selbst pluralisch
sein. Die Relation umfasst hier auch eine Teilgruppe. Sie erzwingt
keine arithmetische Prüfung der Mengen und keine Weltwissensprüfung.

Bei „darunter“ kommen sowohl die Fortsetzung im Kasus der Gruppe
als auch ein selbständiger Nominativ mit elliptischer Interpretation
in Betracht ([Bopp 2020](https://blog.leo.org/2020/08/13/welcher-fall-steht-nach-darunter/)).
Die GG bildet die Formmöglichkeiten durch das Kasusgitter ab. Im
Dativ umfasst die zulässige Menge Nominativ und Dativ. Im Nominativ
fällt die Alternative zusammen. Diese Implementierung unterscheidet
keine zwei Herleitungen allein aufgrund einer synkretischen Form.
„Zum Beispiel“ und „etwa“ verlangen hier den Anschlusskasus, „unter
ihnen“ erhält die nominativische Analyse. Integriertes „wie etwa“
und „wie zum Beispiel“ verwenden die nominale Vergleichsvalenz mit
einem eigenen Beispielprädikat. Ein entfernter Nachtrag ist zunächst
auf ein pluralisches Subjekt im Vorfeld eines gesättigten Aussagesatzes
beschränkt. Diese Einschränkung gilt für die implementierte Suche
nach dem Bezug und ist keine allgemeine Regel des Deutschen.

## Satzrahmen, nominale Argumente und Wortbildung

### Ausgangsmessung vom 31. Dezember

Mit dem zuletzt eingecheckten Stand der GG und dem speichersparenden
ACE ergaben sich 2.224 vollständige Analysen auf den 5.000
Entwicklungszeilen (44,48 %). Zuvor waren es 2.148 (42,96 %).
77 Zeilen wurden neu analysiert, eine frühere Analyse erreichte
das Ressourcenlimit. 71 der neuen Treffer kamen aus der Gruppe
früherer Abbrüche. In der neuen Messung blieben 139 Abbrüche,
449 lexikalische Lücken und 2.188 Zeilen ohne vollständige Ableitung.
Die Bilanz vergleicht zwei Arbeitsstände. Sie isoliert den Effekt
einer einzelnen Parseroptimierung nicht.

Ein diagnostischer Abgleich der 2.125 früheren Nullanalysen mit den
Wortarten einer automatischen Dependenzanalyse ergab bei 687 Zeilen
mindestens eine mögliche Diskrepanz für ein gewöhnliches Nomen.
Das ist eine Suchhilfe. Ortsnamen, fehlerhaft segmentierte Zitate
und abweichende Analysen substantivierter Adjektive liefern ebenfalls
solche Diskrepanzen. Diese 687 Zeilen sind keine Prognose für die
erreichbare Verbesserung.

### Thema, Umstand, Urheber und Nachtrag

Die amtlichen Regeln zu [Doppelpunkt](https://grammis.ids-mannheim.de/rechtschreibung/6207),
[Gedankenstrich](https://grammis.ids-mannheim.de/rechtschreibung/6209)
und [Anführungszeichen](https://grammis.ids-mannheim.de/rechtschreibung/6211)
sind die orthografische Grundlage. Die Rollenverteilung ist eine
Analyse der GG. Ein Ereignis als Überschrift wird durch
`frame_topic_rel` mit dem Ereignis oder der Frage des vollständigen
Satzes verbunden. Bei einer vorangestellten PP bleibt ihr
Modifikationsziel erhalten. Ein räumliches Ziel, das zu einem
Bewegungsverb gehört, kann diese Position nicht allein lizenzieren.
Die Ortszeile einer Meldung und die Benennung eines Sprechers haben
eigene Konstruktionen. Bei einem zitierten Fragesatz bleibt die
Frage erhalten. Bei einem in sich abgeschlossenen Zitat müssen
beide Anführungszeichen zusammenpassen.

Die Typbeschränkung auf ein Ereignis ist eine Näherung. Allgemeine
semantische Sorten können mit dieser Vorgabe unifizieren. Die
Beschränkung auf ein bestimmtes nominales Syntagma oder eine
eigene artikellose Überschriftenkonstruktion verhindert insbesondere,
dass eine isolierte mehrdeutige Pluralform als Meldungskopf genügt.
Bei „und zwar“ ist die linke Aussage schon gesättigt. Der Nachtrag
modifiziert ihr Ereignis. `elaboration_rel` macht die Funktion des
Nachtrags zusätzlich sichtbar. Eine schließende Einschubgrenze lässt
am unmittelbar benachbarten rechten Rand keinen weiteren
öffnenden Gedankenstrich zu.

Bei einer durch „und zwar“ oder durch Gedankenstriche abgesetzten
Zielangabe muss das Ereignis mit einer dynamischen Deutung vereinbar
sein. Die GG verwendet dafür das Zustandsmerkmal des modifizierten
Ereignisses. Bei „Er wirft den Ball, und zwar in den Garten“ bewegt
sich der Ball. Eine Forderung nach einer Bewegung des Subjekts würde
diese Möglichkeit verlieren.

Die Unterscheidung zwischen Ort und Ziel übernimmt zusätzlich
`--DESTINATION`. Die Direktionalpräposition teilt den Wert mit der
räumlichen Sorte des Bezugsnomens und dem Ereignis. Für ausgesuchte
Tätigkeiten wie Lesen, Lernen und Arbeiten sowie für die Kopula und
possessives *haben* ist ein räumliches Ziel ausgeschlossen. Die
lokale Variante von *in*, Zeitangaben wie „bis in die Nacht“ und das
Thema bei *über* bleiben unabhängig. Auch beim Perfekt mit *haben*
entscheidet das Vollverb. Die Beschränkung ist eine Hypothese über
die Grundlesarten. Kreative Resultativkonstruktionen mit einer
zusätzlich eingeführten Bewegung erfordern eine eigene Analyse.

Derselbe Test unterscheidet auch nominale und verbale Anbindung.
Eine Publikation ist als Gegenstand transportierbar. „Er bringt das
Buch in den Garten“ hat darum eine Zielangabe zum Bringen. In „die
Reise in die Stadt“ gehört das Ziel zum nominalen Kopf. Die
Regression prüft die Bindung von `ARG1` in sämtlichen ausgegebenen
Lesarten dieser Beispiele. Für Bezeichnungen von Sendungen und
Briefen bleibt ein Ziel am Nomen möglich.

Eine zeitliche Differenz wie „kurz“ bezieht sich in „kurz vor dem
Spiel“ auf die Präpositionsrelation. Deren erstes Argument bleibt
das Satzereignis. Die Analyse unterscheidet die zeitliche Differenz
von der räumlichen Angabe in „direkt vor dem Haus“. Siehe die
[Kontrollen der Satzrahmen und Zeitangaben](../tests/editorial_frames.py).

### Was ein Verb verlangt

Die [Hamburg Dependency Treebank](https://universaldependencies.org/treebanks/de_hdt/)
liefert im Trainingsanteil Kandidaten für Valenzmuster. Die
[Valenzbeschreibung des IDS](https://grammis.ids-mannheim.de/systematische-grammatik/2871)
motiviert die Trennung von Ergänzungsklassen und deren Realisierung.
Eine Häufigkeit in der Annotation genügt nicht zur Freigabe eines
Rahmens. Beispielsweise führt ein einheitlicher Ersatz durch „den
Mann“ bei einem Dativverb zu einer falschen Fehlerdiagnose.

Die GG unterscheidet einen propositionalen Inhalt, ein nominales
Objekt und die aus dem Kontext erschließbare dritte Rolle. Bei
„sie übermittelt den Brief“ bleibt die Empfängerrolle semantisch
vorhanden. Bei „sie vollzieht die Entscheidung nach“ hat das Verb
ein strukturelles Akkusativobjekt. Partikel, Hilfsverb und Stamm
sind gemeinsam festgelegt. Der Eintrag für „umsetzen“ hatte
versehentlich den Stamm von „fallen“ samt dessen Flexionsklasse.
Die [Verbtests](../tests/nominal_themes.py) prüfen Verbzweitstellung,
Verbletztstellung, Perfekt, ausgewählte Passivformen und
Kasuskontraste. Die [Empfängertests](../tests/recipient_frames.py)
prüfen zusätzlich die Rollenbindung.

Das [Bedeutungsspektrum von *weisen*](https://www.duden.de/rechtschreibung/weisen)
motiviert eine Trennung zwischen Orientierung und dem Verweis einer
Person von einem Ort. Die hier ergänzte Variante mit implizitem
Adressaten selektiert lokal einen Weg oder eine Orientierung, etwa
„den richtigen Weg“ oder „die Richtung“. Die Auswahl der nominalen
Köpfe ist eine konservative Modellentscheidung. Unbeschränkt
transitives *weisen* würde auch „Er weist den Mann“ ohne Ziel als
diese Orientierungslesart zulassen. Die Variante mit realisiertem
Dativ bleibt unabhängig.

Bei „Anzeige erstatten“ und „Einspruch einlegen“ wählt das Verb
den konkreten nominalen Prädikatswert und einen besonderen
Akkusativ. Der Nominalausdruck erhält einen eigenen Index und
Quantor. Die gemeinsame Konstruktion bildet einen Ausschnitt des
[Übergangs zwischen Funktionsverbgefügen und festen Verbindungen](https://grammis.ids-mannheim.de/systematische-grammatik/1544)
ab. Über den genauen Grad der Idiomatisierung entscheidet sie nicht.
Ein Verbaladjektiv mit frei wählbarem Bezugsnomen verlangt beim
Abbau des internen Arguments gewöhnlichen Kasus. Sonst könnte etwa
„der getroffene Mann“ aus „Vorsorge treffen“ abgeleitet werden.
[Kontrastfälle](../tests/support_themes.py) kontrollieren die
Kombination von Verb und Nomen auch über Distanz.

Bei [*erstatten*](https://www.wissen.de/rechtschreibung/erstatten)
stehen die Rückzahlung und die förmliche Mitteilung nebeneinander.
Die GG unterscheidet das erstattete Thema von einem möglichen
Empfänger. Die enge Verbindung „Bericht erstatten“ nimmt auch
einen ausdrücklich genannten Empfänger auf. Bei „Peter hat ihr
Bericht erstattet“ referiert das zweite Argument auf den Bericht
und das dritte auf die Empfängerin.

Für den regulären Objektrahmen schließt `--REMITTABLE` Menschen,
Tiere und die vorhandene Klasse der Vorhaben als erstattetes
Thema aus. Das Merkmal wird über die Konjunkte geteilt. Diese
Einschränkung ist eine Hypothese zu wörtlichen Lesarten und keine
vollständige Klassifikation möglicher Erstattungen. Eine unterspezifizierte
Sorte kann weiter mit dem Objekt unifizieren. Das erhält etwa
„Sie hat ihn erstattet“ mit Bezug auf einen Betrag. Die Grammatik
kennt den vorausgehenden Diskurs nicht.

### Wortfamilien und attributive Formen

Das [geprüfte Inventar](../scripts/nominal_families.tsv) enthält
jetzt 905 Erstgliedformen. Für die 428 Ergänzungen wurden im
getrennten Nachrichtenjahrgang 2022 mindestens acht verschiedene
rechte Lemmata und zehn Belege verlangt. Zur Vorauswahl dienten
auch mindestens zwei im Nomeninventar vorhandene Gesamtbildungen.
Die [Prüfung](../scripts/nominal_families.py) kontrolliert die
Zuordnung des Prädikats, die Zahl der rechten Lemmata und die
Belegzahl. Für die produktive Fuge gelten weiterhin die
[gesonderten Bedingungen](compounds.md).

Bei einer begrenzten Menge konventionalisierter Erstglieder
blockieren sich zwei unmittelbar benachbarte Teilformen. Dadurch
behält „Bildschirmaufnahme“ den Bildschirm als Referenten und
„Schneefallgebiet“ den Schneefall. Die Bestandteile bleiben in
anderen Verbindungen produktiv. Die [Grenztests](../tests/compound_boundaries.py)
prüfen auch jeden Bestandteil separat. Die Entscheidung für eine
konventionelle Einheit kann bewusst spielerische Zerlegungen
ausschließen. Sie ist keine allgemeine Regel zur Wahl der längsten
Zeichenfolge.

Der [Attributbestand](../scripts/news_attributes.txt) wurde aus
unabhängig belegten Flexionsreihen ausgewählt. Die [Prüfung](../scripts/news_attributes.py)
verlangt nach Deduplizierung mindestens zwei Endungen, zwei
verschiedene großgeschriebene Folgewörter und drei Belege.
Die Großschreibung liefert keine Garantie für die Wortart.
Die Stämme wurden deshalb zusätzlich sprachlich ausgewählt.
Die GG setzt die [Adjektivflexion](https://grammis.ids-mannheim.de/progr%40mm/4067)
ein und unterscheidet die [adjektivische Verwendung des Partizips](https://grammis.ids-mannheim.de/progr%40mm/6762)
von der verbalen Valenz. Die Ergänzung erteilt keine pauschale
Lizenz für Steigerung, Kopulagebrauch oder weitere Verbformen.
Die [Attributtests](../tests/attested_attributes.py) prüfen die
Bindung an das Nomen und kontrastierende Flexion.

Die [lexikalische Filterung](../lfr.tdl) prüft bei den
suffixgleichen Wörterbuchköpfen die letzte zusammenhängende
Buchstabenfolge. Die erfassten Endungen haben höchstens drei
Buchstaben. Ein längerer Schlussabschnitt weist bei einem solchen
Kopf auf eine unmarkierte Grenze hin. Der Bindestrich nach „Online“
kann daher „Online-Archiven“ keine Zerlegung in „Archiv“ und das
selbständige Nomen „En“ eröffnen. Die
[Kontraste für nominale Köpfe](../tests/nominal_heads.py) erhalten
die freien Lexeme „En“ und „Ern“.

Die Reihenfolge ist wichtig. Würde die Konstruktion schon beim
Ansetzen des Erstglieds scheitern, könnte ACE „Holzern“ als
unbekannten Namen ausgeben. Erst nach der Konkurrenz mit den
Namenshypothesen entfernt `dict_suffix_collision_lfr` die unzulässige
Analyse. Die [Flexionskontrollen](../tests/news_verbs.py) verlangen
den Umlaut in „mit den Hölzern“. Eine Vorfassung verwendete ein
unterspezifiziertes boolesches Merkmal im Filter und erfasste so
auch reguläre Wörterbuchköpfe. Die explizite Prüfung am
Prädikatsnamen erhält beispielsweise „Panzerkutscher“ und „DVD-Audio“.

Der [Ortstest](../tests/residence.py) trennt Kasus von Homographie.
Für „über den Laden“ liefert das Wörterbuch auch einen Dativ Plural
von *Lade*. Diese Deutung ist inhaltlich ungewöhnlich. Der Test
prüft hier die lokale Präposition, Numerus und nominales Prädikat
in allen ausgegebenen Analysen. Das Paar „über einem Laden“ und
„über einen Laden“ testet die Rektion bei *wohnen* im Singular.

### Messung nach den Kontrasttests am 31. Dezember

Unveränderte Entwicklungsauswahl, alle 5.000 Zeilen mit strikter
Interpunktion und ausschließlich den drei Satzstartsymbolen. Der
vollständige Lauf mit vier Prozessen, 14 Sekunden und je 900 MiB
für Chart und Entpacken dauerte 18 Minuten und 46 Sekunden. Die
lokale ACE-Fassung `ace-lazy` verwendet verzögerte aktive Kanten.
Der neue Wert von 1.500 für `freezer-megabytes` betrifft nur die
Erzeugung des Grammatikabbilds. Dieses belegt rund 1.390 MiB.

| Stand | vollständige Ableitung | keine Ableitung | Wortlücke | Ressourcengrenze | Anteil |
|---|---:|---:|---:|---:|---:|
| Vergleich vom 27. Dezember | 2.148 | 2.125 | 449 | 278 | 42,96 % |
| Ausgangslauf am 31. Dezember | 2.224 | 2.188 | 449 | 139 | 44,48 % |
| Nach den Korrekturen | 2.245 | 2.186 | 425 | 144 | 44,90 % |

Alle 2.148 früheren Treffer waren im letzten Lauf wieder erfolgreich.
Von den 97 neu analysierten Zeilen stammen 71 aus den Abbrüchen,
17 aus den Nullanalysen und neun aus den Wortlücken. Der Wechsel
der Fehlerklasse liefert keine kausale Zuordnung des Gewinns zu einer
bestimmten Änderung. Von den 24 geschlossenen Wortlücken erreichen
13 weiterhin keine vollständige Analyse und zwei eine Ressourcengrenze.

Gegenüber dem Ausgangslauf am selben Tag kamen 23 Treffer hinzu.
Die beiden verlorenen Zeilen 16208 und 76325 erreichten auch beim
einzelnen Nachlauf die RAM-Grenze beim Entpacken. Die Nachläufe
verändern keine Zelle der Tabelle. Bis zu 50 Prozent fehlen 255
Treffer. Auch bei einer hypothetischen Lösung aller 144 Abbrüche
blieben 111 fehlende Analysen.

Für die Wortartdiagnose wurden in einem gesonderten Zwischenversuch
412 erfolglose Zeilen mit vermuteten Gattungsnamen ausgewählt, für
die nur eine Namenshypothese vorlag. In Diagnosekopien traten
gewöhnliche Nomina in ungefähr passender Flexion an ihre Stelle.
18 Kopien erhielten eine Analyse, 392 blieben ohne und zwei
erreichten das Limit. Die Ersatznomina können andere Sorten,
Valenzen und Kasus haben. Die Häufigkeit zeigt daher weder eine
obere noch eine untere Grenze des möglichen lexikalischen Gewinns.

In 42 ausgewählten Regressionstestsuiten bestanden 7.910 Fälle.
Hinzu kamen 1.466 Wortbildungsproben aus 499 Familien. Die
Semantikanzeige wurde mit 254 Lesarten zu 168 Eingaben geprüft.
Das misst die getesteten Kontraste. Die Qualität jeder einzelnen
Nachrichtenanalyse und die Abdeckung auf der zurückgehaltenen
Prüfhälfte bleiben offen.

Ein gesonderter ACE-Versuch vergrößerte die Liste der
Entpackungskontexte geometrisch und ordnete Felder der
Zwischenstrukturen platzsparend an. Von den 144 Abbrüchen im
Schlusslauf erhielt dabei keiner eine Analyse. In diesem Versuch
meldete ACE 137 Speicherabbrüche beim Entpacken und sieben
Zeitüberschreitungen. Bei 40 Kontrollaufrufen mit einer Lesart
sank die Summe der Speicherangaben lediglich von 1.997.276 auf
1.997.142 KiB. Die Änderung wurde daher verworfen.

### Was ein Nomen als Inhalt zulässt

In „Die Frage, ob er kommt, bleibt“ bildet der Fragesatz mit dem Nomen
eine Konstituente. In „Die Frage bleibt, ob er kommt“ trennt das finite
Verb beide Teile. Der Kontrast mit „Die Hoffnung bleibt, dass er kommt“
und „Der Wunsch bleibt, das Buch zu lesen“ motiviert drei unabhängige
Selektionsmerkmale für Aussagen, Fragen und Infinitive. So kann ein
Nomen mehrere Formen zulassen, ohne dass die Grammatik für jede Form
eine neue Lesart des alleinstehenden Nomens anlegt. Die Unterscheidung
von Satzattribut und Satzglied folgt den
[IDS-Beispielen zu Attributsätzen](https://grammis.ids-mannheim.de/systematische-grammatik/1114).
Die lexikalische Reichweite ist eine überprüfbare Hypothese dieser GG.

* Bei direkter Nachbarschaft selektiert ein valenzhaltiges Nomen seinen
  Satz über SUBCAT. Die 72 ergänzten Rahmen verteilen sich auf 37
  Infinitivgruppen, 25 Aussagen und zehn indirekte Fragen. Die
  Flexionsklasse bleibt die des jeweiligen Nomens.
* Im Nachfeld nutzt die Grammatik die bereits für Relativsätze
  vorhandene nichtlokale Abhängigkeit. Die Trennung von Speicherung
  und Bindung orientiert sich an
  [Keller 1995](https://aclanthology.org/E95-1045/). Das Nomen muss noch
  zugänglich sein. Seine Relation trägt das passende positive Merkmal.
  Die Relation `nominal_content_rel` teilt ihr Label mit dem Nomen,
  ARG1 mit dessen Referenten und ARG2 mit dem Label des nachgetragenen
  Inhalts. Für Infinitive wird dieselbe Kommapaarung wie bei einem
  lokalen Argument abgearbeitet. Eine beliebige Pause reicht nicht aus.
* „Die Frage ist, ob er kommt“ spezifiziert den Inhalt bereits über die
  Kopula. Die Analyse orientiert sich am vorhandenen GG-Muster für
  „Der Plan ist, das Haus zu verkaufen“. Sie lässt auch den Satz im
  Vorfeld zu. Zur Unterscheidung von Spezifikation und Gleichsetzung
  siehe [Specification, equation, and agreement in copular sentences](https://www.cambridge.org/core/journals/canadian-journal-of-linguistics-revue-canadienne-de-linguistique/article/abs/specification-equation-and-agreement-in-copular-sentences/823F348685E61CB298952A9749802F66).
  Die grammatische Zuordnung als Satzsubjekt ist eine Entscheidung in
  dieser Implementierung. Sie ist auf singularische Beschreibungen
  begrenzt.

Die [Auszählung](../scripts/nominal_clause_evidence.py) der vier
Trainingsdateien der [UD German HDT](https://github.com/UniversalDependencies/UD_German-HDT/tree/r2.17)
ergibt 2.660 unmittelbar von Nomen abhängige xcomp-Kanten mit *zu*,
1.054 ccomp-Kanten mit *dass* und 189 mit *ob*. Das sind Kanten vor
Deduplizierung. Andere UD-Relationen erscheinen im Bericht getrennt.
Daraus folgt weder ein bestimmter Kontrolltyp noch die Zulässigkeit
einer Extraposition. Die Zuordnung erfolgte von Hand. Die Grammatik
benötigt zur Laufzeit keine Dependenzanalyse.

Die [Kontrollen](../tests/nominal_clauses.py) folgen den Referenten
und Satzlabels. Bei „Die Bereitschaft, das Buch zu lesen, ist wichtig“
muss das Buch allein das Objekt von *lesen* sein. Die bereits mögliche
Lesart als asyndetische Aufzählung ist kein Beleg für diesen Anschluss.
Sie bleibt als konkurrierende Analyse erhalten, weil auch echte
Aufzählungen im Vorfeld einer Infinitivgruppe vorkommen können.

### Die implizite Vergleichssituation

„Er läuft schneller als vor einem Jahr“ vergleicht zwei Situationen.
Die bestehende Analyse von „schneller als gestern“ lässt sich dafür
erweitern. Die Präposition regiert den Kasus ihrer Ergänzung. Die
fertige Angabe modifiziert die durch `comparison_event_rel` eingeführte
Situation. Bei „schneller als erwartet“ steht deren Label stattdessen
im Skopus von *erwarten*. Wer diese Erwartung hatte, bleibt offen.
Der Ansatz ist eine kompakte semantische Rekonstruktion. Er leitet
keinen vollständigen getilgten Satz ab. Zur theoretischen Alternative
mit syntaktischer Ellipse siehe
[Lechner 2001, Reduced and Phrasal Comparatives](https://amor.cms.hu-berlin.de/~h2816i3x/Lehre/2004_HS_Graduierung/Lechner_2001_Comparatives.pdf).

Die rechte Phrase verlangt weiterhin einen realisierten Komparativ
oder eine vergleichende Mengenangabe. Der reduzierte verbale Standard
verlangt ein Partizip mit offenem propositionalem Argument und eine
Lesart, die eine Erwartung, Schätzung oder Zielvorstellung ausdrückt.
Allein der semantische Typ eines mentalen Vorgangs würde zum Beispiel
auch „schneller als vergessen“ zulassen. Die
[Vergleichsproben](../tests/degree_standards.py) prüfen den Skopus,
die gemeinsame Vergleichsgröße, die Rektion und die Abgrenzung zu
Rollenangaben und finiten Vergleichssätzen.

### Schnellere Entwicklungsdurchläufe

[news_contrasts.py](../scripts/news_contrasts.py) verwendet die unveränderte
Reihenfolge der 5.000 Entwicklungssätze und prüft die Satz-IDs und den
Startsymbolmodus des vollständigen Referenzlaufs. Je Kontext wählt es
getrennt frühere Treffer, Nullanalysen und Wortlücken. Eine Zeile kann
mehrere Suchbedingungen erfüllen und wird dann einmal analysiert. Die
Suchbedingungen sind Hinweise auf mögliche Konstruktionen. Über die
tatsächliche Struktur entscheidet die Inspektion der Ableitung. Frühere
Ressourcenabbrüche bleiben der vollständigen Messung vorbehalten.

```sh
python3 scripts/news_contrasts.py "$archive" "$image" "$reference" "$report" \
    names shared comparison content --ace "$ace" --per-status 20
```

Beim Grammatikbau können vier ACE-Prozesse die Kompatibilität von Regeln
parallel prüfen. In einem Vergleich mit demselben Quellstand stimmten
alle 92.172.960 Zellen der zehn Regeltabellen für 3.036 Regeln überein.
Die von ACE vor dem Schreiben des Abbilds gemeldete Zeit fiel von 208
auf 72 Sekunden. Die Systemlast war unterschiedlich. Der Vergleich
belegt die Gleichheit der Tabellen für diesen Stand. Er erlaubt keine
allgemeine Aussage über den Beschleunigungsfaktor oder die Parsezeit.
Auf die Wiederverwendung gespeicherter Filter bei geänderten Typen
verzichten wir, weil eine Typänderung die Vereinbarkeit zweier im
Wortlaut unveränderter Regeln betreffen kann.

Für die Konstruktionstests fasst [focused.py](../tests/focused.py)
die einschlägigen Module der Regression zusammen. Überschneidungen
zwischen den Gruppen werden nur einmal ausgeführt. Beispielsweise prüft
der folgende Aufruf auch die Wechselwirkungen zwischen Zeitangaben
und nachgestellten Inhaltssätzen.

```sh
python3 tests/focused.py "$image" time content comparison shared names \
    --ace "$ace" --workers 2
```

### Der Bezug von Namen und Rechtsformen

Die Unterscheidung zwischen [Eigennamen](https://grammis.ids-mannheim.de/systematische-grammatik/2243)
und der [Apposition](https://grammis.ids-mannheim.de/systematische-grammatik/1676)
motiviert drei getrennte Beiträge. In *dem Unternehmen Peter Müller AG*
trägt *Unternehmen* den Dativ und bestimmt den Artikel. Die an den Namen
angeschlossene Rechtsform *AG* ist selbst feminin. Die beiden Wörter
*Peter Müller* gehören gemeinsam zum Namen. Die
[Regression](../tests/company_labels.py) prüft beide Appositionsrelationen
und den Bezug des Vornamens auf den Familiennamen in der MRS.
Eine bereits benannte Firma darf dabei keinen weiteren Namen aufnehmen.
Die enge Benennung sieht keinen zweiten frei ergänzten Artikel vor.

Bei *dem Konzern Deutsche Bahn* steht die Bezeichnung in ihrer
Nennform, während bei *der Deutschen Bahn* das Adjektiv flektiert.
Die Konstruktion mit einem Gattungsnamen ist auf elf klassifizierende
Substantive und auf Firmennamen mit Rechtsform oder entsprechendem
Lexikoneintrag beschränkt. Für *Deutsches Rotes Kreuz* und
*Vereinigte Arabische Emirate* erzeugt [institution_names.py](../scripts/institution_names.py)
beide Adjektivformen mit derselben Endung. Maßgeblich für die
Schreibung ist die [Regelung zu mehrteiligen Namen](https://grammis.ids-mannheim.de/rechtschreibung/6195).
[fixed_names.py](../scripts/fixed_names.py) prüft bei 39 festen
Namen mindestens drei verschiedene Belegzeilen im Nachrichtenjahrgang
2022. Artikel, Genus, Numerus und Bedeutungsklasse sind redaktionelle
Zuordnungen. Eine Häufigkeit allein liefert keine dieser Angaben.

### Koordination unter einem gemeinsamen Kompositionskopf

Die [Regelung zum Ergänzungsstrich](https://grammis.ids-mannheim.de/rechtschreibung/6213)
motiviert die Verbindung getrennter Wortbestandteile. Die GG verwendet
für *Strom- sowie Wasserverbrauch* dieselbe Konstruktion wie für *und*
und *oder*. Die Konjunktion steuert ihre eigene Relation bei. Das
flektierte Grundwort steuert Kasus und Numerus. Die gebundenen Formen
erhalten keine zusätzliche selbständige Verwendung. *Zell-* und
*Bedienungs-* verweisen auf *Zelle* und *Bedienung*. Die im Lexikon
vorhandene Lesart von *Stand* als Familienname soll bei *Forschungs-
und Erkenntnisstand* keinen zweiten Kompositionskopf liefern.

### Zwischenmessung vor den Namens- und Ankerkorrekturen

Im 5.000er-Lauf vom 31. Dezember mit nominalen Inhaltssätzen und
Vergleichsangaben stieg die Zahl der Ableitungen von 2.245 auf 2.249
(44,98 Prozent). 2.167 Zeilen hatten keine Ableitung, 425 eine Wortlücke
und 159 einen Abbruch. Die Dauer betrug 21 Minuten und 29 Sekunden.
Während des Laufs wurde auch kompiliert. Sechs frühere Treffer liefen an
Ressourcengrenzen. Beim einzelnen Nachlauf gelangen 17093, 26047 und
1095. Bei 96303, 46480 und 88513 meldete ACE ein Speicherlimit. Diese
Nachläufe ändern die Messung nicht.

Alle zehn hinzugekommenen Treffer waren zuvor Nullanalysen. Zwei davon
enthielten eine fehlerhafte Bindung. In der jeweiligen ersten Ableitung
stand ein *wie*-Satz als Frageinhalt eines nominalen Referenten, den
keine nominale Relation einführte. Der Prozentwert beschreibt deshalb
nur die Existenz einer Ableitung im Zwischenstand. Er ist weder eine
Präzisionsmessung noch der Wert des korrigierten Abbilds.

### Ein Inhaltssatz braucht ein tatsächlich eingeführtes Bezugswort

Die Minimalkontraste *Er schläft 2023, ob er kommt* und *Die Frage
bleibt 2023 offen, ob er kommt* isolieren den Mechanismus. Nur im zweiten
Fall gibt es ein Nomen, das einen Frageinhalt zulässt. Beim Übergang
zur Zeitangabe hatte die GG das Ende der Liste möglicher Bezugswörter
offengelassen. Jede der drei Positionen der Bindungsregeln konnte
dadurch einen neuen, semantisch ungebundenen Referenten erhalten.

Zehn Regeln für Kalender-, Uhrzeit- und Maßangaben übernehmen jetzt
die vorhandenen Anker mit ihren Listengrenzen. Bei der Linksversetzung
bringt die nominale Tochter ihren eigenen Anker mit. Der resumptive
Ausdruck führt keinen zusätzlichen ein. Im [Kontrasttest](../tests/nominal_clauses.py)
verlangen wir die Identität von nominalem Index, Label und Bezug auf
den Inhalt. Die [Kompositionsprobe](../tests/shared_compounds.py)
kontrolliert zusätzlich die Verknüpfung beider Erstglieder mit dem
Grundwort. Bei den zehn zuvor neuen Korpustreffer-Zeilen gelangen nach
diesen und den Namensänderungen noch acht Analysen. Von den beiden
fraglichen Fällen blieb einer ohne Analyse, der andere erreichte beim
Entpacken die Speichergrenze. Die vollständige Satzanalyse für diese
beiden Verwendungen von *wie* bleibt offen.

### Messung nach den Namens- und Ankerkorrekturen

Im vollständigen Lauf am 31. Dezember wurden 2.254 von 5.000
Entwicklungssätzen analysiert (45,08 Prozent). 2.163 Zeilen ergaben
keine Analyse, 425 eine lexikalische Lücke und 158 einen
Ressourcenabbruch. Bis 50 Prozent fehlen 246 weitere Treffer.
Der Lauf verwendete noch die bisherige ACE-Version mit verzögertem
Aufbau aktiver Kanten, vier Workern, 14 Sekunden und 900 MiB.

| Vergleichsstand | dort erfolgreich | neu erfolgreich | jetzt ohne Analyse | jetzt am Limit |
|---|---:|---:|---:|---:|
| GG `ea9f579` | 2.245 | 18 | 4 | 5 |
| Zwischenstand vor den Namens- und Ankerkorrekturen | 2.249 | 11 | 4 | 2 |

Die früheren Treffer verdienen eine Prüfung der Ableitungen. Bei
ID 47734 erschien *Novum* als Name in einer engen Apposition zu
*Wildgehege*. Bei 14293 ergänzte die frühere Analyse die unvollständige
Ortsreihe um den Klammerzusatz und behandelte *alle* als Singular.
Bei 19527 ließ sich die problematische Lesart auf *die Hilfsorganisation
SOS Méditerranée* reduzieren. Die frühere Ableitung verwendete *SOS*
als possessiven Determinierer mit `poss_rel`. Die korrekte mehrteilige
Bezeichnung bleibt eine Lücke. Bei 26047 scheiterte die Kombination
einer Koordination zitierter Ausdrücke mit *Lebens- und Arbeitsraum*
auch im separaten Lauf mit 45 Sekunden.

Eine getrennte Diagnose mit der speichersparenden ACE-Fassung,
demselben Grammatikabbild und einem Worker lieferte für drei der fünf
gegenüber `ea9f579` neu abgebrochenen Sätze wieder eine Analyse
(96303, 97430, 88513). 17093 erreichte das Zeitlimit, 46480 das
Speicherlimit. Bei 45 Sekunden gelang auch 17093. Diese Beobachtungen
gehen nicht in die 2.254 Treffer ein. Ein eigener vollständiger Lauf
ist für die Bilanz der optimierten Laufzeitumgebung erforderlich.

### Gemeinsames Grundwort bei Raumnomina

Bei 26047 genügte die Reduktion auf *Er sieht einen Lebens- und
Arbeitsraum*. Die drei koordinierten Zitate waren dafür unerheblich.
Die Beschränkung auf `non_carg_rel` schloss neben Eigennamen auch die
für *Raum* verwendete Relation `enum_nom_rel` aus. Wie bei der
gewöhnlichen Komposition verlangt die Regel jetzt `compound-head-rel`
zusammen mit `reg-nom-rel`. Damit sind die beiden zulässigen Typen
abgedeckt, die Relation `named_ep` bleibt ausgeschlossen.
Die 180 Tests für geteilte Grundwörter, Kompositionsgrenzen und
Nachrichtenkomposita enthalten auch Kasus- und Kongruenzkontraste.
Im Einzellauf ergab 26047 nach 10,06 Sekunden eine Satzanalyse mit
beiden Erstgliedern und einem gemeinsamen Grundwort.

### Vollständiger Entwicklungslauf mit der Speicheroptimierung

Am 31. Dezember von 23:09 bis 23:28 liefen dieselben 5.000 Eingaben in
derselben Reihenfolge mit vier Workern, Satzwurzeln, strikter Interpunktion,
14 Sekunden und 900 MiB je Suchphase. Die einzige Grammatikänderung
seit dem vorigen Lauf betraf das gemeinsame Grundwort. Der Lauf
ergab **2.271 vollständige Analysen (45,42 Prozent)**. Es fehlen 229
weitere Treffer bis zum Ziel.

| Vorher | jetzt analysiert | ohne Analyse | lexikalische Lücke | Abbruch |
|---|---:|---:|---:|---:|
| analysiert | 2.254 | 0 | 0 | 0 |
| ohne Analyse | 1 | 2.162 | 0 | 0 |
| lexikalische Lücke | 0 | 0 | 425 | 0 |
| Abbruch | 16 | 16 | 0 | 126 |

Der einzige Übergang von einer abgeschlossenen erfolglosen Suche
zu einer Analyse ist ID 26047. Die Abbrüche sanken von 158 auf 126
(−20,3 Prozent). Von den verbleibenden 126 meldeten 113 ein
Speicherlimit und 13 ein Zeitlimit. Bei 4.575 Speicherangaben betrug
das Mittel 134.138 KiB, der Höchstwert 924.144 KiB. ACE kontrolliert
das Limit an bestimmten Stellen der Suche. Bis zur nächsten Kontrolle
kann der Satzspeicher den eingestellten Wert etwas überschreiten.
Die Auslastung des Rechners kann insbesondere die Zeitabbrüche verändern.

Gegenüber GG `ea9f579` gab es 30 neue und vier verlorene Treffer.
Die drei beschriebenen fragwürdigen Ableitungen (47734, 14293, 19527)
bleiben ohne Analyse, ID 46480 erreicht weiter das Ressourcenlimit.
Gezählt werden Eingaben mit mindestens einer Ableitung. Ob die Analyse
linguistisch zutrifft, geht aus der Trefferquote allein nicht hervor.

### Gemeinsamer Pluralartikel bei sichtbarer schwacher Flexion

In „Die Lehrer und jungen Frauen kommen“ zeigt *jungen* die schwache
Flexion. Ohne Artikel wäre *junge Frauen* zu erwarten. Die Flexionswahl
ist eine Eigenschaft der Wortgruppe. Vgl. IDS,
[Wortgruppenflexion](https://grammis.ids-mannheim.de/kontrastive-grammatik/3501)
und [Flexion der Adjektive](https://grammis.ids-mannheim.de/progr%40mm/4067).
Auch ein [substantiviertes Adjektiv oder Partizip](https://grammis.ids-mannheim.de/rechtschreibung/6194)
kann diese Abhängigkeit sichtbar machen, etwa in „die Lehrer und Studierenden“.

Unsere Analyse beschränkt die Ergänzung des zweiten Artikels auf *und*,
*oder* und *sowie*. Links muss eine definite Pluralphrase mit Artikel
vorliegen. Rechts verlangt der noch offene Spezifikator eine mit dem
definiten Artikel verträgliche schwache Flexion. Die Konjunkte teilen
den Kasus, behalten aber getrennte Referenten. Die rechte Gruppe muss ein
Attribut oder eine grossgeschriebene Substantivierung enthalten.
Bei „die Frauen und Kinder“ genügt die bisherige Koordination.
Possessiva und längere Reihen bleiben ausserhalb dieser Erweiterung.

Die MRS erhält rechts einen definiten Quantor mit eigener Restriktion und
qeq-Bindung. Der linke Quantor bleibt erhalten. In „Die Fragen der Lehrer
und Studierenden fehlen“ kann *Studierenden* mit *Lehrer* oder mit
*Fragen der Lehrer* koordiniert sein. Der Test prüft den jeweiligen
linken Referenten und verlangt, dass die Genitivanbindung verfügbar bleibt.

### Ergänzungsstrich und Lesart des Grundworts

Die [amtliche Regel zum Ergänzungsstrich](https://grammis.ids-mannheim.de/rechtschreibung/6213)
beschreibt die Schreibung bei eingesparten Wortteilen. Welche Kombinationen
das Lexikon zulässt, ist eine zusätzliche Entscheidung der GG.
Für 14 weitere Erstglieder verzeichnet `scripts/combining_forms.py` insgesamt
44 Zuordnungen zu Grundwortprädikaten. Beide Erstglieder müssen mit der
gewählten Lesart des gemeinsamen Grundworts vereinbar sein. Das ermöglicht
etwa „Elektro- und Hybridautos“, „Start- und Landebahnen“ und „Fern-
und Regionalverkehr“. Die neuen Einträge lizenzieren weder frei stehende
Präfixe noch eine beliebige Neuverbindung wie „Hör- und Landebahnen“.
Die Auswahl ist unvollständig. „In- und Ausland“ bleibt offen.

### Gattungsnamen neben Eigennamen

Bei 59 Schreibungen mit bisherigen Eigennameneinträgen wurde je eine
zählbare Lesart mit Genus und semantischer Klasse ergänzt. Das Paradigma
stammt aus denselben Wörterbuchdaten wie die übrigen geprüften Substantive.
Bei *Hammer* gehört der Plural *Hämmer* zur Werkzeuglesart. Vgl. IDS zur
[Numerusflexion](https://grammis.ids-mannheim.de/progr%40mm/4065).
Die Entscheidung über die Lesart ist redaktionell. Als zusätzliche
Evidenz verlangt der Generator in den Nachrichten von 2022 mindestens
zwei Zeilen mit abweichender Pluralform oder passendem *ein* bzw. *kein*.
Diese Indizien allein könnten auch bei homographen Formen auftreten.
Die Negativtests prüfen daher das neue Prädikat gezielt und lassen
unabhängige Eigennamenlesarten zu.

Für diese drei Änderungen liefen sieben Testgruppen mit insgesamt
693 Eingaben fehlerfrei durch. Die 1.735 Eingaben zu den bestehenden
Substantivparadigmen bestanden ebenfalls. Bei „Die Spiel- und
Dokumentarfilme beginnt“ unterscheidet der Test explizit zwischen einer
möglichen Relativsatzanalyse als Fragment und der unzulässigen
vollständigen Satzaussage mit inkongruentem Verb.

### Messung nach Pluralartikel, gemeinsamen Grundwörtern und Gattungsnamen

Die erste Teilfassung ohne die anschliessenden Änderungen an Familiennamen,
Präpositionen und Genitiven erreichte auf denselben 5.000 Entwicklungssätzen
**2.272 Treffer (45,44 Prozent)**. Es blieben 2.167 erfolglose Suchen,
425 lexikalische Lücken und 136 Abbrüche, davon 102 wegen des Speicherlimits
und 34 wegen des Zeitlimits. Die Vergleichswerte sind 2.271, 2.178, 425 und
126. Wie zuvor galten Satzwurzeln, strikte Interpunktion, vier Worker,
14 Sekunden und 900 MiB. Parallel laufende Entwicklungsarbeiten können
insbesondere das Zeitlimit beeinflussen.

Fünf Eingaben wechselten von einer erfolglosen Suche zu einer Analyse
(29849, 40204, 48335, 18241, 5403). Vier frühere Treffer erreichten ein
Limit. Bei einzeln wiederholter Suche unter denselben Schranken erhielten
66728 und 61548 wieder eine Analyse. 6212 erreichte das Zeitlimit, 86399
das Speicherlimit. Mit 35 Sekunden und 1.150 MiB in einem einzelnen
Prozess wurden auch 6212 und 86399 erkannt. Wiederholungen ändern die
gemeldete Quote nicht.

### Evidenz für beide Teile eines Personennamens

Die Nominalgruppe mit einem Titel und die Zusammensetzung des Namens
sind verschiedene Konstruktionen. Vgl. IDS zu den
[vorangestellten Appositionen](https://grammis.ids-mannheim.de/terminologie/28)
und zur [Flexion erweiterter Nominalphrasen](https://grammis.ids-mannheim.de/kontrastive-grammatik/3643).
Die Diagnose „Peter Gaetz“, „Matt Müller“, „Matt Gaetz“ trennt die beiden
Namenspositionen. In der alten Grammatik waren die ersten beiden
Verbindungen möglich. Beim dritten Beispiel blockierte der Wörterbucheintrag
für *matt* die Kombination eines unabhängig belegten Vornamens mit einer
möglichen Familiennamensform. Die gewöhnliche Adjektivlesart bleibt
bei Kleinschreibung verfügbar.

Die [Erzeugung der Namensbestandteile](../scripts/name_homographs.py)
verwendet die bereits geprüften Vornamenverzeichnisse und den
[Wikidata-Bestand](https://names.toolforge.org/) für Familiennamen.
Ein lexikalischer Personenname, dessen Stichwort bisher in Gross- oder
Kleinbuchstaben gespeichert war, kann jetzt ebenfalls die Vornamenposition
besetzen. *Ina* benötigt damit keinen zusätzlichen gebundenen Eintrag mehr.
23 geprüfte homographe Vornamen dürfen bei unmittelbar folgendem
Namenskandidaten die vorhandene Regel für registrierte Vornamen benutzen.
Ein gewöhnliches Substantiv wie *Tisch* liefert dafür keinen Nachnamen.

Rechts sind 289 weitere ausschliesslich gebundene Familiennamen verfügbar.
Die [Tabelle](../scripts/bound_families.tsv) unterscheidet zwei
Evidenzstufen. In beiden müssen mindestens zwei verschiedene Vornamen
und mindestens zwei verschiedene Zeilen von 2022 belegt sein.
Bei der stärkeren Stufe muss in mindestens einem Drittel der Zeilen mit
dieser grossgeschriebenen Form ein registrierter Vorname davorstehen.
Diese Schwelle ist eine konservative Arbeitshypothese der GG. Sie ist
keine linguistische Konstante. Die Anteilsbedingung gilt auch für die
neu eingestuften Formen aus dem bisherigen Bestand.
Nur diese stärkere Gruppe darf mit einem bloss im Verzeichnis belegten
Vornamen kombiniert werden. Damit funktionieren „Sanna Marin“ und
„Katja Mast“, während „Jodie Buch“ keine Namenslesart erhält.
Keiner der neuen gebundenen Bestandteile kann allein eine NP bilden.

Die Konjunkte in „Matt Gaetz und Sanna Marin schlafen“ bezeichnen
jeweils eine Person. Die Tests kontrollieren für Subjekt, Akkusativ-
und Dativobjekt den Bezug des Verbs auf den Familiennamen und die
Verknüpfung mit dem Vornamen. Auf 57 ausgewählten Meldungen mit
benachbarten grossgeschriebenen Formen wurde ein zusätzlicher Satz
gegenüber der letzten veröffentlichten Fassung analysiert (ID 71369).
Kein bisheriger Treffer entfiel. Die Auswahl bildet keine eigene
Schätzung der Gesamtabdeckung.

### Relationale Präpositionen und die Wahl des Bezugspunkts

Das [Wörterbuch der Präpositionen zu *dank*](https://grammis.ids-mannheim.de/praepositionen/299316)
belegt Genitiv und Dativ mit einer Präferenz für den Genitiv im Plural.
Auch für [*nahe*](https://grammis.ids-mannheim.de/praepositionen/299665) und
[*unweit*](https://grammis.ids-mannheim.de/praepositionen/299691) sind beide
Kasus belegt. Der Dativ nach *unweit* ist selten. Die GG lässt die beiden
Kasus über einen gemeinsamen Typ zu. Sie gewichtet ihre Häufigkeiten
bisher nicht. Bei [*mithilfe*](https://grammis.ids-mannheim.de/praepositionen/299713)
ist die direkte Ergänzung eine Genitiv-NP.

Ein zweiter Valenztyp erfasst die Verbindung mit *von*, etwa bei
[*nördlich*](https://grammis.ids-mannheim.de/praepositionen/299669),
[*innerhalb*](https://grammis.ids-mannheim.de/praepositionen/299651)
und [*ausserhalb*](https://grammis.ids-mannheim.de/praepositionen/299621).
Die alte Analyse von *innerhalb* akzeptierte hier beliebige modifizierende
PPs, sogar „Innerhalb mit dem Mann schläft er“. Die neue Analyse verlangt
eine gesättigte Ergänzung mit der Präpositionsform `von-pform`.
Der innere Kopf regiert den Dativ. „Vom Dorf“ und „von dem Dorf“ liefern
denselben Bezugspunkt. In „das Haus nördlich vom Dorf“ verbindet die
Relation das Haus mit dem Dorf. In „Nördlich vom Dorf schläft er“ ändert
die lexikalische Regel das Modifikationsziel zum Schlafereignis. Die
Valenz, der Bezugspunkt und das Prädikat bleiben erhalten.
Die [Regressionstests](../tests/relational_prepositions.py) prüfen beide
Argumente, den Kasus und den Ausschluss beliebiger Ersatzpräpositionen.

### Was ein Genitivattribut nicht leisten kann

Die [Kasusflexion der Nominalphrase](https://grammis.ids-mannheim.de/kontrastive-grammatik/3612)
und die [Markierung komplexer Eigennamen](https://grammis.ids-mannheim.de/fragen/18)
betreffen unterschiedliche Stellen in der Konstruktion. Daraus leiten wir
zwei Beschränkungen für die GG ab.

* In einer Genitivverbindung stammt `POSS-AFF` der Gesamtgruppe vom
  Kopf. Der nachgestellte Genitiv darf aus „Peter“ kein „Peters“ machen.
  Der bisherige Ausweg über „Peter der Stadt Buch“ entfällt.
* Wortinterne Komposition liefert keine Flexionsendung eines
  Genitivattributs. Bei der artikellosen Pluralanalyse von
  „Schmidt-Müller“ konnte die binäre Komposition bisher eine scheinbar
  erweiterte Gruppe bilden. Für die Genitivregel gilt sie zunächst als
  unmodifiziert. Ein tatsächlich flektiertes Attribut kann die Markierung
  weiterhin liefern.

Die [Gegenproben](../tests/genitive_projection.py) umfassen gestaffelte
Genitive, Namen mit und ohne Artikel, flektierte Zahlwörter, substantivierte
Partizipien und mehrteilige Nachnamen. Die Analyse von ID 77933 hatte
*Stadtzum* als Eigenname angesetzt und dann durch Genitivanbindung eine
fehlende Possessivmarkierung umgangen. Diese Eingabe bleibt nach der
Korrektur ohne Analyse. Es gibt keine lexikalische Sperre für die Zeichenfolge.

### Distanzangaben an räumlichen Präpositionen

In „zwei Kilometer südlich vom Dorf“ misst die Länge den räumlichen
Abstand. Eine Reisedauer oder eine vom Verb geforderte Wegstrecke sind
dafür entbehrlich. Aus der Unterscheidung von Richtung, Bezugspunkt
und Mass in [Winter, *Measure Phrase Modification in Vector Space
Semantics*](https://semantics.uchicago.edu/kennedy/classes/nu/471/F03/winter.pdf#page=5)
übernehmen wir die Trennung der semantischen Argumente. Welche deutschen
Präpositionen diesen Zusatz zulassen, ist eine eigene lexikalische
Hypothese der GG.

Die Regel `spatial-offset` kombiniert eine quantifizierte Länge im
Akkusativ mit der schon gesättigten PP. Die vier Himmelsrichtungen,
*oberhalb*, *unterhalb* und *ausserhalb* liefern eine geeignete Skala.
*Nahe* und *unweit* bezeichnen bereits Nähe. Die Konstruktion lässt
sie ebenso wenig zu wie temporales *innerhalb*. `measure_rel` verbindet
den Index der räumlichen Relation mit dem Index des Massausdrucks.
Die PP behält ihr Bezugsobjekt und kann ein Nomen oder ein Ereignis
lokalisieren. Die [Tests](../tests/spatial_distance.py) prüfen beide
Anbindungen. In „Zwei Tage südlich des Dorfes schläft er“ kann die
Dauer unabhängig das Schlafen messen. Sie darf keine Länge liefern.

In einer gezielt ausgewählten Gruppe von 48 Nachrichten mit den
untersuchten Präpositionen lieferte die erweiterte Rektion vor Ergänzung
der Distanzregel acht zusätzliche Analysen auf Satzebene. ID 14989
erreichte auch bei isolierter Wiederholung das Speicherlimit.
Diese Auswahl erlaubt keine Hochrechnung. Bei 71518 steht neben der
passenden Adjektivanalyse von „Möglich“ eine Namensanalyse. Bei 77966
genügte zunächst eine Anbindung an „Kilometer“ für einen Treffer.
Erst die Distanzregel liefert die beabsichtigte Struktur für „Rund
20 Kilometer südlich von Eilat beginnt das Staatsgebiet von Saudi-Arabien“.
Auch hier bleiben konkurrierende Anbindungen bestehen.

### Ziffern als Anzahlangaben

Der bisherige generische Kardinaleintrag erzwang auch bei „1“ Plural.
So konnte die GG „1 Kinder schlafen“ analysieren, liess aber „1 Kind
schläft“ aus. Der Eintrag für den Zahlenwert eins verlangt nun Singular.
Die lexikalische Filterung entfernt die konkurrierende Pluralanalyse
nur für dieselbe Zahl auf derselben Tokenstrecke. Ein vorhandener
spezifischer Zifferneintrag hat Vorrang vor seiner generischen Dublette.
Uhrzeit, Tageszahl und Nummer eines Zimmers bleiben unabhängig davon.

An einem gewöhnlichen Zählnomen sättigt `digit-one-sg` den offenen
Artikelplatz. Der Zahlenausdruck liefert bereits `card_rel` mit dem
Nomen als Argument. Der zusätzliche Quantor bindet dessen Index.
Die Analyse nutzt die starke Adjektivflexion („mit 1 kleinem Kind“).
Die Einschränkung auf eine vorangestellte Kardinalzahl in Ziffernschreibung
trennt „1 Kind“ von „eins Kind“. Ein nachgestelltes Attribut darf diese
Eigenschaft weitergeben. Es kann sie ebenso wenig erzeugen wie eine
fehlende Genitivendung. Die [Kontrastproben](../tests/digit_agreement.py)
enthalten auch „11“, „21“, „1,5“ und „1 000“. Die Generalisierung betrifft
die vollständige Zahl und beruht nicht auf ihrer ersten oder letzten Ziffer.

### Prüfstand vor der erneuten Messung

Nach der Änderung an den Ziffern bestanden 1.837 Eingaben in 24
Testsuiten auf demselben Grammatikabbild. Der Aufruf von
[`tests/focused.py`](../tests/focused.py) umfasst die Gruppen
`numbers distances prepositions genitive articles shared`. Dazu gehört
die zuvor auffällige Namensverbindung „Peter Schmidt-Müller“.
Im Explorer besitzen 3.042 aktive Regeln je eine spezifische Erklärung
auf Deutsch und Englisch.

Unter den 2.167 erfolglosen Suchläufen der Zwischenmessung finden sich
248 IDs, bei denen in einer früheren [Austauschprobe](../scripts/news_interventions.py)
der Ersatz einer Nominalprojektion geholfen hatte. 138 der 248 betrafen
eine PP. Die ursprünglichen Projektionen stammen aus automatischen
Dependenzanalysen. Der Austausch kann mehrere Probleme gleichzeitig
beseitigt haben und ist ein Hinweis zur Priorisierung. Keine der
veränderten Eingaben geht in die Abdeckung ein.

## Entwicklung nach der Umstellung auf ACE mit 1.536 MiB

Der neue Referenzlauf verwendet denselben Entwicklungsausschnitt, die
bisherigen Satzstartsymbole und 14 Sekunden pro Eingabe. Sechs Prozesse
teilen die Eingaben untereinander auf. Jeder hat 1.536 MiB für die
Satzanalyse. Das betrifft auch das Entpacken. Alle Treffer müssen sich
aus dem Originaltext ableiten lassen. Eine Ressourcenänderung kann die
Zahl der Treffer verändern. Deshalb erhält die unveränderte GG zunächst
einen eigenen Referenzlauf. Die Effekte des neuen Parsers, der höheren
Speichergrenze und der anderen Zahl gleichzeitiger Prozesse sind darin
nicht einzeln identifiziert. Die Zeiten hängen auch von der Last ab.

Für die Entwicklung können wir einen aufwendigen Satz zusätzlich mit
Jev untersuchen. In der Vorschau kann die Wortartprognose beispielsweise
das infinitivische *zu* als Präposition einstufen. Liegen zusammenhängende
Kanten für *zu*, einen passivierten Infinitiv und ein modales *sein*
vor, kann ACE diese Kombination zuerst versuchen. Bei einer Koordination
kann die Suche mehrere solcher Gruppen berücksichtigen. Eine erfolglose
Vorschau ist keine negative Evidenz. Die vollständige Korpusmessung
verwendet den gewöhnlichen ACE-Aufruf ohne diese Vorauswahl.

| Entwicklungslauf | Satztreffer | keine Ableitung | Wortlücke | Abbruch | Anteil |
|---|---:|---:|---:|---:|---:|
| Frühere Messung qd36 | 2.272 | 2.167 | 425 | 136 | 45,44 % |
| ACE 7682de5 mit GG 2950207 | 2.305 | 2.165 | 425 | 105 | 46,10 % |
| Erste Erweiterungen (C6) | 2.340 | 2.161 | 405 | 94 | 46,80 % |
| Verben, Zahlwörter, Partizipien und Fragepassive (D6) | 2.351 | 2.179 | 366 | 104 | 47,02 % |
| Namen in Klammern und Stofflesarten (F3) | 2.350 | 2.159 | 368 | 123 | 47,00 % |
| Ortsformen, Agenturzeilen und Zeitangaben, vor engerer Anbindung (I2) | 2.368 | 2.151 | 360 | 121 | 47,36 % |
| Satzanbindung, Einschübe, Konnektoren und Straßen (K5) | 2.382 | 2.150 | 360 | 108 | 47,64 % |
| Rollenformen, Namen, Leerzeichen und Adjektivpaare (M2) | 2.405 | 2.152 | 333 | 110 | 48,10 % |
| Abstrakta, Komposita und Satzgrenzen (P1) | 2.407 | 2.138 | 332 | 123 | 48,14 % |
| Rollen und Funktionsverbgefüge, vor Kongruenzkorrektur (R3) | 2.384 | 2.167 | 332 | 117 | 47,68 % |
| Kongruenz, Maßangaben und Pluralartikel (S7) | 2.423 | 2.121 | 332 | 124 | 48,46 % |

Von 38 zusätzlich erfassten IDs hatten zuvor 24 ein Ressourcenlimit
erreicht und 14 keine Ableitung. Drei frühere Treffer liefen ins Zeitlimit.
Bei zwei weiteren gingen unplausible Genitivanbindungen verloren.
Die neue Referenz umfasst 21 Speicherabbrüche und 84 Zeitüberschreitungen.
Die 5.000 Eingaben benötigten mit parallelen Entwicklungsarbeiten
1.040 Sekunden. Diese Dauer dient nicht als isolierter Leistungsvergleich.

Der Lauf C6 enthält die unten beschriebenen Änderungen an Fokus,
Eigenschaften, Namen, ausgewählten Präpositionalgruppen und der
Ziffernregel. Die Erweiterungen um Altersangaben, neue Verbstämme,
partizipiale Präpositionalgruppen und Fragepassive folgten danach.
C6 benötigte 935 Sekunden und verzeichnete 28 Speicherabbrüche und
66 Zeitüberschreitungen. Von 38 neuen Treffern waren 18 zuvor ohne
Ableitung, 12 mit Wortlücke und 8 am Limit. Zwei bisherige Treffer
hatten keine Ableitung mehr, einer erreichte ein Ressourcenlimit. 20
Wortlücken wurden geschlossen, davon acht ohne vollständige Ableitung.
Zum neuen Ziel von 55 Prozent auf dem Entwicklungsbestand fehlen nach
diesem Lauf 410 Satztreffer. Die getrennte Evaluationshälfte bleibt
unberührt.

Die anschließende Fehleranalyse trennt die drei Ausfälle. ID 52482
war im Einzellauf innerhalb des Limits analysierbar. Bei ID 58050
war die frühere Ableitung von einer fehlerhaften Zahlkonstruktion
abhängig. Bei ID 8130 wurde *Aussendung* als Eigenname und als
Adressat des Fragens behandelt. Die späteren Einzelproben ändern die
Zählung des vollständigen Laufs nicht.

Im Lauf D6 waren erstmals alle drei zwischenzeitlichen Ausfälle wieder
Treffer. Gegenüber der Ausgangsmessung mit 2.305 Treffern kamen 52 hinzu.
Davon hatten 25 zuvor eine Wortlücke, 22 keine Ableitung und fünf ein
Ressourcenlimit. Sechs bisherige Treffer fehlen. Die IDs 97430, 30461,
15173, 26047 und 4298 erreichten das Zeitlimit, ID 540 verlor eine
unplausible Eigennamensanalyse. Mit `--report-memory` hält die
Messung die Art des Abbruchs jetzt auch bei der betreffenden ID fest.
Der Lauf dauerte 997 Sekunden einschließlich paralleler Arbeit, mit
77 Zeit- und 27 Speicherabbrüchen. Für 2.750 Treffer fehlen 399.
Die folgenden Änderungen an Klammern um Personennamen und Stoffnamen
sind in D6 noch nicht enthalten.

### Hervorhebung einer Nominalgruppe

[Pittner zu *selber* und *selbst*](https://staff.germanistik.rub.de/karin-pittner/wp-content/uploads/sites/22/2020/10/2010_SelberundselbstalsWortbestandteile.pdf#page=2)
unterscheidet adnominale, adverbiale und fokussierende Verwendungen.
Die Voranstellung in „Selbst der Mann schläft“ setzt den Mann auf
einer Erwartungsskala zu Alternativen in Beziehung. Bei „Der Mann
selbst schläft“ kontrastiert die Person etwa mit ihrem Umfeld. Die
Nachstellung von *allein* kann andere Beteiligte ausschließen.

Die neue Konstruktion verknüpft das zusätzliche Prädikat mit dem
Referenten und dem Label der gesättigten Nominalgruppe. Die lexikalischen
Prädikate unterscheiden Hervorhebung und Ausschluss. Die volle
Alternativensemantik bleibt offen. Der gemeinsame syntaktische Rahmen
bewahrt den Kasus, die Valenz und die Fernabhängigkeiten. Ein zweiter
direkter Anbau ist blockiert. Für das attributive *selb-* in „zur
selben Zeit“ verlangt die GG eine definite Umgebung mit schwacher
Flexion. Sonst konnte *selber* als freier Genitiv eines ausgelassenen
Nomens erscheinen. Die [Tests](../tests/np_emphasis.py) prüfen
Vor- und Nachstellung, die semantische Verknüpfung, die Kongruenz
und die Grenzen der Gruppe.

### Mehrteilige Benennungen und prädikative Adjektive

Die [Namensliste](../scripts/fixed_names.py) erfasst nun auch mehr als
zwei Bestandteile und interne Funktionswörter wie *de* in *Tour de
France*. Die Schreibung jedes Bestandteils gehört zum Lexikoneintrag.
118 Benennungen, davon 79 neu, sind in jeweils mindestens drei
verschiedenen Sätzen des Nachrichtenjahrgangs 2022 belegt. Der Abgleich
zählt eingebettete Schreibungen mit. Die Auswahl von Artikelgebrauch,
Genus, Numerus und semantischer Klasse erfolgt lexikografisch. Die
[Proben](../tests/company_labels.py) prüfen den gesamten Namen unter
anderem in Akkusativ- und Dativumgebungen.

Für die [Adjektive](../scripts/property_adjectives.py) dienten prädikative
Kontexte aus dem Nachrichtenjahrgang 2022 und Lücken in der Entwicklung
als Suchhilfe. Eine Form nach *sein* kann auch ein Partizip im Perfekt
sein. Deshalb wurden die Verwendungen einzeln ausgewählt. Der Generator
prüft die Flexion anhand des Wörterbuchs und trennt attributive von
prädikativen Einträgen. Zusätzliche Formen wie *wohlauf* und *rechtens*
in `supplement.tdl` erhalten nur einen prädikativen Eintrag.

### Präposition, Ergebnis und Bezugsnomen

Bei *in Empfang nehmen*, *in Haft nehmen* und *in Schutz nehmen*
bestimmt die ausgewählte PP die Lesart des Verbs. Das Akkusativobjekt
bleibt vom nominalen Bestandteil der PP verschieden. Die normale
Passivregel kann dieses Objekt zum Subjekt machen. Die PP ist auch bei
*in Erstaunen versetzen* und *in Sicherheit bringen* beziehungsweise
*ziehen* eine Ergänzung. Eine örtliche Lesart einer gleichlautenden
Präposition kann daneben unabhängig bestehen. In der neuen Lesart von
*gegen Pfand* gibt das Pfand eine Bedingung des Austauschs an.

Bei *unter schwedischer Herrschaft* und *unter fremder Verwaltung*
verlangen die neuen artikellosen Zustandsangaben eine nähere Bestimmung.
*Unter Narkose* und *unter Verschluss* kommen ohne diese aus. Die
[Proben](../tests/selected_results.py) testen die Bindung der Argumente,
Fehlkombinationen, Passiv und Voranstellung. Bei ID 90132 hatte vorher
ein vermeintlicher Genitiv vor *Herrschaft* den Satz gerettet.

### Parlamentarische Begriffe

Das [amtliche Regelwerk zu festen Verbindungen](https://grammis.ids-mannheim.de/rechtschreibung/6196)
und der Sprachgebrauch im Bundestag bei der
[Kleinen Anfrage](https://www.bundestag.de/services/glossar/kleine_anfrage-245476)
und der [Großen Anfrage](https://www.bundestag.de/services/glossar/grosse_anfrage-245452)
motivieren die Unterscheidung von Artbezeichnung und freiem Attribut.
Auch die [Einfache Anfrage in Frauenfeld](https://www.frauenfeld.ch/public/upload/assets/47377/Nr.%2018%20-%20Einfache%20Anfrage%20betreffend%20%C2%ABStadtklima%20im.pdf?fp=1#page=1)
ist als Bezeichnung belegt. Die [Grammatikproben](../tests/institutional_terms.py)
halten den lexikalisierten Modifikator am Referenten und am Label der
Nominalisierung fest. Kasus, Numerus und Deklination bleiben variabel.
Der Bezug auf *Anfrage* wird über das eingebettete Prädikat geprüft.
Das schließt eine Übertragung der Großschreibung auf *Frage* aus.

Im Singular ist *Anfrage* als selbstständiges Argument zählbar.
*Auf Anfrage* und *auf schriftliche Anfrage* werden als artikellose
Präposition-Nomen-Konstruktionen analysiert. Andernfalls konnte ACE
in „von der Kleine Anfrage“ *der* als Pronomen abtrennen und ein
artikelloses Akkusativobjekt ergänzen. ID 90873 enthält die regulär
flektierte Verbindung *in der Einfachen Anfrage*. Vorher war die
Anbindung von *zwei Fragen* als Genitiv eine falsche Ausweichanalyse.

### Wortart und Formgleichheit

Bei einer partizipialen Modifikation stammt der semantische Beitrag
vom Verb. Ein offener Wert für das Adjektivprädikat durfte dadurch
mit dem Kardinalprädikat unifizieren. Die [Zählregel](../tests/digit_agreement.py)
prüft nun auch die Kategorie des Modifikators. Eine anschließende
PP bewahrt dieses Merkmal. Eine Zahl vor dem Partizip bleibt möglich.

Nach [Duden](https://www.duden.de/rechtschreibung/dejeunieren) bedeutet
*zu Morgen essen* im Schweizer Hochdeutsch *frühstücken*. Die GG wählt
wie bei *zu Mittag essen* einen Tagesabschnitt im Singular. Die
[Kontrolle](../tests/localized_gaps.py) verlangt den quantifizierten
nominalen Bezug. Eine freie Zielangabe mit einem unbestimmten,
unmodifizierten Tagesabschnitt im Plural wäre hier eine Fehldeutung.
Der Schalter für die Schweizer Orthografie regelt die Schreibung.
Er leistet keine regionale Auswahl des Wortschatzes.

### Zahlwörter, Lebensalter und Jahrzehnte

Die [§§ 40–42 des amtlichen Regelwerks](https://grammis.ids-mannheim.de/rechtschreibung/6159)
unterscheiden Zusammensetzungen, Ableitungen und die Schreibung eines
Ziffernausdrucks mit Suffix vor einem weiteren Bestandteil. Die GG
verwendet dieselbe Pluralflexion wie *Jahr* für *1990er-Jahre*,
*1990er Jahre* und die Kurzform *1990er*. Die letzte Form erhält im
Dativ ein *n*. Eine einzelne Jahreszahl und ein Ordnungszahlwort
haben einen anderen Aufbau. Die Zahl bleibt im semantischen Prädikat
erhalten. Eine zweistellige Angabe wird keinem Jahrhundert zugewiesen.

In *eine 18-köpfige Gruppe* bestimmt die Flexion des Adjektivs
Kasus, Numerus und Genus im Zusammenspiel mit der Nominalgruppe.
In *der 18-Jährige* ist der Kopf ein substantiviertes Adjektiv mit
Personenreferenz. Der Unterschied zur Kleinschreibung von *jährig*
bleibt erhalten. Eine freie Teilung in technische Kennziffer und
vermeintlichen Eigennamen hatte insbesondere die Kasusprüfung
umgangen. Die [Proben](../tests/numeric_words.py) kontrollieren die
Lesart und schließen unpassende Endungen aus.

### Verbstamm und Partikel

Ein Lexikoneintrag mit *film* als Stamm kann den Partikelrahmen für
*abfilmen* realisieren. Er liefert für sich genommen keine Analyse
von *gefilmt*. Bei der Durchsicht wurden der Grundwortschatz und
die Partikelrahmen getrennt überprüft. Formen und Bedeutungen aus
dem lokalen deutschen Wiktionary-Abzug dienten zur Gegenprobe.
Ein automatisch ermitteltes Lemma oder ein regelhaftes Paradigma
allein begründet keinen Valenzrahmen.

Vier Partikeleinträge enthielten die Partikel ein zweites Mal im Stamm.
Das betraf *aufstauen*, *einordnen*, *hineinkommen* und *hinwegsetzen*.
Bei *bemalen*, *beschriften* und *verewigen* gehörte ein auslautendes
*e* zur Flexion. Die [Satzproben](../tests/verb_stems.py) erfassen auch
Partizipien, Passiv, abgetrennte Partikeln und abhängige Verbletztsätze.

Für [*präsidieren*](https://www.duden.de/rechtschreibung/praesidieren)
sind Dativ und schweizerischer Akkusativ belegt. Die Kasusrahmen sind
getrennt, damit nur der strukturelle Akkusativ für die Beförderung zum
Passivsubjekt zur Verfügung steht. Beim Haltungsverb
[*knien*](https://www.duden.de/rechtschreibung/knien) sind *haben* und
regional *sein* als Perfekthilfsverben möglich. Die gemeinsame Lesart
im Präsens erfordert keinen doppelten Eintrag.

### Vergleich der Entwicklungsläufe

[`news_changes.py`](../scripts/news_changes.py) prüft beide Eingabedateien
gegen die 5.000 erwarteten IDs aus dem geprüften Originalarchiv. Die
Reihenfolge und der Satzmodus müssen übereinstimmen. Das Ergebnis
enthält die Gesamtzahlen sowie die IDs je Statuswechsel. Eine
Wortlücke kann geschlossen sein, ohne dass ein Satztreffer entsteht.
Ein vorheriger Abbruch erlaubt keine Aussage darüber, ob die frühere
Grammatik eine Analyse grundsätzlich ausgeschlossen hätte.

### Partizipien in artikellosen Präpositionalgruppen

Bei ID 58050 lizenzierte die Ziffernregel den Ausdruck *hinter
vorgehaltener Hand* ohne Zahl. Nach Ausschluss dieser Analyse fehlt
dem zählbaren Nomen im Singular ein Artikel. Für den Ersatz folgen wir
der [Analyse der Artikellosigkeit](pnc.md) und unterscheiden die
Lizenzierung der ganzen Verbindung von der Flexion ihrer Teile.

Die neue Präposition selektiert ein modifiziertes Nomen im Dativ
Singular. Sie verlangt sowohl das nominale Prädikat als auch eine
bestimmte Verbbasis im passivischen Partizip. Das Argument der
Partizipialrelation ist der Referent des Nomens. Die Verbbasis wird
beim Aufbau des Partizips festgehalten. Die zusätzliche Relation einer
abtrennbaren Partikel bleibt erhalten. Für die konventionalisierte
Verbindung mit *hinter* trägt die Präposition die Lesart „vertraulich“.
Eine transparente Umstandsangabe wie *bei geöffnetem Fenster* hat eine
andere Relation. Die [Proben](../tests/participial_pp.py) enthalten
neben Kasusfehlern vertauschte Verbbasen und Nomina sowie gewöhnliche
Präpositionalgruppen mit Artikel.


### Grenzen bei Altersangaben

In *mindestens 75-Jährige* bezieht sich die Untergrenze auf das Alter,
in *mindestens 75 Personen* auf die Anzahl. Beim ersten Typ modifiziert
die Partikel ein noch nicht determiniertes, adjektivisch flektiertes
Altersnomen. Die Relation für die Grenze teilt ihren Referenten mit
dem Altersprädikat. Dadurch funktioniert auch *ein mindestens
20-Jähriger*. Die bisherigen Lesarten von *mindestens* vor anderen
Adjektiven bleiben unabhängig. ID 93864 hatte zuvor eine Analyse als
Eigenname. Bei ID 540 geht ebenfalls eine Namensanalyse verloren.
Dort fehlt noch eine Lösung für den gesamten Einschub mit Partizip.

### Frageinhalt und Adressat im Passiv

Das [Valenzwörterbuch des IDS](https://grammis.ids-mannheim.de/verbs/view/400607/1)
dokumentiert die Rollen von *fragen* und das persönliche Passiv. Eine
Frage kann auch ohne genannten Adressaten formuliert werden. Für
*Ob er schläft, wurde gefragt* und *„Wo schläft er?“, wurde gefragt*
nutzen wir dieselbe Realisierung des Inhaltsarguments. Die GG führt
den Fragesatz auf SUBCAT, ohne ihn über ERG wie ein strukturelles
Akkusativobjekt zu behandeln. Die vorhandene unpersönliche Passivregel
lässt ihn für die Voranstellung oder Nachstellung zugänglich. Das ist
eine Entscheidung zur grammatikinternen Repräsentation. Sie entscheidet
nicht generell über den Subjektstatus von Inhaltssätzen im Deutschen.

Bei *Er wurde gefragt, ob sie kommt* bleibt dagegen der Adressat
promovierbar. Dazu dient der separate Eintrag mit zwei Komplementen.
Die neue Zuordnung betrifft eine lexikalisch ausgewählte Klasse von
Mitteilungs- und Prüfverben. Die [Fragesatztests](../tests/question_arguments.py)
prüfen den Inhalt und die Verknüpfung mit der Passivsemantik. Die
[Zitatproben](../tests/quoted_messages.py) prüfen insbesondere das
Fehlen eines erfundenen Adressaten, Kongruenz und Zeichensetzung.

Schon die veröffentlichte Grammatik lässt bei *Er fragt mich, was
ich will* zwei Analysen zu. In der naheliegenden Lesart bezeichnet der
Nebensatz den Frageinhalt. Bei entsprechendem Kontext ist auch ein
[weiterführender Relativsatz](https://grammis.ids-mannheim.de/terminologie/611)
möglich, sinngemäß *Ich will, dass er mich fragt*. Die bisherige
Eindeutigkeitserwartung im [Valenztest](../tests/asking.py) war mit
der früher eingeführten Relativsatzregel unvereinbar. Jetzt sind je
eine Analyse mit Frageinhalt und eine mit Ereignisbezug gefordert.

### Eingrenzung von Fehlern an paariger Zeichensetzung

Für die Diagnose wurden aus den Nichttreffern mit Status `zero` oder
`lex` in C6 jeweils die nicht verschachtelten Klammerzusätze oder
beidseitig durch Gedankenstriche abgetrennten Einschübe probeweise
entfernt. Bei eingebetteten Zitaten wurden nur die Zeichen um den Text
getilgt. Die Varianten wurden mit dem späteren Stand D6, sieben Sekunden
und 1.100 MiB geprüft. Der geänderte Grammatikstand und die kürzere
Suche erlauben keine kausale Zuordnung. Unter 203 Klammerproben gab
es 39 Treffer, unter 33 Gedankenstrichproben zehn und unter 279
Zitatproben 27. Die Gruppen können sich überschneiden. Keine der
Varianten gehört in eine Abdeckungsmessung.

Bei *Leon (Thomas Schubert) kommt* lokalisiert die ACE-Spur das Problem
schon bei der Tokenisierung. Der ergänzende Vornamenskandidat erhielt
die öffnende Klammer und verbrauchte das Zeichen für den konkurrierenden
Wörterbucheintrag. Damit fehlte der Anschluss des belegten vollständigen
Namens. Die [Tokenregel](../tmr/punctuation.tdl) übernimmt auf der
alternativen Kante das Zeichen aus dem linken Kontext samt Positionen.
Die reguläre Regel kann es anschließend auch mit dem Wörterbuchwort
verbinden.
Bei einem gebundenen Familiennamen prüft die Kombination die lexikalische Herkunft des
Vornamens am SYNSEM. Dadurch darf ein Satzzeichen den äußeren
Zeichentyp ändern, ohne die Evidenz für einen Vornamen zu beseitigen.
Die Namenskonstante bleibt ohne Klammer. Die GG verlangt
weiterhin ein passendes schließendes Zeichen.

Die GG markiert den possessiven Genitiv vor dem Anfügen einer öffnenden
Klammer. Bei der lockeren Apposition freier Namen soll auch
der mehrteilige Name mit besetzter linker Peripherie die reguläre
NP mit eigenem Quantor bilden. Für die alternativ nominativische oder
kasuskongruente Anfügung eines artikellosen Titels fehlt beim freien
Namen die Motivation. Die [Namensproben](../tests/parenthetic_names.py)
prüfen die Relation zwischen den beiden Namensteilen und die Relation
der Apposition zum Bezugswort getrennt. Bei *Thomas* kommt zusätzlich
der reguläre Genitiv des belegten Nachnamens *Thoma* in Betracht.

### Stoffnamen und nicht zählende Verwendungen

Bei *Kernenergie* war der Spezifikator obligatorisch, bei *Atomenergie*
bereits optional. Gerade bei gespeicherten Komposita kann die
Spezifikation des Gesamtworts von der des Kopfes abweichen. Die
[Analyse der artikellosen Lesarten](abstract-nouns.md) erlaubt es,
den Gebrauch ohne Artikel an eine einzelne Wortbedeutung zu binden.

Für die Kandidatenauswahl wurden einfache Nomen und Wortfamilien mit
der [Verteilung in Leipziger Nachrichten von 2022](../scripts/news_nominal_evidence.py)
abgeglichen. Neben der Anzahl verschiedener Präpositionen interessierten
vor allem Verwendungen nach *viel*, *wenig* und *genug* oder in
Umgebungen für Subjekte und Objekte. Diese Muster enthalten Fehlzuordnungen.
So liefern *Schwein* und *Wildschwein* keine ausreichende Evidenz dafür,
dass die Tierlesart wie eine Stoffbezeichnung verwendbar ist. Auch
bei *Plastik* wäre eine Freigabe der femininen Lesart falsch. Die
neutrale Stofflesart hat die GG bereits.

30 Entscheidungen gehen auf diese Durchsicht zurück. Acht weitere
betreffen die Übertragung auf andere Stoffe und Energieformen sowie
die Lesarten als Leistung (*Arbeitslosenhilfe*), Zustand
(*Unstimmigkeit*) und Vorgang (*Abholzung*). Diese Erweiterung ist
eine grammatische Hypothese. Sie trifft keine automatische Entscheidung
anhand eines Suffixes. In *Unstimmigkeit herrscht über den Preis* steht
der Zustand im Vordergrund. *Eine Unstimmigkeit im Bericht* kann ein
einzelner Widerspruch sein. Die vorhandenen Prädikate unterscheiden
diese Interpretationen nicht vollständig.

Im [Inventar](../scripts/abstracts.tsv) markiert `material-review` die
24 Einträge des Hauptlexikons und 14 aus dem Wiktionary-Bestand. Die
[Proben](../tests/news_nominals.py) prüfen die Singularregel in beiden
Argumentpositionen, die Bindung des Nomens an einen Quantor und die
Kongruenz. Bei *Dünger* und *Spargel* kann eine äußerlich gleiche Form
auch Plural sein. Eine gültige Pluralableitung darf bestehen bleiben.


Zwei Gegenproben zeigen die Grenzen der Übertragung. Für *Kleidung*
enthält die GG schon eine Stofflesart unter der abweichenden internen
Kennung `kelidung-n`. Die reguläre Zähllesart bleibt unverändert, um
denselben Gebrauch nicht zweimal zu erzeugen. Für das
[Weinglas](https://www.duden.de/rechtschreibung/Weinglas) galt bisher
die produktive Analyse mit dem Stoffnamen *Glas*. Der gespeicherte
Gefäßname mit eigener Flexion erhält jetzt wie *Bierglas* und *Sektglas*
über den allgemeinen Lexikonfilter Vorrang. Freie Zusammensetzungen
mit *Glas* als Material bleiben möglich.


Der Abgleich des Inventars mit der Grammatik zeigte zusätzlich 25
schon zuvor lizenzierte Prädikate. Sie sind unter `prior-lexeme`
nachgetragen. Diese Nachträge ändern keine Lexikoneinträge.

### Zwischenprüfung nach D6

Auf dem Folgestand F3 bestanden die fünf ausgewählten Testsuiten zu
Namen und Altersangaben mit 372 Eingaben, zwölf weitere Suiten mit
1.326 Eingaben und die Einzelprüfung der 3.255 Inventareinträge.
Die Gruppen überschneiden sich. In einer Diagnose mit 41 unveränderten
Originalen zu Personennamen in Klammern und den ausgewählten nominalen
Lesarten kamen gegenüber D6 neun Treffer hinzu. Alle sechs vorherigen
Treffer blieben erhalten. Bei zwei zuvor erfolglosen Suchen weist ACE
nun eine lokale Lücke aus (17442 und 39992). Ein Fall mit der Form
*Pia Walker* führte zu einer zusätzlichen Gegenprobe zur Kombination
des Vornamens mit einem gebundenen Familiennamen. Die gezielte
Stichprobe erlaubt keine Hochrechnung auf die Abdeckung.

Der vollständige F3-Lauf dauerte mit parallelen Diagnosen und
Grammatikübersetzungen 1.127 Sekunden. Bei 102 Eingaben lief die Zeit
ab, 21 erreichten die Speichergrenze. Gegenüber D6 kamen neun Treffer
aus der Gruppe ohne Ableitung und drei aus der Gruppe mit Abbruch hinzu.
Bei allen 13 verlorenen Treffern lief die Zeit ab. Damit liegt der
Gesamtwert um einen Satz niedriger. Diese ID-bezogene Auswertung erlaubt
es, den Nettoeffekt der wechselnden Abbrüche von direkten Änderungen
zwischen Erfolg und Ablehnung zu unterscheiden. Sie erlaubt keine
Aussage darüber, ob ein abgebrochener Suchlauf erfolgreich geendet hätte.

### Berichtsort mit Ortszusatz oder Agenturkürzel

Die [Regel zur Klammer](https://grammis.ids-mannheim.de/rechtschreibung/6208)
beschreibt Zusätze, nach denen die Interpunktion des Trägersatzes erhalten
bleibt. Die Zuordnung eines Kürzels zur Quellenangabe ist eine zusätzliche
Analyse für die Textsorte Nachricht. Bei *Leipzig (Sachsen) – Die Frau
schläft.* reicht die bestehende Apposition. Die Großschreibung nach
dem Strich muss aber auch nach einem solchen Zusatz den Beginn des
Meldungstexts markieren. Eine Probe mit *Peter schläft.* allein deckt
diese Lücke nicht auf, da der Eigenname stets großgeschrieben wird.

In *Potsdam (dpa/bb) – Der Mann schläft.* bezieht sich der Klammerinhalt
auf die Herkunft der Meldung. Die [zwölf regionalen Kürzel](https://www.pressemonitor.de/blog/dpa-landesdienste-kurz-vorgestellt/)
sind zusammen mit der Agentur lexikalisch bestimmt. Die Analyse verlangt
beide Klammern und erhält den Schrägstrich im Namen. Die entsprechende
Konstruktion teilt mit der einfachen Ortszeile die Beschränkungen auf
einen geografischen Eigennamen aus dem Lexikon im Nominativ und einen
vollständigen selbstständigen Satz. Das Satzereignis und der Berichtsort
sind die Argumente von `dateline_rel`. Die Quellenangabe
`wire_service_rel` nimmt deren Index als Argument. So kann der Ort des
Schlafens offenbleiben.

Die [45 Ortsproben](../tests/report_datelines.py) kontrollieren unter
anderem Fragekraft, Quellenbezug bei mehreren Eigennamen, fehlerhafte
Ortsangaben, Großschreibung, Kongruenz und unbekannte Kürzel.
In einer gesonderten Auswahl von zehn zuvor erfolglosen Meldungen mit
kurzem Vorspann und Klammerzusatz waren vier im Original analysierbar.
Zu den offenen Formen gehören mehrere durch Schrägstrich verbundene
Berichtsorte und mehrgliedrige Quellenangaben.

### Ereigniszeit im Spielbericht

In der [DFB-Berichterstattung](https://www.dfb.de/news/ueberraschung-in-grossaspach-leipzig-und-kiel-souveraen)
stehen sowohl eingeklammerte Ordinalzahlen als auch Angaben zur
Nachspielzeit vor äußerer Interpunktion. Die [Regel für Klammerzusätze](https://grammis.ids-mannheim.de/rechtschreibung/6208)
erklärt, weshalb bei *Peter traf (51.).* der Punkt nach der Klammer
erforderlich bleibt. Welches Ereignis die Zeitangabe modifiziert, ergibt
sich aus der Syntax und der Textsorte.

Die Analyse behandelt die Notation als ereignisbezogenes Adverbial.
Die Tokenabbildung stellt eine zusätzliche Lesart bereit und erhält
den Ordinalpunkt in der Konstante. Das Lexikon beschränkt diese
Lesart über den Prädikatswert des Verbs auf 18 in Spielberichten
verwendbare Valenzrahmen. Das Verfahren entspricht der bereits für
Spielstände verwendeten Selektion. Die Minute und der Spielstand eines
Ereignisses können unabhängig voneinander spezifiziert werden. Zwei
verschiedene Minuten dürfen dasselbe einfache Ereignis nicht doppelt
datieren. Die Relation `_spielminute_a_rel` bindet über `ARG1` den
Ereignisindex. Bei *Er traf (3.), und er traf (7.).* gibt es zwei
Indizes.

Bei *Er glich aus (5.).* steht die Angabe rechts der abgetrennten
Partikel. Perfekt und Passiv zeigen dieselbe Position. Die
Kopfbedingungen für das Nachfeld sind in `postfield-site` gebündelt.
Die bisherige Extraposition behält ihre Bedingungen an die rechte
Tochter. Die zusätzliche Nachfeldregel verlangt dort genau das
lexikalische Spielminutenadverbial und ein Verb mit geschlossener
rechter Klammer als Wirt. Sie gibt die Nachfeldposition nicht für
beliebige Adverbien frei.

Die [35 Proben](../tests/match_minutes.py) decken Grenzwerte, äußere
Zeichensetzung, Verbstellung und Ereignisbezug ab. Von zwölf vorher
erfolglosen Originalen mit eingeklammerter Ordinalzahl gelangen drei.
Die Auswahl enthält auch eine Kalenderangabe. Der bisherige Bereich
von 1 bis 120 Minuten und die Zuschläge an vier Intervallgrenzen
modellieren eine gebräuchliche Fußballnotation. Zeiten direkt hinter
einem Spieler im Mittelfeld, andere Sportarten und die Unterscheidung
sportlicher und außersportlicher Verwendungen desselben Verbs bleiben
offen.

### Kurze Ortsformen

*Murnau am Staffelsee* enthält eine Präpositionalgruppe, die den Ort
lokalisiert. Ob der erste Bestandteil selbständig als Ortsname vorkommt,
muss das Lexikon gesondert entscheiden. Die Datenbasis bilden die bereits
verwendeten Versionen von [GeoNames](https://download.geonames.org/export/dump/)
und den Leipziger Nachrichten von 2022. Beide Archive werden anhand
ihrer Prüfsumme geprüft.

Bei den [Kurzformen](../scripts/corroborated_names.py) muss der volle
Name bereits im Ortslexikon stehen und eine Lokalisierung mit *am*,
*im*, *an* oder *in* enthalten. Derselbe Ort muss den ersten Bestandteil
auch in seinem Verzeichnis alternativer Namen führen. Die Gegenprobe
mit ACE sortierte bereits analysierbare Kandidaten aus. Bei 128
verbleibenden Kandidaten prüfte ich die Belege in lokalen Kontexten
von 2022. Die Suche schließt die Fortsetzung durch eine weitere
Namenskomponente oder eine lokalisierende Präpositionalgruppe aus.
Ein Beleg für *in Murnau am Staffelsee* ist kein Beleg für die kurze
Form. Die Prüfung der 59 aufgenommenen Namen lässt sich mit
`python3 scripts/corroborated_names.py VERZEICHNIS` wiederholen.
Bei *Haseloff* greift separat der bisherige Belegtest für Familiennamen.

### Stofflesarten und Abstrakta im zweiten Durchgang

Weitere 62 Einträge wurden nach Prüfung der Bedeutung sowie der
Verwendungen als Subjekt und Objekt für den artikellosen Singular
freigegeben. Die [Liste](../scripts/abstracts.tsv) nennt das einzelne
Prädikat. Für *Totholz* betrifft die Erweiterung abgestorbenes Holz
im Wald. Der gleichlautende Ausdruck aus dem Schiffbau behält seine
bisherige Determination. Bei *Smalltalk* ist die Gesprächsform gemeint.
*Viel* kann selbst als Determinierer auftreten. Für die Kontrolle,
welche Bedeutung ohne Determinierer möglich ist, prüfen die
[Nomenproben](../tests/news_nominals.py) daher ausdrücklich die
Ableitung mit `empty-det-sg`.

Die Kasusproben verlangen bei *Aberglaube* den Akkusativ *Aberglauben*.
*Chaos* erhält das in allen vier Kasus invariante Singularparadigma.
Bei *Quatsch* gibt es schon einen Stoffeintrag. Die zusätzliche
Freigabe einer zweiten Ableitung wurde zurückgenommen.

### Konnektoren nach dem ersten Satzglied

Die [IDS-Beschreibung der Nacherstposition](https://grammis.ids-mannheim.de/terminologie/715)
und die [Stellungsfelder](https://grammis.ids-mannheim.de/systematische-grammatik/1220)
motivieren einen eigenen Anschluss für *Peter hingegen schläft*.
Die linke Satzklammer beginnt weiterhin mit dem finiten Verb. Ein
postinitialer Konnektor verbindet sich mit der Projektion, die noch
eine Vorfeldlücke hat. Erst die reguläre Füllerregel besetzt sie.
Damit bleiben Rektion, Kongruenz und Verbstellung überprüfbar.
Bei *Ihm aber hilft Peter* verlangt *helfen* nach wie vor den Dativ.
Die MRS stellt den Bezug zum Satz her. Welchen Diskursreferenten der
Kontrast im vorausgehenden Text hat, entscheidet diese Regel nicht.

Die [Auswahl](../tests/postinitial.py) umfasst *aber*, *jedoch*,
*hingegen*, *allerdings*, *freilich* und *indes*. Sie enthält keine
allgemeine Lizenz für ein zweites Satzglied vor dem Verb. Die 51
Proben prüfen auch Klammern mit Kopula, Modalverb und Hilfsverb.

### Straßenbezeichnungen mit getrennter Nummer

*Die A 5* hat eine einzelne Kennung und eine feminine Singularform.
Bei *die Autobahn A 5* trägt das Gattungswort den Artikel und die
zweite Einheit steht als enge Apposition. Für den Artikelgebrauch
vgl. [IDS](https://grammis.ids-mannheim.de/fragen/34). Beispiele mit
getrennter Nummer finden sich beim [LBM Rheinland-Pfalz](https://lbm.rlp.de/fileadmin/lbm/Themen/Verkehrsuntersuchung/Verkehrsplanung/Verkehrsuntersuchungen/B_41_Niederbrombach_Mai_2020.pdf#page=8)
und der [Autobahn GmbH](https://www.autobahn.de/storage/user_upload/qbank/22-12-08-A860_STF_Praesentation_Infoveranstaltung.pdf#page=12).

Die Tokenabbildung bewahrt die Zeichenpositionen beider Teile.
Die Klassen A/BAB, B, L, K und E bestimmen mit dem Gattungswort,
ob ein bloßes Etikett zur Verfügung steht. Die Kennung sättigt
bereits den Nummernplatz. *Kapitel zwei* bleibt möglich.
Die [64 Proben](../tests/road_references.py) verlangen auch, dass
keine zweite Zifferngruppe in *die A 5 6* als weitere Kennung
hinzutreten kann. Die koordinierte Form mit gemeinsamem Artikel
(*die A 40 und A 59*) ist noch offen.

### Prüfung der zusätzlichen Treffer aus I2

Von F3 zu I2 gewannen 13 zuvor syntaktisch gescheiterte und fünf
lexikalisch unvollständige Sätze eine Analyse. Acht weitere kamen
aus einem Ressourcenlimit zurück, acht frühere Treffer liefen in
ein Limit. Es gab keinen Wechsel von einem Treffer zu fehlender
Ableitung oder Wortlücke. Die 1.088 Sekunden Laufzeit enthalten
auch Phasen paralleler Grammatikentwicklung.

Die formale Trefferquote überschätzt hier die Qualität. In vier
zusätzlichen Treffern war die Anbindung für Minutenangaben mit
anderen Ausdrücken kompatibel. Die korrigierte Regel verlangt die
Relation samt Zeitwert in der Relationsliste und ein entsprechendes
Minutentoken. Eine Vorgabe am semantischen Schlüssel allein kann
einen noch offenen Wert instanziieren. Die [41 Prüfungen](../tests/match_minutes.py)
kontrollieren nun auch den Namen der verwendeten Regel.
Im gezielten Nachlauf mit J3 blieben 14 der 18 neuen Treffer
außerhalb der Limitwechsel erhalten. Die 39 gezielt gewählten
Sätze sind kein neuer Korpuslauf.

Die Diagnose mit F3 erprobte 6.770 Varianten gescheiterter Sätze
mit vereinfachten Konstituenten. Die Anzahl erfolgreicher Kontraste
betrug 253 bei Kernargumenten, 193 bei Präpositionalgruppen, 84
bei Namen, 81 bei Adverbialen, 74 bei Adjektivattributen, 69 bei
Koordination und 38 bei Determination. Mehrere Varianten desselben
Satzes können gelingen. Die Ersetzung kann gleichzeitig Länge,
Valenz und Mehrdeutigkeit verändern. Sie priorisiert die Untersuchung
und belegt für sich allein keine Ursache.

### Eingeschobene Partizipien mit nominalem Bezugswort

Bei *der Mann, in Berlin geboren,* ist der Mann derjenige, den
jemand geboren hat. Bei *der Mann, in Berlin angekommen,* ist er
selbst angekommen. Die Zuordnung der Argumente ergibt sich aus den
vorhandenen lexikalischen Regeln für den Übergang vom Verb zum
verbalen Adjektiv. Zum Hintergrund siehe [IDS zum Partizip II](https://grammis.ids-mannheim.de/progr%40mm/6762)
und die [Kommasetzung bei Zusätzen](https://grammis.ids-mannheim.de/rechtschreibung/6202).

Die Form ohne Adjektivendung trägt eine eigene Kennzeichnung am Kopf.
Sie kann weder ein gewöhnliches vorangestelltes Attribut bilden noch
über die Adjektivellipse ein zusätzliches Individuum einführen.
Der Anschluss setzt auf beiden Seiten ein sichtbares Komma voraus.
Die Regel prüft auch die Herkunft des Zeichens, da das Tokenmapping
Doppelpunkt und Semikolon intern als markierte Kommas weiterreicht.

Die [Konstruktion](../appo.tdl) teilt den externen Partizipanten
des Partizips mit dem Index der gesättigten Nominalgruppe. Wie beim
Relativsatz am gesättigten Antezedens bindet das Label des nominalen
Prädikats die Beschreibung in der MRS ein. Damit erhält sie weder
das Label des Quantors noch einen zweiten nominalen Referenten.
Ein eigener Operator für die diskurssemantische Projektion des
Zusatzes bleibt offen. Die [Regression](../tests/participle_inserts.py)
prüft die Rollen, die Labels, die Grenzen und die Unabhängigkeit
von den gewöhnlichen attributiven und verbalen Verwendungen.

Bei *übersiedeln* hat der Lexikoneintrag mit festem Präfix dieselbe
Bewegungsbedeutung wie das trennbare Verb. So stehen die beiden
Partizipien [übersiedelt](https://www.duden.de/rechtschreibung/uebersiedeln_uebersiedelt)
und [übergesiedelt](https://www.duden.de/rechtschreibung/uebersiedeln_uebergesiedelt)
zur Verfügung. Der hier behandelte intransitive Ortswechsel nimmt
*sein*. Er liefert kein vom Besitzer hergestelltes Ergebnis am
Objekt von lexikalischem *haben*.

### Wortgrenzen in Meldungen

Nach der Normalisierung von gruppierten Zahlen und Temperaturangaben
behandelt [REPP](../rpp/tokenizer.rpp) auch die übrigen
Unicode-Leerzeichen der Kategorie `Zs` als Trenner. Das gilt etwa
für den schmalen geschützten Abstand in *A 13*. Ein Byte Order Mark
wird nur am Anfang entfernt. Im Wort bleiben Steuerzeichen erhalten.
Die [Prüfungen](../tests/space_separators.py) verlangen unveränderte
Zeichenpositionen für den nachfolgenden Wortanfang. Ein Leerzeichen
darf weder ein fehlendes Komma noch einen Schlusspunkt ersetzen.

### Markierte Personenplurale

Der [Rat für deutsche Rechtschreibung](https://www.rechtschreibrat.com/DOX/RfdR_Amtliches-Regelwerk_2024_UeberblickAenderungen.pdf#page=6)
beschreibt die Verwendung von Wortbinnenzeichen im Schreibgebrauch
und ihre Stellung außerhalb des amtlichen Kernbestands. Für die
deskriptive Analyse von Pressebelegen behandeln wir den Doppelpunkt
oder Asterisk in *Helfer:innen* und *Helfer*innen* als Teil der
Wortschreibung. Der Explorer benennt den Status ausdrücklich.

Der [Generator](../scripts/inclusive_roles.py) gewinnt aus Paaren wie
*Kollege – Kollegin*, *Lehrer – Lehrerin* und *Arzt – Ärztin* den
Stamm vor *-in*. Die 794 Stämme sind an genau diese Pluralbildung
gebunden. Eine eigene Flexionsklasse erzwingt Plural in allen vier
Kasus. Das semantische Prädikat benennt die Rolle und markiert die
geschlechterübergreifende Lesart. Es gibt keine Zuweisung des Genus
Femininum an alle Referenten. Diese Modellierung erfasst weder den
Singular mit variierenden Artikeln noch markierte Erstglieder in
Komposita.

Die Prüfung der Wortschreibung steht vor der Kleinschreibung für die
Lexikonsuche. Die Klasse liegt außerhalb des Bereichs, in dem die
Namensregeln einen unbekannten Großbuchstaben als Indiz nutzen.
In der Zwischenversion ließ eine solche Namenslesart ein Verb im
Singular zu. Die [Regression](../tests/marked_plurals.py) schließt
in diesen Fällen jede Analyse aus. Die Buchstabenfolge *-innen*
alleine identifiziert keine Personenbezeichnung.

### Firmen, Dienste und Produkte

Die [Benennungen](../scripts/fixed_names.py) enthalten nun auch
einzelne Wörter und feste Schreibungen mit Pluszeichen. Für alle
155 Benennungen sind mindestens drei verschiedene Zeilen aus dem
Nachrichtenjahrgang 2022 belegt. Hersteller und Produkt können
unterschiedlich konstruiert werden. Bei *Boeing wächst* ist Boeing
die Firma. In *die Boeing fliegt* bleibt das zählbare Nomen für
ein Flugzeug verfügbar. Das Pluszeichen ist Teil von *Disney+*
und *Apple TV+*. Der Name mit Pluszeichen liefert keinen
zusätzlichen Nachweis für den kürzeren Namen. Die [Kontrollen](../tests/service_names.py)
prüfen auch Schreibungen wie *WhatsApp*, die bei der gewöhnlichen
Kleinschreibung für die Lexikonsuche zusammenfallen würden.

### Vergleich mit vollständiger Satzsuche

K5 brauchte bei sechs Prozessen 981 Sekunden. Von den 108 Abbrüchen
entfielen 78 auf Zeit und 30 auf Speicher. Gegenüber I2 kommen acht
Treffer aus abgeschlossenen Suchen ohne Lesart und zehn aus Abbrüchen
hinzu. Die vier weggefallenen Analysen betreffen die oben beschriebene
unzulässige Zeitangabe. Gegenüber der Referenz mit demselben ACE
kommen 46 Treffer aus Suchen ohne Lesart und 30 aus Wortlücken.
Sieben zusätzliche Treffer und sechs Verluste betreffen Ressourcenlimits.
Kein Referenztreffer ging an eine abgeschlossene Suche ohne Analyse
oder eine Wortlücke verloren. Ein Satztreffer belegt, dass es eine
Ableitung gibt. Seine linguistische Qualität ist gesondert zu prüfen.

### Adjektivpaare mit Bindestrich

In *schwarz-blaue Fahnen* und *deutsch-französische Beziehungen*
trägt nur das rechte Glied die Flexion. Die zweite Verbindung
bezeichnet eine Beziehung zwischen zwei Seiten. Die Behauptung,
sie sei sowohl deutsch als auch französisch, gibt das nicht
zuverlässig wieder. Die [Beschreibung der Kopulativkomposita](https://grammis.ids-mannheim.de/terminologie/145)
und die [Diskussion der Analyse](https://grammis.ids-mannheim.de/systematische-grammatik/1324)
motivieren die gemeinsame Formanalyse bei offener semantischer
Binnenstruktur. Die MRS führt ein Prädikat für das Paar, dessen
Argument bei attributiver Verwendung den nominalen Index teilt.

Der [Generator](../scripts/paired_adjectives.py) kombiniert
13 Farbadjektive und 92 Herkunftsbezeichnungen jeweils innerhalb
ihrer Klasse. Weitere 24 Paare wie *öffentlich-rechtlich* sind
als Ganzes verzeichnet. Bereits im Lexikon abgedeckte Verbindungen
bleiben beim bisherigen Eintrag. Die [Tokenregeln](../tmr/paired-adjectives.tdl)
ergänzen vor der Trennung am Bindestrich eine Alternative mit
denselben Positionen. Sie prüfen Großschreibung am Satzanfang und
übertragen die Endung auf einen für diesen Tokentyp reservierten
Stamm. Die reguläre Adjektivflexion prüft die Kongruenz. Zusammensetzungen
mit Leerzeichen am Bindestrich, substantivierte Farben und produktive
Steigerung sind hier nicht enthalten.

Die [Satzproben](../tests/paired_modifiers.py) prüfen auch
Prädikat und Argumentbezug, die [Generatortests](../tests/test_paired_adjectives.py)
die Klassen und Ausschlüsse. Von 16 vorab ausgewählten
Entwicklungssätzen hatten mit M2 sechs gegenüber K5 erstmals eine
Ableitung. Die getrennte Auswahl für Personenbezeichnungen, Namen
und Leerzeichen ergab in L3 zusammen 17 weitere Treffer auf 46
Eingaben. Diese gezielten Stichproben sind keine Schätzung für den
gesamten Jahrgang.

### Prüfung der Rollenformen und der Komposition

Für jede der 794 Rollenformen wurden in L3 beide
Schreibweisen im Satzrahmen *Die … kommen.* mit den Satzwurzeln
geprüft. Alle 1.588 Eingaben erhielten eine Analyse. Die getrennten
Negativtests überprüfen unter anderem Numerus und Schreibung.

Die [Auswahl der Erstglieder](../scripts/nominal_families.tsv)
enthält 20 weitere Formen. Für jede verlangte die Prüfung am
Jahrgang 2022 mindestens acht verschiedene nominale Köpfe und
insgesamt mindestens zehn Belege. Die Auswahl selbst beruht auf
der Inspektion der Entwicklungsdaten. Unterschiedliche Kasusformen
eines Kopfes reichen nicht aus. Die fünf Verbindungen *Grundschul-*,
*Musikschul-*, *Landesliga-*, *Bundespolizei-* und *Strompreis-*
unterbinden die erneute Zerlegung in zwei selbständige Erstglieder
direkt an dieser Grenze. Alternative Klammerungen mit selbständig
gespeicherten rechten Köpfen bleiben möglich. Bei *Landesmuseum*
greift weiterhin der gespeicherte Eintrag. Die [Tests](../tests/nominal_joins.py)
verlangen die Kompositionsrelation und ihre beiden Argumente.
Die Analyse als geratener Eigenname würde den Test auch dann
verletzen, wenn der Parser eine Satzlesart findet.

### Kurzwörter und Flexion

Die [IDS-Darstellung der Pluralbildung](https://grammis.ids-mannheim.de/fragen/3475)
und die [Hinweise des Duden zum Genitiv](https://www.duden.de/sprachwissen/rechtschreibregeln/abkuerzungen)
begründen die Unterscheidung von syntaktischer Kongruenz und
sichtbarer Endung. *Pkw* und *Lkw* sowie die Schreibungen in
Großbuchstaben erhalten dieselbe Flexionsklasse. Die Form ohne
Endung ist für den Numerus offen, das sichtbare *-s* bezeichnet
Genitiv Singular oder Plural. Die feminin gebrauchte *LED* hat
einen gesonderten Plural *LEDs*. Für die registrierten Kürzel
muss eine potenziell flektierte Form im Paradigma nachgewiesen
sein. Die Großschreibung im Inneren eines Wortes könnte sonst
bei *LEDn* einen neuen Namen nahelegen. Die [97 Kontrollen](../tests/vehicle_initials.py)
prüfen auch die Schreibvarianten, Dativ und die Verwendung vor
einem Bindestrich. Die Flexion des ganzen Wortes bleibt an dessen
rechtem Kopf.

### Vollständige Messung M2 und Korrekturen aus den Koordinationsproben

Die Suche über dieselben 5.000 Entwicklungssätze dauerte 1.041
Sekunden. Von 110 Abbrüchen waren 84 zeitbedingt und 26
speicherbedingt. Aus 17 Wortlücken und sechs abgeschlossenen Suchen
ohne Lesart wurden Satztreffer. Zwischen Abbrüchen und Treffern
wechselten fünf IDs in jeder Richtung. Kein Treffer von K5 wurde
zu einer abgeschlossenen Suche ohne Lesart oder einer Wortlücke.
Die Rechnung bezieht sich allein auf die Verfügbarkeit von Analysen.
Die 2.405 Treffer umfassen alle von den drei Satzwurzeln zugelassenen
Ableitungen im Sinn von mindestens einer Analyse je gezähltem Satz.

Zwei Negativkontrollen aus anderen Testgruppen deckten
Fehlkombinationen der neuen Konstruktionen auf. In *Er hat Bier und
sie Wein, getrunken.* ließ die alte Bedingung auf dem rechten Rand
eines Einschubs auch den Schlusspunkt zu. Das Merkmal für das
sichtbare Komma konnte einen offenen Wert spezifizieren. Beide
Ränder verlangen jetzt zusätzlich den positiven Interpunktionstyp
`comma_punct_min`. Bei *Heute kommt er, aber weint.* konnte
Topic-Drop die Lücke der postinitialen Konstruktion tilgen. Deren
Kopf verlangt jetzt die tatsächliche Besetzung des Vorfelds.
Beide Korrekturen sind erst in P1 enthalten.

### Skalare Nomina als selbständige Argumente

Die [Auswahl](../scripts/abstracts.tsv) mit `scalar-review` umfasst
28 Lesarten. Für sie wurden [HDT-Kontexte](../scripts/free_singular_evidence.py)
und die getrennten Belege aus den Nachrichten 2022 mit der Bedeutung
der GG-Einträge abgeglichen. Eine quantifizierbare Bedeutung allein
genügt nicht. *Er legt Wert auf Qualität* rechtfertigt beispielsweise
keine Freigabe von *Er kauft Wert*. Für *Spielraum* gilt die
Erweiterung nur für die abstrakte Lesart. Bei *Bedarf* und *Gewicht*
bleibt die Entscheidung bis zur Selektion offen, damit *bei Bedarf*
und *an Gewicht gewinnen* ihren eigenen Zugang behalten.
*Nachfrage* bleibt bis zur Trennung der ökonomischen und kommunikativen
Lesart ausgenommen. Eine generelle Freigabe blockierte die Selektion
in *auf ausdrückliche Nachfrage* und ließ in diesem Rahmen auch den
lokalen Dativ zu. Die
getrennten Material- und Bereichslesarten wurden um *Duroplast* und
*Mobilfunk* ergänzt.

Zwei frühere Negativurteile in den [Mengentests](../tests/scalar_nouns.py)
bedurften einer inhaltlichen Überprüfung. Im HDT ist *Effizienz* unter
anderem artikelloses Objekt von *suchen* und *bringen*. Der Jahrgang
2022 belegt *braucht Tempo* direkt. Beide stehen nun auch mit
*brauchen* im positiven Teil. Die Gegenproben verlangen weiterhin
die richtige Flexion und einen Artikel bei zählbaren
Singularnomina wie *Abteilung* und *Fabrik*.

In der Zwischenversion konnte der Dativ in *Er kauft teurem
Material* als separates elliptisches Empfängerargument auftreten.
Beim Kauf und Verkauf muss sich ein Empfänger im artikellosen
Singular als selbständiger nominaler Ausdruck ausweisen. Nur eine
Adjektivellipse vererbt die Schreibung an dieser Stelle. *Er kauft
dem Kleinen Material* und das präpositionale *mit teurem Material*
bleiben ebenso möglich wie elliptische Akkusativobjekte. Die
[Tests](../tests/bare_scales.py) prüfen auch die Quantifikation.
Kontrastive, kontextgestützte Einzelfälle mit einem artikellosen
elliptischen Empfänger können mit dieser Beschränkung verloren gehen.

Für *unter Therapie*, *unter Schock*, *unter Beschuss* und *unter
Bewachung* wurde die vorhandene Zustandskonstruktion im Dativ
erweitert. Die [Proben](../tests/exposure_states.py) verlangen einen
eigenen nominalen Quantor und den Bezug des zweiten Arguments von
`_unter_p_state_rel` auf genau dieses Nomen.

### Rollen mit *als*

Die [IDS-Terminologie zur Adjunktorphrase](https://grammis.ids-mannheim.de/terminologie/10)
unterscheidet den Bezug einer mit *als* angeschlossenen Gruppe von
deren interner Form. Die folgenden Beschränkungen sind eigene
Modellierungsentscheidungen. Die GG hatte *Sie arbeiten als Lehrer*
mit einem singularischen Nomen analysiert. Ein morphologisch eindeutiger
Plural wie *Ärzte* erlaubte hier keine entsprechende Analyse.

Die neue Adjunktlesart verbindet *als* mit einer gesättigten
Personenbezeichnung im Nominativ Plural. Deren Quantor stammt aus der
NP. Bei individueller Zuordnung stimmen der Numerus einer ausgewiesenen
Berufsrolle und der des Subjekts überein. Die Kontrollinformation
liegt am Ereignisindex des jeweiligen Prädikats.
Die Beschränkung reicht über die Subjektextraktion und die Verbalklammer
bis zum Infinitiv. Der Numerus des Nomens beschreibt die Rolle.
Die Zuordnung identifiziert deshalb keine vollständigen Referenzindizes
und erzwingt auch keine Genusgleichheit.

Kollektive wie *als Team* behalten die Singularlesart bei einem
pluralischen Subjekt. Bei *Sie kennen ihn als Arzt* kann dagegen das
Objekt die Rolle tragen. Dafür verwendet *kennen* wie *sehen* einen
eigenen Valenzrahmen. Die [Kontrollen](../tests/role_adjuncts.py)
prüfen auch Vergleiche, *als solcher*, Kasusformen und Zahlmerkmale
am tatsächlich verknüpften Referenten. Die Analyse deckt vorerst
keine beliebig koordinierten Rollen ab.

### Funktionsverbgefüge mit nominaler und präpositionaler Ergänzung

Die [Grammatik von Langenscheidt](https://mercaba.org/SANLUIS/IDIOMAS/Alem%C3%A1n/Langenscheidt%20-%20Deutsche%20Grammatik.pdf#page=88)
führt *Rücksicht nehmen auf* und *Bezug nehmen auf* an. Für
*Einfluss nehmen auf* vergleiche auch
[Erkundungen B2, Kapitel 6](https://schubert-verlag.de/pdf/Erkundungen_B2_LHB_gesamt.pdf#page=63).
Die GG lizenzierte *Bezug nehmen* bereits über ihren besonderen
Akkusativ für artikellose Funktionsverbgefüge. *Rücksicht* und
*Einfluss* können dagegen unabhängig davon mit Nullartikel oder
mit einem ausgedrückten Determinierer auftreten.

Die neue gemeinsame Spezifikation basiert auf dem regulären Rahmen
für Subjekt, Akkusativobjekt und Präpositionalobjekt. Die Einträge
selegieren jeweils den semantischen Schlüssel des Nomens und *auf*
mit Akkusativ. So bleiben Modifikation, Negation, Voranstellung
und Passiv zugänglich. In *Er nimmt keine Rücksicht auf Verluste.*
bindet der negative Quantor den Referenten von *Rücksicht* (ARG2).
*Verluste* füllt ARG3 des komplexen Prädikats und ist zugleich
Ergänzung der selegierten Präposition. Freie örtliche und gerichtete
Verwendungen von *auf* haben diesen Rahmen nicht.

Die Versuchsgrammatik R2 ließ *Er hat keine Rücksicht auf den Mann
genommen* über lexikalisches *haben* mit einem prädikativen Partizip
auch als *Einfluss nehmen* zu. Dabei war die ursprünglich selegierte
Objektposition schon abgebaut. Beide neuen Gefüge beschreiben
keinen Ergebniszustand ihres nominalen Bestandteils. R3 sperrt
diesen Weg über die vorhandenen Zustandsmerkmale. Die
[Regressionen](../tests/support_frames.py) prüfen auch die konkurrierenden
Prädikate und die Identität der Argumente.

### Zeitmessung und Jev im Entwicklungskorpus

P1 benötigte 1.186 Sekunden bei gleichzeitig laufenden Übersetzungen
und Tests. Gegenüber M2 gab es 14 neue Ableitungen aus *zero* und zwei
aus *limit*. 13 frühere Treffer erreichten ein Ressourcenlimit. ID 19212
wechselte von *ok* zu *zero*. M2 band hier den abschließenden Kommentar
*ehrlich gesagt* als nominales Partizip an *Schrecken*. Der Schlusspunkt
hatte die Position des zweiten Kommas besetzt. Der Kommentar braucht
eine eigene Anbindung an die Äußerung. Insgesamt waren 105 Abbrüche
zeitbedingt und 18 speicherbedingt.

[news_jev.py](../scripts/news_jev.py) stellt unter einer expliziten
Anfragegrenze mit dem Jev-Webdienst Wortart- und Hilfsverbprognosen
bereit. Bei 25 ausgewählten früheren Grenzfällen lagen vier bereits vor.
21 Anfragen dauerten zusammen 3,98 Sekunden. Lokales Abspielen auf P1
lieferte für die IDs 6212, 66728 und 26047 eine vollständige Ableitung in
insgesamt 1,415 Sekunden. Die 22 erfolglosen Vorversuche benötigten
43,134 Sekunden. Die drei zugehörigen normalen Suchläufe dauerten
zusammen 40,342 Sekunden einschließlich zweier Zeitüberschreitungen.
Damit hätte eine pauschale Vorschau in dieser Stichprobe zusätzliche
Zeit beansprucht. Die Zeiten stammen aus getrennten Durchläufen unter
Last. Sie sind kein Durchsatzvergleich für alle 5.000 Sätze.

Der Durchlauf R3 verwendete nur die drei erfolgreichen
Prognosesätze. Ein lokaler Schlüssel bindet die Wahrscheinlichkeiten
an Text, Modellbezeichnung und alle Fragen. ACE erstellt Lexikonkanten
und Ableitung bei jedem Durchlauf neu. Ein Fehlschlag, ein defekter
Cache oder eine fehlende Vorhersage löst die gewöhnliche Suche aus.
Die Vorschau hat bis zu 256 MiB und fünf Sekunden, danach bleibt der
volle reguläre Suchrahmen erhalten. Die Ergebniszeilen kennzeichnen
diesen zusätzlichen Aufwand mit `jev_ms`, `jev` und `elapsed_ms`.
Der Speicherbericht berücksichtigt bei einem Rückfall den regulären
Prozess. Die Vorschau ist beim separaten Evaluationsbestand gesperrt.

Für den Online-Schritt ist `PYTHONPATH` um den ACE-Fork zu ergänzen.
`news_jev.py ARCHIV VERZEICHNIS LAUF.jsonl --development 5000 --live
--max-requests 10 --minimum-ms 3000` würde maximal zehn potenziell
kostenpflichtige Anfragen zu den langsamsten früheren Treffern stellen.
`news_coverage.py` unterstützt `--timings` auch unabhängig von Jev.
Mit `--jev-cache VERZEICHNIS --ace-jev PFAD --sentences` verwendet es
die Dateien des gewählten Verzeichnisses ausschließlich lokal. Bei
Vergleichen sind Kalibrierung, erfolgreiche Vorschauen, Rückfälle und
ordentliche Suche getrennt auszuweisen.

R3 benötigte 1.087 Sekunden. Alle drei gespeicherten Prognosen führten
zu vollständigen ACE-Ableitungen (337, 550 und 800 ms). Elf frühere
Grenzfälle und vier zuvor erfolglose Suchen erhielten eine Analyse.
Sieben Treffer liefen in eine Ressourcengrenze. Von den insgesamt 117
Abbrüchen entfielen 89 auf die Zeit und 28 auf den Speicher. 31 frühere
Treffer wechselten von *ok* zu *zero*. Diese Gruppe zeigte ein Problem
der Numerusbindung bei asyndetischer Koordination. Die folgenden
Korrekturen sind in der Tabellenzeile R3 noch nicht enthalten.

### Maßangaben und ihr nominaler Inhalt (S5)

Im getrennten Leipziger Nachrichtenjahrgang 2022 finden sich beispielsweise
44 direkte Folgen *Euro Umsatz*, 16 *Euro Preisgeld*, 89 *Metern Höhe*,
28 *Menge Geld*, 11 *Stück Arbeit* und sieben *Jahre Garantie*.
Die Zählung benachbarter Wörter dient zur Auswahl von Kandidaten. Ob
eine Folge eine Konstituente bildet, muss die Grammatik entscheiden.

Die [Konstruktionsregeln](../mw-rules.tdl) erweitern die vorhandene
Pseudopartitiv-Analyse. Bei *fünf Euro Preisgeld* verlangt der rechte
Kopf eine Währung, bei *zwei Meter Höhe* eine Längeneinheit. Prozent
gehört zur größeren Klasse der Maße, ist aber keine Währung. Die
Selektion steht am nominalen Kopf, weshalb sie bei attributiver
Modifikation und regulärer Komposition erhalten bleibt. Das erlaubt etwa
*500 Euro Betriebsrente*. Gebundene Lesarten lizenzieren für sich keine
neuen artikellosen Argumente. In der MRS verbindet `unspec_mod_rel` den
Inhaltsreferenten als ARG1 mit der Maßangabe als ARG2.

Die [IDS-Darstellung zur Kongruenz bei Mengenangaben](https://grammis.ids-mannheim.de/fragen/29)
und die [systematische Grammatik](https://grammis.ids-mannheim.de/systematische-grammatik/1626)
motivieren die Trennung von Maß, Inhalt und verbaler Kongruenz.
*Eine Menge Kinder spielt* und *Eine Menge Kinder spielen* erhalten
je eine passende Subjektkonstruktion. Bei *eine Menge Wasser* fehlt
die entsprechende Pluralquelle. Der zweite Teil muss zum Kasus passen,
etwa in *mit einer Menge kaltem Wasser*. Eine zusätzliche Kardinalzahl
wie in *eine Menge fünf Bücher* darf keine der neuen Mengenregeln
lizenzieren. Eine unabhängige ältere Genitivanalyse kann dabei verbleiben.

Die [51 Kontraste](../tests/measure_dimensions.py) prüfen unter anderem
die Verknüpfung der Referenten und die Grenzen zwischen Dimensionen.
Die neue Konstruktion soll weder *fünf Prozent Preisgeld* noch
*einen Euro Höhe* erzeugen. Der Durchlauf R3 liegt zeitlich vor den
Maßregeln und vor der Einschränkung bei *Nachfrage*.

### Subjektkongruenz bei Satzreihung (S6)

Die erste Fassung der Rollenbindung trug das Merkmal
`--ROLE-CONTROLLER` am syntaktischen Kopf. Die asyndetische
Koordination `recursive-ev-coord` teilt die Kategorie ihrer Töchter.
Damit erzwang sie unbeabsichtigt dieselbe Person und denselben Numerus
in beiden Teilsätzen. Die mit *und* markierte Koordination blieb möglich.

Die neue Fassung verankert die Kontrollinformation am jeweiligen Ereignis.
Die bestehende gemeinsame Kategorie und die Beschränkungen bei getilgten
Subjekten bleiben erhalten. Die [Regressionen](../tests/role_adjuncts.py)
prüfen beide Reihenfolgen in *Peter schläft, die Kinder lachen* und
die lokale Rollenkongruenz in *Sie arbeiten als Ärzte, Peter schläft*.
Das Pluralsubjekt im Nachbarsatz kann *Er arbeitet als Ärzte* nicht
lizenzieren.

Für die 31 Eingaben mit dem Wechsel von *ok* in P1 zu *zero* in R3
fand S5 unter denselben Satzwurzeln keine Analyse. S6 fand für alle
31 wieder eine vollständige Ableitung (14 Sekunden und 1.536 MiB
pro Eingabe). Das ist eine gezielte Nachprüfung der verlorenen Treffer.
Die Gesamtabdeckung von S6 wurde damit noch nicht bestimmt.

### Artikellose Plurale und Maßangaben (S7)

In S6 konnte der leere Pluralartikel auch eine gebundene Lesart
wie *Verluste* in *20 Euro Verluste* sättigen. Dadurch entstanden
zusätzliche Ableitungen für *Rücksicht auf Verluste nehmen* ohne
zusätzliche Bedeutung. Der leere Pluralartikel verlangt nun wie
der sichtbare Artikel `ordinary-spec-selection`. Die besonderen
Maßlesarten verlangen `measure-spec-selection`. Die Regel bezieht
sich auf die Selektion des Nomens und gilt auch nach adjektivischer
Modifikation, etwa in *hohe Steuern*.

S7 benötigte 1.180 Sekunden für die 5.000 unveränderten Eingaben mit
denselben drei lokal gespeicherten Jev-Prognosen wie R3. Alle drei führten
zu einer ACE-Analyse. Es gab 101 Zeit- und 23 Speicherabbrüche. Im
Vergleich zu P1 wechselten zwölf Eingaben von *zero* zu *ok*, zwölf von
*limit* zu *ok* und acht von *ok* zu *limit*. Kein früherer Treffer
wechselte zu *zero* oder *lex*. Neun Wechsel von *zero* zu *limit* und
vier in Gegenrichtung ergänzen die Bilanz. Von den 16 zusätzlichen
Treffern beruhen also vier netto auf Wechseln an den Ressourcengrenzen.
Die Entwicklungsmessung prüft das Vorliegen mindestens einer Analyse.
Sie bewertet weder die bevorzugte Lesart noch die Präzision aller Lesarten.

### Einleitungen vor dem Doppelpunkt und Kopula-Ellipsen (U4)

Das [amtliche Regelwerk, § 75 E1 bis E3](https://grammis.ids-mannheim.de/rechtschreibung/6207)
beschreibt die inhaltliche Verbindung bei geringer syntaktischer Integration.
Zur Stellung vor dem Vorfeld siehe die [Beschreibung des linken Außenfelds
beim IDS](https://grammis.ids-mannheim.de/systematische-grammatik/925).
Im getrennten Leipziger Nachrichtenjahrgang 2022 (1 Million Einträge)
beginnen 235 Zeilen mit *Und:*, 208 mit *Aber:*, 195 mit *Denn:*,
134 mit *Übrigens:*, 108 mit *Immerhin:* und 53 mit *Wichtig:*,
jeweils gefolgt von einem Leerzeichen und einem Großbuchstaben.
Die entsprechenden Zahlen für *Klar ist:* und *Fakt ist:* sind 59 und 46.
Das sind orthografische Suchtreffer. Welche Anbindung zulässig ist,
entscheidet die Kombination aus Valenz, Satztyp und Zeichensetzung.

Die [neuen Regeln](../quoted-rules.tdl) unterscheiden vier Fälle.

* Ein satzinitialer Konjunktor wie *aber* behält seine lexikalische
  Relation. Deren rechter Index und rechter Handle gehören zum folgenden
  gesättigten V2-Satz. Schon die Konstruktion mit Doppelpunkt legt fest,
  welche Variante der Konjunktorprojektion genutzt wird. Eine zweite
  Ableitung allein durch die alternative Projektion entfällt.
* Für Adverbien ist die Außenposition lexikalisch lizenziert. In der
  vorhandenen GG-Semantik teilt *trotzdem* die Ereignisvariable der
  Aussage. Bei *übrigens* verbindet eine qeq-Bedingung das Skopusargument
  mit dem Satz. Die Möglichkeit einer Stellung nach dem ersten Satzglied
  wird unabhängig davon festgelegt.
* Ein evaluatives Adjektiv kann einen Sachverhalt zum Subjekt haben.
  In *Wichtig: Peter schläft.* bindet es das Label der Aussage als ARG1.
  In *Wichtig ist: Peter schläft.* bleibt die Kopula syntaktisch vorhanden.
  Die [Lexikoneinträge](../le-types.tdl) lassen daneben die Fassung mit
  *dass* zu. Ein bloßes Komma lizenziert hier keinen V2-Subjektsatz.
* Bei *Mein Eindruck ist: Peter schläft.* verlangt die Kopula ein
  Nomen mit propositionalem Inhalt. Das verhindert, dass *der Mann*
  oder das interrogative *die Frage* dieselbe Konstruktion auslösen.
  Die vorhandene Frageanalyse bleibt für *Die Frage ist: Schläft Peter?*
  verfügbar.

Für die Koordination ist die Unterscheidung zwischen Gapping und
Subjektlücken wichtig (vgl. [Höhle, Subjektlücken in Koordinationen](https://www.ling.uni-potsdam.de/~thiersch/Hoehle83.pdf)).
In *Peter war klug, Maria schön* sind beide Subjekte sichtbar.
Die [GG-Modellierung](../coord-ellipsis-types.tdl) verknüpft die zwei
vorhandenen Adjektivprädikationen über ihre Indizes und Labels. Beide
erhalten die Tempus- und Modusmerkmale der ausgesprochenen Kopula.
Die Subjekte bleiben unabhängig. In *Die Kinder sind klug, der Mann schön*
bestimmen nur *die Kinder* die sichtbare Verbform. Der erste Teil muss
eine semantisch transparente Kopula mit adjektivischem Komplement enthalten.
Ein Vollverb wie in *Peter schläft, Maria müde* genügt nicht.
Die Variante ohne Konjunktion verlangt ein tatsächlich geschriebenes Komma.
Das ist hier eine enge Abgrenzung des Regeltyps. Semikolon, Doppelpunkt,
nominale und lokale Prädikate erfordern eine gesonderte Analyse.

Die [55 Tests zu Einleitungen](../tests/detached_prefaces.py) und
[28 Tests zur Kopula](../tests/copular_gapping.py) prüfen auch Argumente,
Skopus, Tempus, Kongruenz und konkurrierende Regelpfade. Bestehende
Namens- und Nominalanalysen können etwa bei *Klein: Peter schläft.*
oder *Peter ist klug Maria schön.* weiterhin greifen. Dort prüfen die
Tests, dass die neuen Regeln keine solche Lesart erzeugen.

Eine gezielte Suche unter 271 bisherigen Problemfällen mit frühem
Doppelpunkt oder möglicher Kopula-Reihung ergab in U3 sieben Treffer,
254 erfolglose Suchen und zehn Abbrüche. Die sieben unveränderten
Eingaben (IDs 886, 7792, 22641, 22834, 39059, 69559 und 94613)
wurden mit 14 Sekunden, 1.536 MiB und Satzwurzeln erneut geprüft.
S7 fand für keine davon eine Ableitung, U4 für alle sieben.
Die Auswahl nach dem ersten Erfolg erlaubt keine Hochrechnung.

### Verwendungen von Adjektiven und gemeinsame Prädikation

Die [IDS-Darstellung zur adverbialen Verwendung von Adjektiven](https://grammis.ids-mannheim.de/progr%40mm/1575)
trennt die Wortart von der syntaktischen Funktion. Für die GG ist
entscheidend, welches Argument das Adjektiv in der jeweiligen Funktion
nimmt. In *Der Mann ist enthaltsam* trägt der Mann die Eigenschaft.
In *Er lebt enthaltsam* kann das Adjektiv die Lebensweise beschreiben
und bekommt dann den Ereignisindex von *leben* als ARG1.

Eine Suchprobe in 2.107 eigens veränderten Eingaben untersuchte die
Rolle einzelner Modifikatoren ohne abhängige Wörter. Die Auswahl
beschränkte sich auf frühere Fehlschläge mit finitem Verb und höchstens
22 annotierten Tokens. Ein initiales Adverb wurde durch *heute* ersetzt,
sonst wurde ein einzelnes Element entfernt. 96 Proben zu 89 Originalen
hatten eine Analyse. Dabei können grammatische Fehler im Ausgangssatz
verschwinden, etwa bei einer falschen Adjektivendung. Diese Proben
gehen nicht in die Abdeckung ein.

Für 16 zusätzliche prädikative Lesarten bestätigte der
[Paradigmenabgleich](../scripts/property_adjectives.py) die unflektierte
Form und alle 48 Flexionsfelder. Acht weitere prädikative Lesarten
stehen als eigenständige Entscheidungen im [Supplement](../supplement.tdl).
Für diese acht lag kein vollständiger Paradigmenbeleg nach den strengen
Kriterien des Generators vor. Im separaten Jahrgang 2022 finden sich
beispielsweise 22 Folgen *klimaneutral sein* und 19 *klimaneutral werden*.

Die Auswahl der 21 adverbialen Lesarten erfolgte getrennt. Zu den
Hinweisen gehören etwa *gebührend gefeiert* (18), *ärztlich behandelt*
(11), *aufwendig saniert* (9), *frenetisch gefeiert* (8) und *einspurig
geführt* (3). Diese Nachbarschaften sind Indizien für mögliche Lesarten.
Die Auswahl bleibt eine lexikografische Entscheidung. Ein frei
hinzutretendes Adjektiv kann unabhängig davon einen Beteiligten
beschreiben, etwa in *Er kam schwerverletzt an*. Für die ausgewählten
Bewertungen und klassifizierenden Lesarten begrenzt
`selected-property-le` diese zusätzliche Ableitung. Die [Adjektivtests](../tests/adjective_functions.py) prüfen die
semantischen Argumente und die Flexion.

Bei *Das Wetter wird warm und sonnig* teilen beide Adjektive das
Subjekt der Kopula. Die oberste Relation der AP ist die Konjunktion.
Ihr ein Subjektargument ARG1 abzuverlangen, verhinderte die Ableitung.
Die Identität entsteht jetzt über die geteilte Subjektliste und XARG.
Das Skopusargument von *werden* verweist über qeq auf die Konjunktion.
*Sehr* oder *bombig* kann die erste Eigenschaft allein oder die ganze
Koordination verstärken. Beide Skopusvarianten bleiben erhalten.

Nach einem rechts angeschlossenen V2-Satz mit *denn*, *doch* oder
V2-*weil* darf ein unmittelbar folgendes einfaches Adverb oder
sekundäres Prädikat nicht über diesen Satz hinweg an den ersten Satz
anschließen. Die [Kontrollen](../tests/coordinated_properties.py)
prüfen unter anderem, dass in *Wir lachen, denn das Wetter wird bombig
warm und sonnig* beide Eigenschaften dem Wetter zukommen. Auch
*Er kommt müde, denn er hat wenig geschlafen* bleibt möglich.

### Stammgrenzen im Präsensplural

Bei regulären Verben sind die erste und dritte Person Plural im
Präsens und der Infinitiv in den hier betrachteten Formen gleichlautend.
Zur Verteilung von *-en* und *-n* vgl. die [Konjugationsübersicht](https://deutsch.info/grammar/verbs?hl=de).
Der letzte Teil des Stamms allein erlaubt keine sichere Vorhersage.
*Feier-n* und *verschleier-n* kontrastieren mit *leer-en* und *beschwer-en*.
Die [Ausnahmetabelle](../vx-infinitive.tab) enthält die neun schon
beim Infinitiv benötigten Stammgrenzen nun auch für die Pluralregel.
Jede der beiden Regeln behält ihre eigenen syntaktischen und
morphologischen Merkmale. Die [36 Proben](../tests/plural_stems.py)
gleichen beide Tabellenbereiche ab, prüfen die finite Ableitung und
kontrollieren auch falsche Formen wie *wir feieren*. Das intransitive
*lächeln* und das Massennomen *Jubel* schließen zwei unabhängig davon
gefundene lexikalische Lücken.

### Bindestrichkomposita und Selektion durch das rechte Nomen

Das Minimalpaar *der Online-Dienst* und *drei Jahre Online-Dienst*
trennt die gewöhnliche zählbare Lesart von einer Tätigkeit, deren Dauer
man angeben kann. Im ACE-Protokoll für *Der Online-Dienst AOL ist gut.*
entfernte `preserve_stored_hyphen_head_lfr` eine der beiden lexikalischen
Kanten. Bei umgekehrter Reihenfolge blieb jeweils die andere übrig.
Die ursprüngliche Heuristik sollte zwischen *Netzwerk* und einer
zusätzlichen Zerlegung in *Netz* und *Werk* unterscheiden. Sie verglich
die vermeintliche Länge einer offenen Differenzliste semantischer
Relationen. Bei der Unifikation konnte der Filter den Listenrest
verlängern. Auch die bloße Umstellung der Schreibweise auf eine
Differenzliste änderte das beobachtete Filterverhalten nicht.

Die [Wortbildungsregel](../compound-types.tdl) führt eine geschlossene
Liste `--NN-JOINS` der tatsächlich angebauten nominalen Erstglieder.
Ein Stamm startet mit der leeren Liste, jeder Schritt stellt das
Prädikat des neuen Erstglieds voran. Der [Filter](../lfr.tdl) vergleicht
genau eine mit genau zwei Anfügungen und verlangt dasselbe äußerste
Erstglied sowie kompatible Kongruenz. So bleiben bei *Online-Dienst*
beide lexikalischen Lesarten für die Syntax verfügbar. Bei
*Peer-to-Peer-Netzwerke* wird der gespeicherte Kopf *Netzwerk*
bevorzugt. Die neue Liste gehört zu den lokalen morphologischen
Hinweisen und fügt der MRS keine Relation hinzu.

Die [Maßkonstruktionen](../le-types.tdl) verlangen für die speziellen
Dauer-, Geld-, Längen- und Portionslesarten eine entsprechende Selektion
am Kopf. Das Merkmal `--BOUND-MEASURE` gehört zur Spezifikatorselektion
und bleibt bei der Wortbildung erhalten. Ein erster Versuch nur am
Ergebnis der lexikalischen Kompositionsregel ließ noch einen zweiten
Weg über `complex-nn` bei *Kunden-Dienst* offen. Die Bedingung steht
daher an der gemeinsamen Schnittstelle für einfache und komplexe Köpfe.
In *500 Euro Betriebsrente* kann die betreffende Lesart von *Rente*
die Geldeinheit lizenzieren. *Online-Buch* liefert keine solche
Grundlage. Die Stoffmessung in *zwei Liter Wasser* bleibt unabhängig.

Die [Maßtests](../tests/measure_dimensions.py) prüfen diese
Unterscheidung auch anhand der Lexikoneinträge in den Ableitungen.
Die [Kopftests](../tests/nominal_heads.py) verlangen die richtigen
semantischen Relationen für die Wortteile.

Die Kontrolle mit *fünf Meter roten Stoff* zeigte eine Lücke der
verschärften Selektion. Ein Längenmaß kann sowohl eine abstrakte
Dimension wie *Höhe* als auch eine Menge kontinuierlichen Materials
angeben. `length-material-le` teilt die Längenskala mit der ersten
Lesart und behält die semantische Sorte `substance`. Acht lexikalische
Köpfe erhalten diese Verwendung als Meterware. Die Lesart setzt ein
passendes Maß voraus. Die Stofflesart von *Wein* genügt dafür nicht.

Die Kasusprobe benutzt *Er hat fünf Meter roten Stoff* gegenüber
*\*Er hat fünf Meter roter Stoff*. Bei *Sie* im Vorfeld wäre auch
ein Akkusativobjekt denkbar. Tatsächlich verknüpft ACE in diesem
Gegenversuch *Stoff* mit ARG1 und *sie* mit ARG2 von *haben*.
Die unplausible Rollenverteilung ist kein Beleg für falsche Flexion.

### Gezielter Vergleich der Entwicklungsversion V9 mit S7

Die Teilmenge umfasst 41 unveränderte Eingaben mit den untersuchten
Adjektiven und Adverbien, neun mit den überprüften Stammformen oder
Lexemen und die sieben bereits ausgewählten Fälle zur Interpunktion
und Kopula. Bei identischen Satzwurzeln und Ressourcengrenzen erhielten
14, eine beziehungsweise sieben zuvor erfolglose Eingaben eine Analyse.
Alle sechs früheren Treffer blieben erhalten. Die 22 zusätzlichen
Treffer in dieser gezielten Auswahl von 57 Eingaben erlauben keine
Aussage über die Nettoänderung im gesamten Entwicklungskorpus.

Mit demselben V9-Abbild bestanden 46 Testgruppen mit 7.682 Eingaben.
Die zunächst mehrdeutige Kasusprobe in der 47. Gruppe wurde wie oben
beschrieben präzisiert. Der separate Wiederholungslauf dieser Gruppe
bestand alle 75 Eingaben. Damit wurden insgesamt 7.757 Eingaben in
den ausgewählten Testgruppen geprüft. Hinzu kommen 2.545 erfolgreiche
lexikalische Proben und die zweisprachigen Prüfungen des Glossars und
der 3.087 aktiven Regelbeschreibungen.

### Vollvergleich V9 mit S7

V9 erreichte bei 5.000 unveränderten Leipziger Entwicklungssätzen
2.459 Treffer (49,18 %), 2.109 abgeschlossene Suchen ohne Treffer,
332 lexikalische Lücken und 100 Abbrüche (72 Zeit, 28 Speicher).
Der Lauf dauerte 964 Sekunden mit sechs Prozessen, 14 Sekunden und
1.536 MiB pro Suche, Satzwurzeln und drei lokal gespeicherten
Jev-Prognosen. Alle drei führten zu einer ACE-Ableitung. Parallel
liefen zeitweise andere Entwicklungsarbeiten. Die Laufzeit ist daher
kein isolierter Geschwindigkeitsvergleich.

Von den 36 zusätzlichen Treffern gegenüber S7 entfallen netto 13 auf
Ressourcengrenzen. 16 frühere Abbrüche erhielten eine Analyse, drei
Treffer brachen ab. Weitere 13 wechselten von Abbruch zu erfolgloser
Suche und zwei in Gegenrichtung. 24 abgeschlossene Suchen ohne Treffer
wurden erfolgreich. Bei der einzigen Änderung von Erfolg zu
erfolgloser Suche (58960) verband S7 `generic_year` mit *Bit* über
`duration-subject`. Die Zahl 512 bezeichnet hier eine Datenmenge.
Die frühere Analyse lieferte den falschen semantischen Bezug.

### Mehrgliedrige Benennungen und Ortsattribute

Die [amtlichen Regeln §§ 60 und 61](https://grammis.ids-mannheim.de/rechtschreibung/6195)
trennen die Großschreibung innerhalb von Eigennamen von Ableitungen
auf *-er*. Die [unflektierte Herkunftsangabe](https://grammis.ids-mannheim.de/progr%40mm/6760)
in *an der Flatschacher Straße* kann auch ein anderes Bezugsnomen
modifizieren. Die [Ortsliste](../scripts/place_adjectives.py) liefert
dafür einzelne Ableitungen. Dagegen teilen sich die beiden flektierten
Attribute in *dem Internationalen Olympischen Komitee* Kasus und
schwache Deklination mit der nominalen Projektion.

Der [Generator](../scripts/institution_names.py) bündelt die Formen
einer konventionellen Bezeichnung unter einem semantischen Namen.
Neu sind Paradigmen mit einer unveränderten nachgestellten Bezeichnung.
Zu *die Islamische Republik Iran* gehört *der Islamischen Republik Iran*.
Beim betreffenden Namen wird nur das Adjektiv flektiert. Die zulässigen
Kombinationen sind lexikalisch erfasst, unter anderem nach dem
[Staatenverzeichnis des Auswärtigen Amts](https://www.auswaertiges-amt.de/resource/blob/199312/b34fbd2b59a83642cd38b6d5ac6027f9/staatennamen-data.pdf).
Die [Tests](../tests/declined_names.py) prüfen für jede erzeugte Form
den semantischen Namen und testen zusätzlich falsche Binnenflexion,
Schreibung und nicht lizenzierte Kombinationen.

### Kopula und Passiv bei ausgelassenem finitem Verb

Die Analyse knüpft an die Unterscheidung von Koordinationsellipsen
bei [Höhle](https://www.ling.uni-potsdam.de/~thiersch/Hoehle83.pdf)
an. Die folgende konkrete Modellierung ist eine Hypothese dieses
Forks. Die Parallelität betrifft die grammatische Funktion der
[Prädikative](https://grammis.ids-mannheim.de/vggf/2281). In *Der Streit
war heftig, der Anlass ein Schornstein* ist das erste eine Adjektivphrase
und das zweite eine Nominalphrase im Nominativ. Die zweite Prädikation
übernimmt Tempus und Modus. Eine Adjektivphrase liefert ihre eigene
Relation. Beim nominalen Prädikativ führt die Konstruktion die fehlende
Identitätsrelation ein. Die reguläre Valenz von `copula-id-lex-synsem`
prüft beide Nominalgruppen. Die unbetonte Proform *es* reicht allein
als kontrastierendes Prädikatsnomen in der Ellipse nicht aus.

Beim persönlichen Vorgangspassiv liefern beide Partizipien bereits
eine Relation. In *Das Buch wurde gestern gelesen und der Film heute
verkauft* ist das Buch der gelesene Gegenstand, der Film der verkaufte.
Dafür teilt die Konstruktion nur die temporalen und modalen Merkmale.
Beide Ereignisse, ihre impliziten Handelnden und die Patienten bleiben
getrennt. Die ausgedrückte finite Form kongruiert mit dem ersten
Subjekt. Jedes Partizip verlangt sein eigenes Nominativsubjekt und eine
gesättigte Komplementliste. Die [Passivproben](../tests/passive_gapping.py)
und [Kopulaproben](../tests/copular_gapping.py) kontrollieren unter
anderem die Argumente in der MRS. Die eigenständige Ableitung von
*Das Buch wurde gelesen der Film verkauft* mit `werd-kopula-np` und
sekundärer Prädikation war bereits in V9 vorhanden. Die Passivregel
darf sie ohne Trennzeichen nicht zusätzlich lizenzieren.

### Zahlwörter und Bezugsgrößen

Die Präpositionen [je](https://grammis.ids-mannheim.de/praepositionen/299650)
und [pro](https://grammis.ids-mannheim.de/praepositionen/299676)
können eine gezählte Bezugsgröße einführen. In *drei Euro je zwei Kinder*
verbindet die Präposition die Euro mit der Kindergruppe. Ein Akkusativ
oder Dativ ist möglich. Die zusätzliche Valenz verlangt eine explizite
Kardinalzahl und eine artikellose Pluralgruppe. Ob die Zahl in Ziffern
oder als Wort erscheint, spielt dabei keine Rolle. Das distributive
*je* in *Sie bezahlen je drei Euro* hat dagegen Skopus über die Zahl.
Ein bereits distributiv modifizierter Ausdruck darf nicht als zweite
Bezugsgröße direkt hinter *je* auftreten.

Für [Bit](https://www.duden.de/rechtschreibung/Bit_Einheit) tritt
neben den regulären Plural *Bits* die unveränderte Einheitenform mit
Zahlwort. Die Forderung nach einer Zahl gilt auch unter dem Artikel
(*die 512 Bit*). Die reguläre Pluralform ist unabhängig davon verfügbar.
Vgl. auch die [IDS-Darstellung zum Plural von Maßeinheiten](https://grammis.ids-mannheim.de/fragen/14).

Die [Genitivregel](https://www.duden.de/sprachwissen/sprachratgeber/Die-Genitivregel)
verlangt bei den hier betrachteten Genitivattributen eine sichtbare
Kasusmarkierung. Das bloße Pluralnomen liefert dafür keinen Exponenten.
Die reguläre Kardinalflexion übernimmt `--GEN-ATTR` vom
modifizierten Nominal. Nur bei der Anfügung der Zahl gelangt der Wert
über `--CARD-GEN` auf `--BARE-CARD-GEN` der resultierenden Projektion. Dadurch bleibt
*der Preis fünf alter Bücher* möglich. *Der Preis fünf Bücher* fehlt die
Markierung. Ein Artikel oder die besondere Flexion von *zweier* und
*dreier* hat einen eigenen Lizenzierungsweg. Die distributive Partikel
erbt die Markierung der Kardinalzahl. Bei *der Preis je zwei Computer*
bleibt die Lesart als Präpositionalphrase verfügbar. Die
[Genitivproben](../tests/genitive_projection.py) und die
[Proben für Bezugsgrößen](../tests/rate_phrases.py) unterscheiden diese
Strukturen auch dann, wenn der Gesamtsatz analysierbar ist.

In der Entwicklungsprobe 58960 brach das vollständige Auspacken vor
dieser Änderung bei 1.422 Ableitungen an der Speichergrenze von
1.536 MiB ab. Danach endete derselbe Aufruf regulär nach 264
Ableitungen, darunter keine mit `n-mod-gen-np`. Die übrige
Mehrdeutigkeit umfasst mehrere lexikalische Analysen von *Sekunden*,
*weitere* und *abgegriffenen*, konkurrierende Anschlüsse von *an Daten*
und Ellipsen. Die Zahl der Ableitungen ist keine Zählung plausibler
Bedeutungen.

Der Geltungsbereich ist wichtig. In Entwicklungsfassung W9 war
`--BARE-CARD-GEN` bereits am lexikalischen Nomen festgelegt.
Das schloss in Satz 32892 *die Zahl der Männer und Frauen* aus.
Der zweite Teil teilt den Artikel mit dem ersten. Er muss den Genitiv
nicht nochmals sichtbar ausdrücken. Die korrigierte Analyse lässt den
Wert für das bloße Zweitglied offen. Ein Bindestrich in einem
Doppelnamen ist weiterhin kein Genitivzeichen. Bindestrichkomposita
können auch für eine anschließende Zahl keine Flexion bereitstellen.

### Umlaut und Bedeutung bei Substantiven

Die GG trennt die lexikalische Entscheidung für den Umlaut von der
lautlichen Entsprechung am Stamm und der Numerus- und Kasusendung.
Vgl. [IDS, Vokalwechsel und Affigierung](https://grammis.ids-mannheim.de/systematische-grammatik/2783).
Beim Abgleich der vorhandenen Klassen mit dem deutschen Wörterbuch
fehlten unter anderem *Gräben*, *Schnäbel*, *Frösche* und *Kälber*.
Die Ergänzungen an `nx-umlaut_infl_rule` setzen weiterhin `U +`
voraus. Damit erhalten auch komplexe Stämme wie *Rehkalb* die
Alternation. Das Pluralzeichen und das Dativsuffix bestimmen jeweils
die bestehenden Regeln. Die [Proben](../tests/umlaut_plurals.py)
kontrollieren die Produkte in zwei Kasus und die homonyme
Ortslesart von *Gräben*. Unbekannte Großschreibungen können unter
einem Artikel weiterhin eine von der Substantivflexion unabhängige
Namensanalyse erhalten. Bei den Gegenproben mit Zahlwort ist diese
Ausweichanalyse ausgeschlossen.

Bei *Bank* ist die Wahl des Plurals an das Lexem gebunden
([IDS zu Homonymie und Pluralvarianten](https://grammis.ids-mannheim.de/fragen/16)).
Für Geldinstitute und Sammelstellen ist es *Banken*, für Sitzmöbel
und Arbeitstische *Bänke*. Die zusammengesetzten Lexeme erben die
entsprechende Klasse. In *Bankenstadt* trägt das Erstglied das
Prädikat des Geldinstituts. *Datenbank* ist bereits als Wort mit
eigener Bedeutung vorhanden. Die Grenze nach *Daten* bleibt deshalb
auch beim pluralischen Kopf für eine neue Zerlegung gesperrt.

### Doppelorte und Genitivkontrolle

Bei Ortsnamen mit Bindestrich verlangt die GG einen vollständigen
Eintrag aus dem Ortsverzeichnis. Zwei unabhängig mögliche Ortsnamen
lassen sich hier nicht frei kombinieren. Die beiden Teile tragen
nach der Tokenaufteilung denselben Startoffset. Diese Identität
verhindert ein zusätzliches Leerzeichen nach dem Bindestrich.
Der rechte Rand darf Satzzeichen einschließen. Im Entwicklungslauf
X5 bestanden alle 1.602 Einträge die Inventarprüfung.

W9 erreichte 2.458 von 5.000 Sätzen (49,16 %), mit 2.091 abgeschlossenen
Suchen ohne Treffer, 332 lexikalischen Ausfällen und 119 Abbrüchen.
Während dieses Laufs liefen auch Grammatikbauten. Unter den Abbrüchen
waren 96 Zeit- und 23 Speichergrenzen. Gegenüber V9 wechselten 17
erfolglose Suchen zu Treffern, vier Treffer gingen bei abgeschlossener
Suche verloren. X5 gewann in der Nachprüfung alle vier zurück und
erhielt die 17 neuen Treffer. Solche Nachprüfungen ersetzen keinen
Gesamtlauf.

### Rektion, Zeitintervalle und Ursachen

Für [binnen](https://grammis.ids-mannheim.de/praepositionen/299627)
sind Dativ und Genitiv möglich. Die temporale Lesart verlangt einen
zeitlichen Index. Bei [entgegen](https://grammis.ids-mannheim.de/praepositionen/299320)
ist der Dativ regulär, die zusätzliche Genitivvariante ist an den
Plural gebunden. Die Verbpartikel behält ihren eigenen Eintrag.

In *vor knapp einem halben Jahr* liefert der flektierte unbestimmte
Artikel die Einheit eins. Das Skalenadverb bezieht sich auf die
Zeitgröße der NP. Die äußere Präposition regiert weiterhin deren
Kasus. Der Zusatzweg verlangt einen Zeitmaßkopf, eine gesättigte NP
und genau eine Approximation. Weder *knapp einem Mann* noch *knapp
dem Jahr* erfüllen die Bedingungen. Die Richtungsergänzung von *vor*
und die Ausklammerung einer bloßen approximierten Zeitdauer werden
auf diesem Weg ausgeschlossen. Sonst kann die Partikel in *vorkommen*
eine falsch flektierte PP verdecken. Das ist eine konservative
Beschränkung der neuen Analyse im unmarkierten Nachfeld. Prosodisch
abgesetzte Nachträge brauchen eine eigene Untersuchung.

Bei *wegen Einsturzgefahr* ist der Kopf bereits als Lexem gespeichert.
Die Konstruktion selektiert die belegten Gefahr-Prädikate im Singular,
ohne den Artikelausfall auf beliebige Personen oder Gegenstände
auszudehnen. Der Test gleicht die Selektion mit dem Lexikon ab.
*Bis zuletzt* und *tags darauf* sind feste Zeitangaben.

### Tätigkeiten, Rollen und Tageszeiten

Das [Valenzwörterbuch des IDS](https://grammis.ids-mannheim.de/verbvalenz/400461)
unterscheidet das Waschen eines Gegenstands oder einer Person
von [der eigenen Körperpflege](https://grammis.ids-mannheim.de/verbs/view/400462/1).
Die GG leitet die Verwendung mit gebundenem Objekt aus dem transitiven
Rahmen ab. Für *ich dusche* steht daneben ein intransitiver Rahmen
ohne zusätzliches Patientenargument. Das Lexikon unterscheidet die
beiden Rahmen durch ihre Stelligkeit. Die zweite, unpersönliche
Wörterbuchbedeutung für starken Regen gehört zu keinem dieser Rahmen.

Die geprüften Lesarten in `scripts/wiktionary.py` beziehen sich auf
den dort angegebenen Wörterbuchstand. Die Zuordnung bleibt an
Lemma und Lesart gebunden. Bei *duschen, bügeln, schrubben* und
*kämmen* kann der betroffene Gegenstand auch eine Fläche sein.
Die gemeinsame Sortenbeschränkung erfasst Menschen, Dinge und
räumliche Gegenstände wie einen Boden. Reine Zeitangaben scheiden aus.

*Jeden Morgen*, *jeden Abend* und *jede Nacht* sind
[Temporaladverbialia](https://grammis.ids-mannheim.de/systematische-grammatik/1318).
Der distributive Quantor bindet den Index der Tageszeit. Der
Akkusativ gehört hier zum Adverbial. Bei *sie duscht jeden Morgen
das Kind* ist nur *das Kind* das Objekt. Die Familien für messbare
Dauer und wiederkehrende Tageszeiten bleiben getrennt.

Die Klassifikation der Tätigkeits- und Berufsbezeichnungen verwendet
die Personenlesart des Lexikons und die unabhängig geprüfte Liste
der Berufs- und Funktionsbezeichnungen. Für die geprüften Einträge
gilt die bestehende Beschränkung des artikellosen Rollenprädikats.
Sie erlaubt *er ist passionierter Radfahrer*. Ein gewöhnliches
Akkusativobjekt wie *er sieht einen passionierten Radfahrer*
behält seinen Artikel. Eine Bewertung wie *ein guter Radfahrer*
folgt der bisherigen Regel für klassifizierende und bewertende Attribute.

Die Flexion von *dutzende*, *dutzender* und *dutzenden* folgt
dem Paradigma der unbestimmten Mengenangaben. Für die Groß- und
Kleinschreibung gilt [§ 58 E5](https://grammis.ids-mannheim.de/rechtschreibung/D).
Die feste Maßeinheit *Dutzend* bleibt lexikalisch getrennt.
Bei *in Betrieb gehen* und *außer Betrieb gehen* selektiert das
Verb die jeweilige Präposition und den lexikalischen Kopf.

### Fragender Artikel und Verbflexion

Die Analyse folgt der Beschreibung des [W-Artikels beim IDS](https://grammis.ids-mannheim.de/systematische-grammatik/376).
In *Was für einem Kind hilft sie?* regiert *helfen* den Dativ der
gesamten Nominalphrase. Das innere *für* regiert hier keinen eigenen
Akkusativ. Im Singular realisiert das letzte Glied die Flexion von
*ein*. Auch das endungslose *ein* braucht die reguläre Nullflexion,
damit die Grammatik den Kasus prüft. Die Pluralvariante verlangt einen
pluralischen Kopf und enthält kein *ein*. Beide Varianten verwenden
die Fragevariable und den Quantor `wh_q_rel` der GG. Eine explizite
semantische Unterscheidung von Auswahlfrage und Frage nach einer Art
steht damit noch aus. Die Einträge betreffen zusammenhängende
Ausdrücke. Die diskontinuierliche Form *Was hat er für Bücher?*
braucht eine gesonderte Analyse.

Der Vergleich der Verbeinträge mit den Flexionsangaben des
Wiktionary-Schnappschusses trennt drei Fehlerquellen. Ein gespeicherter
Infinitiv an der Stammposition blockierte etwa *beherzigt*. Bei
*erdulden* verlangt der Stamm *erduld* eine Endung mit Schwa.
Unabhängig davon benötigen *erduldet* und *gedroht* unterschiedliche
Partizipklassen. Die Prüfung erfolgt pro Lexikoneintrag, weil ein
zweiter Valenzrahmen desselben Lemmas eine falsche Form verdecken kann.
Die Tests in `tests/lexical_contrasts.py` verbinden die Kontrolle der
Stämme und Partizipklassen mit Satzproben und ungrammatischen Formen.

Die Tätigkeit *surfen* mit *haben* steht neben dem bereits vorhandenen
Bewegungsverb mit *sein*. Für *gehorchen* mit und ohne Dativ sowie
*verwetten* mit Einsatz und mit zusätzlichem Inhaltsargument gibt es
getrennte Stellenpläne. Der intransitive Gebrauch von *zustechen*
verwendet die vorhandene trennbare Partikel und den starken Stamm.

### Genus und Vorfeld

Die Genusprüfung nutzt Artikel und Kongruenz als Suchhinweis und
gleicht die Kandidaten mit dem Wörterbuch ab. *Der Kombi* bezeichnet
einen Wagen, *die Kombi* eine Kombination. Die beiden Lexeme haben
getrennte Prädikate und Genitivformen. Bei
[Prospekt](https://www.duden.de/rechtschreibung/Prospekt) und
[Bauteil](https://www.duden.de/rechtschreibung/Bauteil_Einzelteil)
teilt sich ein Genusverbund die in beiden Genera gleich lautenden
Pluralformen. Die Lesarten der [Gebäudeplanung](https://www.duden.de/rechtschreibung/Bauteil_Gebaeudeteil)
und der Technik sind semantisch noch zusammengefasst.
[Wegstrecke](https://www.duden.de/rechtschreibung/Wegstrecke) erhält
die feminine Flexion mit Plural auf *-n*.

Die festen Adverbgruppen *immer wieder* und *kurz darauf* können
gemeinsam das Vorfeld besetzen. Die geschlossene Liste enthält auch
räumliche Kontraste wie *gleich daneben*. Die Gruppe erhält jeweils
ein gemeinsames Prädikat. Freie Modifikation und selbständige PP-
Analysen bleiben möglich. *Mit dabei* behält die prädikative Funktion
von *dabei*. Diese Einträge erlauben keine beliebigen Folgen zweier
Adverbien im Vorfeld.

### Stand Z3 am 1. Januar 2027

Der Entwicklungsstand nach dem Tag GG 1338 erreicht **2.529 von 5.000
Sätzen (50,58 %)**. Der Tag selbst enthält die jüngsten Änderungen
an Flexion und Frageartikeln noch nicht. Die Abdeckung misst, ob ACE
eine Satzanalyse findet. Sie misst weder die Richtigkeit der ersten
Lesart noch die Abdeckung der unabhängigen Prüfhälfte.

| Ergebnis im vollständigen Lauf | V9 | Z3 |
|---|---:|---:|
| Mindestens eine Satzanalyse | 2.459 | 2.529 |
| Suche ohne Treffer abgeschlossen | 2.109 | 2.043 |
| Lexikalische Lücke | 332 | 331 |
| Ressourcengrenze | 100 | 97 |
| Summe | 5.000 | 5.000 |

Der Vergleich mit `scripts/news_changes.py` prüfte alle IDs in der
vorgegebenen Reihenfolge und die drei Satzstartsymbole. Die Stichprobe
enthält 5.000 verschiedene IDs. Die Oberflächen blieben unverändert.
Die GG lief mit `strictpunct`, sechs Prozessen, 14 Sekunden pro Satz
und 1.536 MiB für jede der beiden ACE-Speichergrenzen. Die Laufzeit
betrug 913 Sekunden. 64 Zeit- und 33 Speicherabbrüche bleiben im
Nenner. Drei lokal gespeicherte Jev-Prognosen lieferten eine durch
ACE bestätigte Analyse.

65 abgeschlossene Suchen ohne Analyse wurden zu Treffern, sechs
frühere Abbrüche ebenfalls. Kein früherer Treffer ging in eine
lexikalische Lücke oder eine abgeschlossene erfolglose Suche über.
Bei ID 46480 überschritt ACE wie bereits bei W9 die Speichergrenze
beim Entpacken. Der Einzelversuch reproduzierte den Abbruch und
änderte die Messung nicht. Vier erfolglose Suchen erreichten nun
eine Grenze, zwei frühere Abbrüche blieben nach vollständiger Suche
ohne Treffer. Eine frühere Wortlücke wurde zu einer abgeschlossenen
Suche ohne Treffer.

**Qualitätskontrolle.** Sechs gezielte Testsuiten mit zusammen 666
Eingaben bestanden, darunter 97 neue Satzproben. Die Stammkontrolle
prüft zusätzlich 35 Verbparadigmen. Bei der Sichtung neuer Treffer
waren drei der bevorzugten Analysen fraglich. ID 14293 verbindet eine
Klammergruppe mit der Ortsliste. ID 71799 behandelt den Artikel vor
der Amtsbezeichnung als eigenständiges Pronomen. In ID 20242 wählt
ACE für eine politische Farbbezeichnung die Namensanalyse und für
*bewegen* eine fragliche Bedeutungsvariante. Diese Ableitungen
belegen die intendierte Lesart nicht. Zieht man vorsichtshalber
diese drei Fälle, die sechs Treffer aus früheren Abbrüchen und die
drei Jev-Treffer ab, verbleiben 2.517 von 5.000 (50,34 %).
Das ist eine Sensitivitätsrechnung zur Abdeckung. Eine manuelle
Validierung aller Lesarten steht aus.

Der vollständige Lauf und die Prüfung lassen sich mit den lokalen
Ressourcen und dem zum ACE-Build passenden Jev-Cache wiederholen.

```sh
PYTHONPATH=../ace-fork:scripts python3 scripts/news_coverage.py \
  "$ARCHIVE" "$IMAGE" "$RESULT" --ace ../ace-fork/build/ace \
  --development 5000 --workers 6 --timeout 14 --memory 1536 \
  --sentences --report-memory --timings --jev-cache "$JEV_CACHE" \
  --ace-jev ../ace-fork/build/ace-jev
python3 scripts/news_changes.py "$ARCHIVE" "$V9_RESULT" "$RESULT"
```


### Satzgrenzen innerhalb direkter Rede

Bei der Eingabe einzelner Sätze können Anfang und Ende derselben Rede
auf verschiedene Eingaben fallen. So lässt sich der Text
`Sie sagt: „Er schläft. Morgen kommt er wieder.“` nach dem ersten
Punkt teilen. Für die Verteilung von Punkt, Fragezeichen, Ausrufezeichen
und Komma gilt [§ 79 des amtlichen Regelwerks](https://grammis.ids-mannheim.de/rechtschreibung/6211).
Die folgende Annahme über den fehlenden Kontext ist eine Entscheidung
der GG für die Analyse einzelner Sätze.

* `„Er schläft.` und `Morgen kommt er wieder.“` haben eine vollständige
  finite Satzprojektion. Die Randregeln übernehmen deren SYNSEM und
  Satzzeichen. Das offene Ende liegt außerhalb der Eingabe. Die Regel
  gilt nur für die gesamte Eingabe, auch bei Fragen und Aufforderungen.
* In `Sie sagt: „Er schläft.` bilden Doppelpunkt und öffnendes Zeichen
  einen Marker mit gemeinsamer Quellspanne. Die Tokenisierung prüft,
  ob links und rechts davon jeweils eine gerade Anzahl weiterer
  Anführungszeichen steht. Die Grammatik prüft die tatsächlichen Paare
  und die Valenz. Die eigenständige Ankündigung mit `announcement_rel`
  bleibt von der Ergänzung eines Verbs des Sagens zu unterscheiden.
* In `Morgen kommt er wieder“, sagt sie.` schließt das Zitat vor dem
  Komma. Die Konstruktion für den Begleitsatz bindet den Inhalt der Rede
  an das Mitteilungsverb. Der Punkt der Aussage entfällt. In
  `Wann kommt er?“, fragt sie.` bleibt das Fragezeichen erhalten.

Die Regeln setzen kein unsichtbares Lexem ein. Für ein offenes
Anführungszeichen an einem Nomen wie in `Er liest „Faust.` fehlt eine
solche Satzgrenze. Bei `Er liest „Faust“.“` gehört das innere Paar zum
Titel. Die [Regressionstests](../tests/continued_quotes.py) kontrollieren
außerdem die Satzart, die semantische Verknüpfung und die Richtung
der Zeichen. Ohne Nachbarsätze bleibt unentscheidbar, ob das Gegenstück
im Dokument tatsächlich vorhanden ist.

#### Gezielte Kontrolle im Leipziger Entwicklungskorpus

Im festen Ausschnitt von 5.000 Sätzen (Nachrichten 2023, Stand GG 1339)
enthalten 239 Eingaben eine ungerade Zahl von Zeichen aus `„“”«»"`.
Die Auswahl anhand des Originaltexts ist unabhängig vom Parsergebnis.
Die Satzstartsymbole, 14 Sekunden und 1.536 MiB blieben erhalten.
Im direkten ACE-Lauf gelangen 100 der 222 zuvor ergebnislosen Eingaben
und eine von zwei zuvor am Ressourcenlimit gescheiterten Eingaben.
Die 15 lexikalischen Fehlschläge blieben bestehen. Die zusätzliche
Behandlung von Auslassungspunkten vor dem Schlusszeichen betrifft
keinen Satz dieser Stichprobe. In einer getrennten Gegenprobe blieben
alle 188 vorher erfolgreichen Eingaben mit doppelten Anführungszeichen
analysierbar. Geprüft ist jeweils die Existenz einer Satzanalyse.
Die Teilmessung ersetzt weder eine inhaltliche Bewertung jeder Lesart
noch eine erneute Gesamtmessung mit Jev.

### Satzreihe mit selbstständiger Hilfsverbwahl

In *Nach wenigen Kilometern bleibt der alte Rasenmäher liegen, beide
werden nach Hause gebracht.* sind beide Teilsätze eigenständig. Die
[Beschreibung der Satzreihe beim IDS](https://grammis.ids-mannheim.de/sgt/2253)
begründet die Unterscheidung zwischen diesen Teilsätzen und einer
Reihung von Verbgruppen mit gemeinsamen Ergänzungen.

GG 1340 erkannte beide Sätze für sich. Im Kontrollpaar *Der Mann
bleibt liegen, sie werden gesehen.* meldete ACE beim Zusammenbau
den Konflikt `SYNSEM.LOC.CAT.HEAD.AUX` zwischen Plus und Minus.
Die alte Regel für die Reihung ohne Konjunktion identifizierte die
gesamte Kategorie beider Töchter. So musste die Eigenschaft des
finiten Vollverbs auch auf das Passivhilfsverb zutreffen. Mit *und*
war die Hilfsverbwahl bei vollständigen Teilsätzen bereits lokal.

Die neue Fassung trennt die beiden Domänen anhand der Verbstellung.
In `recursive-ev-coord` haben beide Töchter einen finiten Kopf in
Anfangsstellung, V2 und leere Listen für SUBJ, SUBCAT, VCOMP und UCOMPS.
Das linke Konjunkt liefert die Kategorie der Gesamtphrase. Das rechte
behält seine eigene Kategorie und sein externes Argument. Die beiden
Ereignisindizes und Labels bleiben in `implicit_coord_rel` zugänglich.
Das Zahlwort *beide* liefert den Referenten für das zweite Argument
von *bringen*. Seine anaphorische Auflösung ist eine Diskursfrage.

Bei `recursive-dependent-ev-coord` und den nichtfiniten Reihungen
bleiben vollständige Kategoriegleichheit und geteiltes XARG erhalten.
Die Bedingungen für nichtlokale Abhängigkeiten, ausgelassene Subjekte,
Satzzeichen und Diskursgrenzen gelten weiterhin. Die
[Kontrasttests](../tests/complete_conjuncts.py) prüfen auch vertauschte
Reihenfolge, Modalverben, Passiv, Perfekt, die beiden Lesarten von
*nach Hause*, falsche Kongruenz und unvollständige Verbkomplexe.

Für die Gegenprobe wurden aus den festen 5.000 Entwicklungssätzen
376 Eingaben mit mindestens zwei als finit markierten Verben und einem
Komma oder Semikolon dazwischen ausgewählt. Rechts folgte im Abstand
von zwei bis sechs Token ein finites Verb. Eingaben mit bekannter
Wortlücke und Grenzen unmittelbar vor Konjunktion oder Relativpronomen
blieben bei dieser Diagnose außen vor. Der Vergleich verwendet Z3 und
die separat bestätigten Zitatfälle aus GG 1340. Im direkten ACE-Lauf
blieben 163 frühere Treffer erhalten. Bei den IDs 40623, 17503, 23705
und 34604 lagen erstmals Analysen mit `recursive-ev-coord` und
`implicit_coord_rel` vor. ID 65962 war zuvor am Zeitlimit gescheitert
und zählt deshalb nicht als sicherer Grammatikgewinn. Die Zuordnung
der Ereignisse und Teilnehmer wurde für den Rasenmäher-Satz in allen
drei Analysen des lokalen Explorers geprüft. Die Kontrolle prüft keine
Vollständigkeit der Lesarten für den gesamten Korpus.

### Ortsnamen, Attribute und lexikalische Paradigmen

Bei *Hamburg-Rahlstedt* wird das linke Stück vor dem Bindestrich
vom Tokenizer getrennt. Die Grammatik verlangt zwei Teile desselben
orthografischen Wortes und gibt in der MRS den vollständigen Namen
aus. Wie bei *Dessau-Roßlau* steht die Form im Ortsverzeichnis unter
den Nebenformen. Die ältere Prüfung fester Namen suchte beim ersten
Wort nach einer ununterbrochenen Buchstabenfolge.

Die [Erweiterung des Ortsverzeichnisses](../scripts/news_districts.txt)
verlangt eine manuell geprüfte Gesamtform und Belege in mindestens
zwei verschiedenen Sätzen des Leipziger Nachrichtenkorpus von 2022.
Die [Prüfung](../scripts/news_districts.py) sucht zusätzlich in GeoNames
nach der Gesamtform oder nach einem Ort und einem Ortsteil mit
übereinstimmenden Verwaltungsschlüsseln. Diese zweite Evidenz trägt
allein keine Aussage über eine amtliche Bezeichnung. Die geprüfte
Liste ist geschlossen. Eine beliebige Kombination zweier Ortsnamen
bleibt ausgeschlossen. Von 77 geprüften Formen ergänzen 69 das Lexikon.
Die Quellen und Lizenzen der Ortsdaten bleiben die des
[GeoNames-Generators](../scripts/multiword_places.py).

Die 22 weiteren festen Namen und Bezeichnungen durchlaufen die
bereits bestehende [Belegprüfung](../scripts/fixed_names.py) an
mindestens drei verschiedenen Sätzen desselben unabhängigen Jahrgangs.
Artikelgebrauch, Numerus und semantische Sorte sind gesonderte
lexikalische Entscheidungen. Für 17 weitere Familiennamen wurde die
Schreibweise gegen das [Wikidata-Namensregister](https://names.toolforge.org/)
geprüft. Die Kennungen stehen bei den Einträgen. Die Namen erhalten
keine Festlegung auf eine bestimmte Person.

Bei den 20 zusätzlichen [Attributstämmen](../scripts/news_attributes.txt)
verlangt die Prüfung mindestens drei Belege mit mindestens zwei
verschiedenen Endungen und zwei verschiedenen nominalen Köpfen.
Die attributive Verwendung liefert keine allgemeine Erlaubnis für
die prädikative Verwendung. Bei *solide* betrifft das zusätzliche
Schwa die unflektierte Form. Die Endungen von *solider* und *solidem*
treten weiterhin an den Stamm *solid*.

Die Wörterbuchprüfung korrigiert das Genus von
[Eckball](https://www.duden.de/rechtschreibung/Eckball) unter Beibehaltung
der Kasusformen. [Beobachter](https://www.duden.de/rechtschreibung/Beobachter)
hat im Dativ Plural die Endung *-n*. Der Plural
[Werkstätten](https://www.duden.de/deklination/substantive/Werkstatt)
wird über den bereits vorhandenen Stamm *Werkstätte* gebildet.
Die Singularbeschränkung des Eintrags *Werkstatt* verhindert den
regelmäßig gebildeten falschen Plural *Werkstatten*. Dieser Kontrast
bleibt in Komposita erhalten. *Schi-* und *Ski-* liefern dieselbe
Relation für das Erstglied. Die neue feminine *Pumpe* und der maskuline
*Pump* sind getrennte Einträge. Die Partikelverben erhalten eigene
Valenzrahmen und die zum jeweiligen Verbstamm passende Partizipbildung.
Bei *reinpassen* war der Infinitiv anstelle des Stamms gespeichert.

Reproduktion der Auswahl und der lexikalischen Quellen mit den
bisherigen, per Prüfsumme kontrollierten Archiven

```sh
python3 scripts/news_districts.py "$CITIES500" "$NEWS_2022"
python3 scripts/multiword_places.py "$CITIES500"
python3 scripts/fixed_names.py "$NEWS_2022"
python3 scripts/news_attributes.py "$NEWS_2022"
python3 scripts/combining_forms.py
```

Im gezielten Vergleich mit den vorangehenden Entwicklungsständen
umfasste die Auswahl 119 Sätze mit betroffenen Schreibweisen oder
Stämmen. 22 frühere Wortlücken und 21 weitere Fehlschläge wurden
analysierbar. Alle 16 bereits erfolgreichen Sätze der Auswahl blieben
analysierbar. Für alle 43 neuen Treffer enthielt die erste ausgegebene
Ableitung mindestens einen geänderten Eintrag oder eine geänderte
Regel. Dieser Befund belegt die Beteiligung der Änderungen. Er belegt
weder die Richtigkeit der gesamten Analyse noch die Abdeckung in einer
vollständigen Neumessung. Die [Regressionen](../tests/reviewed_forms.py)
prüfen unter anderem Valenz, Kongruenz, Prädikate und Namensreferenzen.

### Getrennte Verbteile und belegte Namensbestandteile

Bei [wiedergutmachen](https://www.duden.de/rechtschreibung/wiedergutmachen)
bleibt die Akkusativstelle des Verbs in der getrennten und der
zusammengeschriebenen Form erhalten. Die zwei Wörter *wieder gut*
besetzen zusammen eine Partikelstelle. Das Partikellexem und die
Präfixregel prüfen auf denselben Formtyp und dasselbe Selektionsprädikat.
Damit erhält *sie macht den Schaden wieder gut* auch die Bedeutung des
Ausgleichens. Bei *das hat sie wieder sehr gut gemacht* sind *wieder*
und *sehr gut* unabhängig voneinander. Die mehrteilige Partikel
darf dort nicht entstehen. Die [Proben](../tests/reviewed_forms.py)
verlangen das gemeinsame Verbprädikat auch beim zu-Infinitiv und Perfekt.

[Das selbständige Verb *ranmüssen*](https://www.duden.de/rechtschreibung/ranmuessen)
selektiert die bereits vorhandene Partikel *ran* und ein Subjekt.
Die Lesart *er muss ran* erfordert keinen ausgefallenen Infinitiv.
Für [segnen](https://www.duden.de/rechtschreibung/segnen) sind die
transitive Verwendung und die Tätigkeit mit unausgedrücktem Objekt
getrennt geprüft. Letztere liefert das Partizip in *er kommt segnend*.
*Altwerden* und *Älterwerden* sind substantivierte Wortgruppen mit
prädikativem Adjektiv. Die gewöhnliche Konversion eines einzelnen
Verbstammes würde hier ein Verb *altwerden* voraussetzen. Die beiden
Nomina haben daher eigene Ereigniseinträge im Neutrum Singular.

Die [Namensliste](../scripts/fixed_names.py) trennt den Nachweis der
Schreibweise von der syntaktischen Einordnung. Für seltene Formen
sind die Quellen direkt dort hinterlegt. Ein unabhängig belegter Name
wie *Škoda Auto* bindet die gesamte Tokenfolge. Die Großschreibung im
Wortinneren von *InBev* wird bereits bei der Tokenklassifikation
geprüft. Die Rechtsform in *die Autobahn GmbH* gehört zur festen
Bezeichnung. Die feminine Kongruenz und der Artikel bleiben erforderlich.
Der vollständige Generator prüft für die übrigen Formen weiterhin
mindestens drei verschiedene Kontexte in den Nachrichten von 2022.

Personennamen kombinieren ihre Bestandteile über die bestehenden Regeln
der [engen Apposition](https://grammis.ids-mannheim.de/kontrastive-grammatik/3631).
Bei *Basse*, *Kimber*, *Tag* und *Braune* erhält nur ein belegter
Vorname Zugang zur neuen Familiennamenlesart. Damit behält z. B.
*Tag* außerhalb dieser Konstruktion seine bisherige nominale Analyse.
Die Quellen der Einzelbestandteile stehen bei den [Lexemen](../supplement.tdl).
Titel wie *Grundschulleiter* und *Debütantin* verlangen weiterhin einen
Personennamen. Sie können auch als Kopf einer zusammengesetzten
Rollenbezeichnung auftreten.

Die gezielte Nachprüfung von 77 Entwicklungssätzen mit den betroffenen
Formen ergab 19 neue Treffer nach syntaktischer Ablehnung und zwölf
nach fehlender Wortabdeckung. Alle 31 zeigten in der ersten Ableitung
mindestens einen neuen Lexikoneintrag. Die 17 bisherigen Treffer
blieben erhalten. Ein weiterer Treffer nach früherem Zeitlimit zeigte
keinen neuen Eintrag. Umgekehrt erreichte ein bisher abgelehnter Satz
das Limit. Dieser Vergleich mit direktem ACE dient der Diagnose.
Er ersetzt keinen vollständigen Durchlauf mit Jev.

### Hilfsverb, Rollen und Ergänzungen

Die [Valenzproben](../tests/reviewed_frames.py) prüfen bei zwei
nominalen Objekten deren Kasus und die zugehörigen MRS-Argumente in
derselben Ableitung. Bei *jemandem etwas entziehen* bezeichnet ARG2
das Entzogene und ARG3 die betroffene Person. Der ältere reflexive
Eintrag *sich jemandem entziehen* bleibt verfügbar. Bei *jemandem
die Tür aufhalten* und *sich ein Haus aufbauen* ist der Dativ ein
Nutznießer. Die neue Variante setzt jeweils beide Objekte voraus.
Die transitive Variante ohne Dativ wird weiterhin unabhängig gewählt.
Bei *verbauen* unterscheidet die GG entsprechend den Einbau eines
Teils vom Versperren eines Zugangs.

Bei [verunglücken](https://www.duden.de/rechtschreibung/verungluecken)
gilt das Perfekt mit *sein*. Der vorherige Eintrag verlangte *haben*.
Das Subjekt bezeichnet den Betroffenen des Zustandswechsels.
Bei [kippen](https://www.duden.de/rechtschreibung/kippen_umfallen)
stehen das intransitive Veränderungsereignis (*die Stimmung ist
gekippt*) und die transitive Verursachung (*sie hat das Wasser
gekippt*) nebeneinander. In beiden Fällen genügt das Partizip allein
nicht, um neben einer nominalen Gleichsetzung eine zusätzliche
Zustandsbeschreibung einzuführen. Das beschränkt die sekundäre
Prädikation und erhält die Verwendung des Partizips im Perfekt und
im Passiv. Beim [reflexiven vergehen](https://www.duden.de/rechtschreibung/vergehen)
wird die Hilfsverbwahl unmittelbar auf CAT.AUXF festgelegt. Dort
fordert die reflexive Lesart *haben*, während die Zeit mit *sein* vergeht.

[Münden](https://www.duden.de/rechtschreibung/muenden) kann die
Einmündung als Ort oder als Ziel darstellen. Die beiden Einträge
selektieren *in* mit Dativ beziehungsweise Akkusativ. Beide lassen
die belegten Hilfsverben *sein* und *haben* zu. *Aussehen* mit
[nach und Dativ](https://grammis.ids-mannheim.de/verbs/view/400338)
erhält einen persönlichen und einen unpersönlichen Rahmen. Für
[unterstützen](https://grammis.ids-mannheim.de/verbs/view/400994/2)
und [anregen](https://www.duden.de/rechtschreibung/anregen) sind
*bei* bzw. *zu* auch bei unausgedrücktem Betroffenen lizenziert.
In dieser Verwendung ist die jeweilige PP obligatorisch. Die
[Kommunikation](https://www.duden.de/rechtschreibung/kommunizieren)
kann als Tätigkeit ohne Nennung eines Partners beschrieben werden.

### Bindestrich und Steigerung von Adjektiven

Die [amtlichen Regeln zum Bindestrich](https://grammis.ids-mannheim.de/rechtschreibung/6158)
und zur [Großschreibung](https://grammis.ids-mannheim.de/rechtschreibung/6193)
betreffen die Schreibung der inneren Bestandteile. Sie entscheiden
nicht über die Flexion der ganzen Wortgruppe. Die vier Muster für
*-basiert*, *-geführt*, *-geeignet* und *-kritisch* lassen jeweils
eine begrenzte Menge von Basen mit passender Interpretation zu.
Eine Technologie kann eine Basis sein, eine Partei eine Regierung
führen. Die Mengen werden nicht frei miteinander kombiniert.
Die [Tokenregeln](../tmr/ne1.tdl) erhalten die vollständige Basis
im Prädikat. Das Flexionssuffix bleibt für die Adjektivmorphologie
sichtbar. *Ein KI-basiertes System* und *das KI-basierte System*
haben dasselbe Prädikat, aber verschiedene Flexion. Das prädikative
Adjektiv hat keine Endung. Die Einzelteile erhalten in dieser
Analyse keine eigenen semantischen Argumente.

Für die [Steigerung](https://grammis.ids-mannheim.de/kontrastive-grammatik/3667)
unterscheidet der Generator zwei Paradigmen mit unverändertem Stamm.
Die neue Klasse setzt für einen Stamm auf d, t, s, ß, x oder z die
beiden eindeutigen Wörterbuchangaben *Stamm + er* und *am + Stamm +
esten* voraus. Das bloße Stammende genügt nicht. Der getrennte
Superlativstamm auf *-est* erhält anschließend die Flexionsendung.
Die reguläre Klasse auf *-st* schließt diesen Weg aus. Für die
überprüften älteren Einträge auf *-ell* wurde die unspezifische
Klasse anhand desselben Paradigmenvergleichs präzisiert.

Die [Reihenprüfung](../tests/degree_paradigms.py) prüft pro Stamm
eine attributive Komparativform, die korrekte Superlativform und
die abweichende Form. Ein homographes Wort zählt dabei nur mit
dem passenden Prädikat. Ausführung mit
`python3 tests/degree_paradigms.py IMAGE --ace ACE`.

Die Reihenprüfung erfasste 747 Stämme mit *-est* und 18 mit *-st*.
Alle 2.295 Formen erfüllten die jeweilige Erwartung. Die Abschlussprobe
für die Änderungen an Verbvalenz und Adjektiven umfasste 169
Entwicklungssätze. Sie enthielt neben Beispielen für die geänderten
Stämme alle in den Vorprüfungen beobachteten Wechsel von Erfolg zu
Misserfolg oder umgekehrt. Von 83 bisherigen Treffern blieben 83
erhalten. Hinzu kamen 15 vorher syntaktisch abgelehnte Sätze und zwei
mit früheren Wortlücken. Ein weiterer Treffer war zuvor am Zeitlimit
gescheitert und ist deshalb kein belastbarer Beleg für den Effekt der
Grammatikänderung. Auch diese Kontrolle mit direktem ACE ist eine
gezielte Teilmessung.

### Maßangaben, Flexionsvarianten und Bezeichnungen im Nachrichtentext

In der [Maßkonstruktion](https://grammis.ids-mannheim.de/fragen/29)
*zwei Esslöffel Maisstärke* hat die Einheit Plural, der abgemessene
Stoff Singular. Die GG verwendet für *Löffel*, *Esslöffel* und
*Teelöffel* denselben Typ wie für *Glas*. Die Nomen behalten ihre
gewöhnliche Verwendung als Gegenstände. Bei einer Zählung lizenziert
die Regel für Behältermengen eine inhaltliche Verknüpfung mit einem
Stoff. *Maisstärke* bezeichnet einen solchen Stoff. Das gilt weder für
beliebige Nomen nach einem Zahlwort noch für beliebige zählbare Inhalte.
Die [Regressionen](../tests/measure_content.py) prüfen die Rollen
der Inhaltsrelation, die Nomenflexion und Gegenbeispiele mit *Bücher*.

Der [Duden zu Tumor](https://www.duden.de/rechtschreibung/Tumor)
verzeichnet neben *Tumoren* auch *Tumore* als umgangssprachlichen
Plural. Ein zusätzlicher Vollformeintrag mit `nga-p-m` führt dasselbe
Prädikat und ist auf Nominativ, Genitiv und Akkusativ im Plural
beschränkt. Das bisherige Paradigma liefert weiterhin *den Tumoren*.
Bei *Enge*, *Düsternis* und *Bürokratieabbau* ist eine nichtzählende
Lesart möglich, etwa in *Enge und Schmutz*. Die Einträge nutzen dafür
die bereits vorhandene Alternation zwischen zählender und nichtzählender
Verwendung. *CEO* erhält wie *Chef* eine prädikative Rollenlesart.

Die Schreibung vollständiger Bezeichnungen ist durch Lexikoneinträge
abgesichert. Die Quellen bei den einzelnen Namen dienen als unabhängige
Schreibungsbelege. Die syntaktischen Merkmale wie Genus, Artikel und
semantische Klasse gehören zur Analyse in GG. Ortsnamen mit Bindestrich
verlangen für die Teile desselben orthografischen Worts denselben
Anfangsoffset. *Wander* kann als Familienname nur hinter einem
lizenzierten Vornamen stehen. Artikelgebrauch und Numerus der
Institutionen werden getrennt behandelt, etwa in *BILD berichtet* und
*NEOS gewinnen*. Die [Namensproben](../tests/press_lexemes.py)
verlangen den Namensreferenten in der MRS. Eine denkbare, durch einen
anderen Eintrag lizenzierte Lesart wird getrennt geprüft.

Bei *pro-* und *anti-* mit Bindestrich wählt die Tokenregel einen
beschränkten Bestand an Beziehungsadjektiven aus. Der Wortanfang
bleibt im Prädikat erhalten. Die sichtbare Endung muss zur
Nominalphrase passen. Die lexikalisierten Fachkomposita in diesem
Paket haben jeweils ein Gesamtprädikat. Sie sind kein Beleg für
eine allgemeine Produktivität ihrer Bestandteile.

Das letzte Teilpaket wurde an 60 betroffenen Eingaben geprüft.
41 zuvor erfolglose Suchen und drei frühere Wortlücken ergaben
Treffer. Drei zuvor erfolgreiche Eingaben blieben erfolgreich.
Diese Auswahl war gezielt auf die erwarteten Effekte ausgerichtet.
Sie ist keine Schätzung der Erfolgsrate für neue Nachrichten.

## Stand QF2 am 1. Januar 2027

Der Entwicklungsstand QF2 für GG 1341 erreicht **2.768 von 5.000 Sätzen
(55,36 %)**. Gegenüber GG 1339 sind das 239 zusätzliche Treffer
und **4,78 Prozentpunkte**. Die Zielmarke von 2.750 ist um 18 Sätze
überschritten. Das Ergebnis bezieht sich auf den Arbeitsstand QF2
mit den oben beschriebenen Änderungen einschließlich der Satzgrenzen
in direkter Rede.

| Ergebnis | GG 1339 (Z3) | QF2 |
| --- | ---: | ---: |
| Vollständige Satzanalyse | 2.529 | 2.768 |
| Abgeschlossene Suche ohne Analyse | 2.043 | 1.852 |
| Lexikalische Lücke | 331 | 281 |
| Zeitlimit | 64 | 66 |
| Speicherlimit | 33 | 33 |
| Gesamt | 5.000 | 5.000 |

Von den 243 neuen Treffern waren zuvor 201 nach vollständiger Suche
ohne Analyse geblieben, 40 an der Wortabdeckung gescheitert und zwei
an Ressourcenlimits. Weitere zehn Eingaben überwanden die lexikalische
Lücke, ohne eine vollständige Satzanalyse zu erreichen. Von 2.529
bisherigen Treffern blieben 2.525 erhalten. Vier überschritten die
Zeitgrenze. Kein bisheriger Treffer ging in eine lexikalische Lücke
oder eine erfolglos abgeschlossene Suche über.

### Messverfahren

Die [Messung](../scripts/news_coverage.py) prüfte das unveränderte
100K-Archiv der Leipziger Nachrichten 2023 anhand seiner SHA-256-Prüfsumme.
Die Zuordnung aller 5.000 IDs zu den Originaltexten stimmt mit den
Diagnosedaten überein. Der [Vergleich](../scripts/news_changes.py)
prüfte für Z3 und QF2 die vollständige, geordnete Folge der festen
Entwicklungs-IDs und den Satzmodus. Die drei Startsymbole waren
`utterance-v-scnd`, `utterance-turn-seq` und `utterance-coord`.
`strictpunct` und die Großschreibungsprüfung blieben aktiv. Alle
Eingaben einschließlich der 99 Ressourcenabbrüche zählen.

Die Messung mit sechs Prozessen dauerte 943 Sekunden. Für jede Eingabe
galten 14 Sekunden und die beiden getrennten ACE-Grenzen von jeweils
1.536 MiB für Chart und Entpacken. In beiden Läufen lieferte derselbe
lokale Jev-Bestand für dieselben drei IDs eine von ACE bestätigte
Analyse. Die folgenden Befehle setzen ein mit dem lokalen ACE-Fork
erzeugtes Abbild und die vorhandenen lokalen Jev-Prognosen voraus.

```sh
export PYTHONPATH=../ace-fork:scripts
python3 scripts/news_coverage.py "$NEWS_2023" "$IMAGE" "$OUTPUT" \
  --ace "$ACE" --development 5000 --workers 6 --timeout 14 --memory 1536 \
  --sentences --report-memory --timings --jev-cache "$JEV_CACHE" --ace-jev "$ACE_JEV"
python3 scripts/news_changes.py "$NEWS_2023" "$Z3" "$OUTPUT"
```

### Nachprüfung der geänderten Treffer

Für alle 247 Wechsel zwischen Treffer und Nichttreffer wurde die direkte
ACE-Suche mit Ausgabe des ersten Ableitungsbaums geprüft. Dabei bestanden
dieselben Obergrenzen und dieselben drei Startsymbole. Die Prüfungen
laufen getrennt von der Messung. Sie ersetzen keine Zeile des Hauptlaufs.

| Vorheriger Status | Satzübergreifendes Zitat | Satzreihe | Weitere Lexikon- oder Regeländerung | Ohne Zuordnung |
| --- | ---: | ---: | ---: | ---: |
| Suche ohne Treffer | 100 | 12 | 89 | 0 |
| Lexikalische Lücke | 3 | 2 | 35 | 0 |
| Ressourcenlimit | 0 | 0 | 0 | 2 |
| Gesamt | 103 | 14 | 124 | 2 |

Für diese Übersicht zählt ein Satz mit mehreren Merkmalen nur einmal.
Die Zuordnung prüft zuerst die neuen Regeln für Zitatgrenzen und dann
`recursive-ev-coord`. Bei den übrigen Fällen sucht sie in der Ableitung
nach geänderten Einträgen und Regeln. Die Rangfolge beschreibt
Ableitungen, keine isolierten Kausalbeiträge. So kann ein Zitat zugleich
einen neu erfassten Eigennamen enthalten. Die beiden früheren Abbrüche
(IDs 16469 und 46480) werden keiner grammatischen Änderung zugeschrieben.

In der ersten Nachprüfung lieferten 242 der 243 neuen Treffer und
zwei der vier im Hauptlauf verlorenen Treffer eine Ableitung. Die
verbleibenden drei Eingaben wurden jeweils alleine mit denselben
Grenzen geprüft. ID 16469 benötigte dabei 7,41 Sekunden, ID 11375
11,09 Sekunden und ID 36757 9,20 Sekunden einschließlich Prozessstart.
Damit war für alle vier Verluste (11375, 36757, 52482 und 30461)
eine Satzanalyse nachweisbar. Sie bleiben im Hauptlauf vier
Zeitüberschreitungen.

Am Abbild QF2 bestanden 4.817 gezielte Testeingaben, darunter
Negativkontrollen zu Kongruenz, Kasus, Satzgrenzen, Fragmenten,
Großschreibung und Maßangaben. Die Abdeckung zählt Eingaben mit
mindestens einer vollständigen Ableitung. Sie sagt weder, dass jede
Lesart korrekt ist, noch dass sämtliche bisherigen Lesarten erhalten
sind. Die Kontrasttests können Übergenerierung außerhalb der geprüften
Klassen nicht ausschließen. Die Stichprobe diente der Entwicklung.
Der Wert ist daher keine unabhängige Schätzung für unbekannte Texte
oder für TIGER.
