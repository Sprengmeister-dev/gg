# GG 1329 · Eigennamen und römische Zahlen

## Diagnose

Im früheren Ersetzungsexperiment lieferte der Austausch von PROPN durch
„Peter“ oder „Peters“ für 66 von 655 untersuchten Eingaben eine Analyse.
Das ist ein Hinweis auf einen Engpass. Der Austausch verändert zugleich
Genus, Flexion, Wortzahl und mögliche Anbindungen. Er misst keine 66
gesicherten Lexikonlücken.

Eine Spur durch die ACE-Tokenverarbeitung zeigte, dass bereits erkannte
Kürzel vor der Syntax verschwanden. In `generic_right_punct_lfr` enthielt
die Zeichenklasse den unbeabsichtigten Bereich `?-_`, der auch A bis Z
einschließt. Die korrigierte Klasse lässt Großbuchstaben und produktive
Bindestrichanschlüsse stehen. Der Filter für rechte Satzzeichen bleibt
aktiv. Außerdem bedeutet `@` in ACE Überdeckung. Bei der Konkurrenz um
dieselbe Form verlangen die betreffenden Filter jetzt wechselseitige
Überdeckung. Ein bekannter Bestandteil darf einen längeren Namen nicht
allein verdrängen.

## Evidenz und Beschränkungen

* **Kürzel.** Großschreibung allein ist im Deutschen schwache Evidenz
  ([Analyse zur deutschen Namenserkennung](https://aclanthology.org/W16-2704.pdf)).
  Die [IDS-Unterscheidung von Kurzwort und Abkürzung](https://grammis.ids-mannheim.de/systematische-grammatik/1412)
  motiviert getrennte lexikalische und orthografische Entscheidungen.
  Für unbekannte alphabetische Versalformen ab zwei Buchstaben gibt es
  eine unmarkierte Singularhypothese mit erhaltener CARG. Sie legt keine
  Organisation als Referenten fest. „QZX wächst“ ist möglich, „QZX
  wachsen“ scheitert, „QZX und XQZ wachsen“ bleibt möglich. Lexikalische
  Information hat Vorrang, etwa bei USA, BMW als Unternehmen bzw. Fahrzeugen,
  SMS und Währungsangaben mit CHF, EUR oder USD.
* **Personennamen.** Die Tokenregel stellt für die Form Groß-klein …
  Bindestrich Groß-klein … nach einem möglichen Namen oder Titel einen
  weiteren Pfad bereit. Die gewöhnliche Zerlegung bleibt verfügbar.
  Das neue Lexem für den Familiennamen trägt den semantischen Sortenwert
  human. Das Merkmal `--FREE-NAME -` sperrt seine direkte Verwendung
  über Nullartikel und Determinierer. Erst die bestehende Konstruktion
  mit Name oder Anrede liefert die entsprechende Phrase. Bei „Anna
  Müller-Schmidt“ bleiben beide Namensbestandteile als named_rel mit
  eigenen CARGs und gemeinsamer compound_rel erhalten. Das ist eine
  Modellierungsentscheidung im Rahmen der [DELPH-IN-Diskussion zu Namen](https://delph-in.github.io/docs/summits/TomarNames/).
  Die Anredefilter verlangen lexikalische Evidenz für die Anrede und
  Evidenz für einen folgenden Personennamen oder Doktortitel.
* **Nachgestellter Genitiv.** Das IDS dokumentiert [Namen mit Genitiv-s in
  beiden Positionen](https://grammis.ids-mannheim.de/kontrastive-grammatik/3633).
  Die GG verwendet für „Deutschlands Wirtschaft“ und „die Wirtschaft
  Deutschlands“ dieselbe vorhandene Possessivflexion. Die neue Variante
  der nachgestellten Genitivanbindung verlangt einen lexikalisch
  ausgewiesenen, affigierten Namen im Genitiv Singular. In der MRS ist
  Wirtschaft ARG1 und Deutschland ARG2 von poss_rel. Die CARG bleibt
  „Deutschland“. Eine mögliche ältere Appositionsanalyse ohne -s wird
  dadurch nicht zu einem Genitiv. Die gemeinsame Oberregel bündelt die
  Beschränkungen der regulären und der neuen Genitivanbindung.

Die Singularannahme ist eine überprüfbare Heuristik. Fachcodes,
römische Zahlen und typografische Hervorhebung können wie Eigennamen
aussehen. Für unbekannte einfache Namen, abweichende Binnenmajuskel,
Pluralformen und koordinierte Genitive ergibt sich keine pauschale
Freigabe. Weder Korpuskennungen noch vollständige Beispielsätze sind
Bedingungen der Grammatik.

## Auswertung

Die [Tabelle mit IDs und Ergebnissen](proper-names.tsv) enthält die
2.199 Eingaben aus [dem Vergleich zur Artikelpflicht](bare-singular.md)
und 200 weitere Eingaben. Die Spalte peter_probe markiert die 66
positiven Ersetzungsproben. Eine 0 schließt auch nicht untersuchte Fälle
ein. Ein Strich steht für die zusätzliche Stichprobe.

Gemessen wird mindestens eine ACE-Analyse mit den regulären Startsymbolen
(einschließlich Fragmenten), strictpunct, unverändertem Text und
`-n 1 -R --timeout 14 --max-chart-megabytes 900 --max-unpack-megabytes 900`.
`ok` bedeutet Treffer, `zero` keine Analyse, `lex` eine gemeldete
Lexikonlücke und `limit` eine Ressourcengrenze. Die Messung verwendet
die Grammatik vor dem Ausblenden des internen Herkunftsmerkmals in der
MRS-Ausgabe. Dieser Ausgabeschritt wird separat in der Regression geprüft.

### Bestehende Stichproben

| Eingaben | Anzahl | GG 1328 | Mit Namensregeln | Neu | Verloren |
|---|---:|---:|---:|---:|---:|
| Entwicklung | 1.599 | 550 | 588 | 38 | 0 |
| Erste Kontrolle | 300 | 74 | 81 | 7 | 0 |
| Zweite Kontrolle einschließlich Wiederholungen | 300 | 101 | 106 | 5 | 0 |
| Gesamt | 2.199 | 725 | 775 | 50 | 0 |

Damit steigt die Trefferquote von 32,97 % auf 35,24 %. Von den 66
positiven Ersetzungsproben erhalten 29 eine Analyse mit dem Originaltext.
21 weitere Treffer waren durch die Ersetzungsprobe nicht vorhergesagt.
Im parallelen Lauf stoßen drei bislang erfolglose Sätze an die
Ressourcengrenze. Im seriellen Nachlauf mit dem endgültigen Namensabbild
bleiben hdt-s108366 und hdt-s8677 am Limit, train-s9650 liefert wieder
regulär null Analysen. Die Tabelle enthält den parallelen Lauf.
Der Grenzfall dev-s198 bleibt bei 900 MiB analysierbar. Dazu wurde
die Herkunft auf named_ep und die Freigabe für selbständigen Gebrauch
auf noun-synsem beschränkt. Die Herkunft ist eine interne Information,
die ACE bei der Ausgabe über mrs-deleted-roles ausblendet.

### Zusätzliche Stichprobe mit Namenskandidaten

Aus UD German GSD (train) und HDT (dev) wurden jeweils 100 weitere
Texte gezogen. Ausschluss nach ID gegenüber dem bisherigen Bestand und
nach Text (casefold) gegenüber dem Bestand und vorausgegangenen
Kandidaten. In Korpusreihenfolge, je Quelle neu mit
`random.Random(1329).sample(items, 100)`. Der Auswahlfilter war

```regex
(?<![\w-])[A-ZÄÖÜ]{2,}(?![\w-])|\b[A-ZÄÖÜ][a-zäöüß]+ [A-ZÄÖÜ][a-zäöüß]+-[A-ZÄÖÜ][a-zäöüß]+\b
```

GSD steigt von 11 auf 21 Treffer, HDT von 10 auf 19. Kein bisheriger
Treffer entfällt. Zwei zuvor erfolglose Eingaben erreichen jetzt eine
Ressourcengrenze, auch im seriellen Nachlauf. Wegen der Vorauswahl und der Einsicht in Zwischenergebnisse
ist das kein Schätzer für die Abdeckung beliebiger deutscher Texte.

Bei den 19 neuen Treffern wurden die CARG-Werte der ersten Analyse
gesichtet. Beispiele sind CSU, REWE, GMX und Schulzki-Haddouti.
Bei train-s11411 erschienen die Schwierigkeitsgrade IV und VII im
ersten Lauf als Namen. Die folgende Korrektur behebt diesen Fehler. Auch technische Bezeichnungen
wie XML und ISDN erfordern eine kontextabhängige Unterscheidung zwischen
Namen und Gattungsbezeichnungen. Eine pauschale Sperre aller Zeichenfolgen
aus römischen Zahlzeichen würde echte Kürzel treffen. Die übrigen Treffer
sind keine manuell validierten vollständigen Satzanalysen.

### Römische Zahlen und gleich geschriebene Kürzel

Die Tokenabbildung in `tmr/ne2.tdl` geht der allgemeinen Erkennung
von Versalien voraus. `roman-card-tmt` prüft kanonische, nichtleere
Schreibungen von I bis MMMCMXCIX einschließlich der subtraktiven Formen.
Eine Zahl wird nur in einer der folgenden Umgebungen angesetzt.

* Eine Nummer folgt einem der erfassten Gliederungswörter wie „Kapitel“,
  „Band“ oder „Stufe“, gegebenenfalls mit einer zweiten Nummer nach „und“.
* Beide Grenzen sind römisch geschrieben und durch „bis“ oder durch
  „zwischen … und …“ verbunden.

Die Regeln übernehmen Tokenposition und Schreibweise in die Analyse.
Die vorhandene Zahlengrammatik liefert card_rel mit der ursprünglichen
CARG, beispielsweise „IV“. Die Regeln berechnen keinen Dezimalwert.
„Die IV zahlt“ und „Er spricht mit IV und VII“ behalten die Namenslesart.
Die gemischte Folge „zwischen IV und SAP“ löst keine Bereichsregel aus.
Ungewöhnliche Schreibungen wie IIX werden nicht als Zahlen lizenziert.
Ob eine solche Zeichenfolge ein Kürzel ist, bleibt eine eigene Frage.

Für train-s11411 ergeben sich jetzt 45 Analysen wie bei arabischen
Ziffern. In jeder stehen beide Grenzen als card_rel, in keiner als
named_rel. Die verbleibende syntaktische Mehrdeutigkeit wurde nicht
durch einen Lesartenfilter gekürzt. Die Heuristik kann echte Kürzel
in gleichlautenden Nummerierungsumgebungen verdrängen. Herrschernamen,
gemischt geschriebene Bereiche und historische additive Schreibungen
sind nicht Gegenstand der neuen Regeln.

### Regression

[134 gezielte Eingaben](../tests/proper_names.py) prüfen neben Akzeptanz
und Ablehnung die erhaltene Schreibung, die semantische Anbindung,
die Konkurrenz mit Lexikoneinträgen, Währungen, Anreden, Zitate und
die Genitivrelation. Ausführung über [die reguläre Testsuite](../tests/README.md).

Im Nachlauf zu GG 1329 wurden alle 103 Eingaben der beiden Datensätze
mit einem eigenständigen Wort aus den Großbuchstaben M, D, C, L, X, V
und I erneut verarbeitet. Die Statuswerte in der Tabelle blieben gleich.
Der Wechsel von Namen zu Zahlen in train-s11411 zeigt, warum die
Trefferquote allein den Erfolg dieser Änderung nicht messen kann.
