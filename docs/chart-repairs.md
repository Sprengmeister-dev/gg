# Von der Chartdiagnose zur Grammatik

Der [Vergleich je Eingabe](chart-repairs.tsv) umfasst dieselben 2.199
IDs wie die Ausgangsmessung. Die Zahl der Treffer einschließlich
Fragmenten steigt von **826 auf 854** (37,56 % auf 38,84 %). Alle 826
bisherigen Treffer haben weiterhin wenigstens eine Analyse. Die
zusätzlichen 28 Treffer verteilen sich auf 19 Eingaben mit Wortlücken
im Chart, sechs aus der PP-Gruppe und drei weitere Eingaben.

Eine Zusatzprobe der 28 neuen Treffer mit den Satzstartsymbolen des
Explorers (`utterance-v-scnd utterance-turn-seq utterance-coord`) ergibt
26 Treffer. Nur `dev-s143` und `dev-s180` brauchen die Fragmentanalyse.
Für diese Zusatzprobe galten 22 Sekunden und 1.800 MB. Die Hauptmessung
nutzt durchgängig 14 Sekunden und 900 MB. Sie enthält noch 1.147 Eingaben
ohne Lesart, 142 mit expliziter lexikalischer Fehlermeldung und 54 mit
Ressourcenabbruch. Bei höherem Limit gelingt auch `dev-s746` einschließlich
der Konversion *Eingehen*. Dieser Treffer ist nicht in den 854 enthalten.

Die Messung umfasst auch die [Kommaeinschränkungen](day-part.md) im
gemeinsamen Arbeitsstand. Die Stichproben wurden zur Entwicklung benutzt.
Eine erfolgreiche Analyse belegt weder die richtige Lesart noch den
Erhalt jeder früheren Lesart. Die [226 gezielten Tests](../tests/localized_gaps.py)
prüfen dafür ausgewählte syntaktische und semantische Kontraste.

## Was hat sich an den untersuchten Stellen geändert?

| Befund im Ausgangslauf | Eingaben | Alle alten Stellen repariert | Teilweise | Neue Analyse der Eingabe |
|---|---:|---:|---:|---:|
| Fehlende passive Wortabdeckung | 146 | 53 | 3 | 19 |
| Fehlende Präposition-Nomen-Verbindung | 127 | 33 | 4 | 6 |

Von 175 zuvor nicht abgedeckten Wortstellen liegen jetzt 60 vollständig
innerhalb einer passiven Kante. Bei den Präpositionalgruppen entstehen 37
der 135 gesuchten Spannen. Die letzte Spalte ist ein unabhängiger Test.
So liefert `hdt-s1807` jetzt eine Analyse mit *unter Berücksichtigung der
Besonderheiten …*. Die Vergleichsgrenze nach *Berücksichtigung* wird
dabei nicht als eigenständige PP erreicht. Umgekehrt kann eine
wohlgeformte PP in einem weiter unanalysierbaren Satz stehen.

### Offene Wortstellen

Für jede der 93 Eingaben mit mindestens einer noch offenen Stelle enthält
die [manuelle Sichtung](chart-residuals.tsv) einen ersten Prüfbereich.
Die Zuordnung betrifft den beobachteten Kontext. Sie beweist keine
eindeutige Fehlerursache. Eine Eingabe mit mehreren Problemen zählt einmal.

| Kürzel | Eingaben | Weiter zu untersuchen |
|---|---:|---|
| `name` | 43 | Eigennamen, Produktnamen, fremdsprachige Ausdrücke, Kürzel und Fachterminologie |
| `schreibung` | 24 | Großschreibung zur Hervorhebung, Kleinschreibung, historische Schreibweisen und Tippfehler |
| `grenze` | 15 | Klammern, Einschübe, eingebettete Sätze und Satzanfangserkennung |
| `lexik` | 7 | Lexikalische Verwendungen und Formen, etwa *gen Norden*, *per saldo* oder *zweier* |
| `ellipse` | 3 | Auslassung eines gemeinsamen Bestandteils mit Ergänzungsstrich |
| `limit` | 1 | `dev-s746` mit *Eingehen* erreicht im neuen Lauf die Ressourcengrenze |

Eine normale Lexikonlücke und eine fehlende passive Kante werden hier
getrennt. Ein Wort kann im Lexikon stehen und seine Analyse erst im
Kontext verlieren. Die Tests ändern weder `strictpunct` noch die
Anforderungen an die Groß- und Kleinschreibung.

## Zielgruppen und Vergleich

Die [Ausgangsmessung](grammar-localization.md) enthält 146 Eingaben mit
nicht zuordenbaren Wörtern. Die zweite Zielgruppe umfasst 127 weitere
Eingaben mit mindestens einer minimalen Grenze zwischen einer Präposition
und einer Nominalprojektion (UD `case ADP ← NOUN`). Anders als für die
statistische Rangliste sind auch satzweite Spannen und lückenhafte
Kantenketten zugelassen. Die Gruppen werden vor jeder Änderung festgelegt.

Eine wieder vorhandene Kante ist ein Teilerfolg. Der Vergleich zählt eine
Wortstelle, sobald eine passive Kante die ursprüngliche Zeichenposition
vollständig überdeckt. Eine PP zählt nur bei identischen Außengrenzen.
Das Kriterium erfasst auch Mehrwortlexeme. Eine andere Gliederung kann
sinnvoll sein und den Test dennoch verfehlen. Bei Ressourcenabbruch bleibt
die Diagnose offen. Der separate Satztest verlangt eine fertige Lesart
mit den regulären Startsymbolen einschließlich Fragmenten.

## Flexion und Lexikon

Die [Numerusflexion des IDS](https://grammis.ids-mannheim.de/kontrastive-grammatik/3622)
motiviert die Trennung nach Pluralstamm. In den GG-Klassen 1 und 7
erweitert das Dativ-n den e-Plural (*Fälle → Fällen*, *Spiele → Spielen*).
In den Klassen 2 und 8 steht der Nullplural, ggf. mit Umlaut
(*Lehrer → Lehrern*, *Mütter → Müttern*). Die Zeichenfolge am Ende
des Stamms allein entscheidet die Klasse nicht. Die Diagnose überlanger
oder verkürzter Formen prüft ein tatsächlich vorhandenes Grundlexem mit
der konkurrierenden Flexionsklasse. Nur eine generische Namenshypothese
nach einem Determinierer wird dadurch gesperrt. Die diagnostische Kante
wird vor der Syntax entfernt. Beide Filter verlangen `LEX-COMPLETE +`.
Ein noch offenes Erstglied wie *Apfel-* in *Apfel-Kuchen* liefert keine
Evidenz für eine fehlerhafte Dativform.

Für diese Messung wurde die [Infinitivkonversion](https://grammis.ids-mannheim.de/terminologie/1170)
auf transitive Verben und Partikelverben ausgedehnt. Das vorab
erzeugte Inventar wuchs von 410 auf 2.569 Formen. Inzwischen hat die
[produktive Konversion](infinitive-conversion.md) dieses Inventar
ersetzt. Der Vergleich oben bleibt als Ausgangsmessung erhalten.

Lexikalisierte Bedeutungen wie *Können* im Sinne von Fähigkeit und
*Aussehen* im Sinne von Erscheinung haben eigene Lexeme. Geprüfte Kürzel,
Namen und Mehrwortnamen wie *CPU* und *Mac OS* ergänzen das Lexikon.
Die Analyse von *Mac OS X* lässt das Versionszeichen selbständig.
Unbekannte Versalschreibungen erhalten keine generelle Ausnahme.
In festen mehrteiligen Namen und Bezeichnungen wie *University of Florida*
oder *Master of Arts* gehört das kleingeschriebene *of* zum Lexikoneintrag.
Ein freier deutscher Name *of* folgt daraus nicht.

## Präposition und Nominalprojektion

Nach [Kiss (2011)](https://ids-pub.bsz-bw.de/files/8205/Kiss_Bedingungen_fuer_den_Wegfall_eines_Artikels_2011.pdf)
und der [bestehenden GG-Analyse](pnc.md) werden artikellose Lesarten
lexikalisch eingeschränkt. Die Präposition lizenziert über den nominalen
Prädikatsschlüssel eine bestimmte Lesart, prüft Kasus und Numerus und
bindet den nominalen Index. Die zeitlichen Anker sind etwa *in Zukunft*,
*zu Beginn* und *seit Ende*. Die bereits mögliche Verbindung mit *nach*
bekommt keinen konkurrierenden Eintrag.

*In vollem Umfang* und *auf internationaler Ebene* setzen eine erweiterte
Nominalprojektion voraus. Dafür muss das einzelne Nomen ausdrücklich als
unmodifiziert beginnen. Andernfalls kann ein unterspezifizierter Wert
schon lexikalisch mit `modified` unifizieren. Diese Bedingung ist eine
strukturelle Näherung und beurteilt keine stilistische Plausibilität.
*Zu Hause* und *in erster Linie* sind feste Ausdrücke. *In Höhe von*
erhält als komplexe Präposition eine Dativstelle.

## Vom Verb ausgewählte Präpositionalgruppen

Bei [Funktionsverbgefügen](https://grammis.ids-mannheim.de/terminologie/85)
und anderen festen Verbindungen kann gerade das Verb ausschlaggebend sein.
Die Analyse verwendet die vorhandene Trennung von modifizierender,
prädikativer und vom Verb geforderter PP. Die folgenden Lexeme teilen
Beschränkungen mit `support-pnc-le`. Die PP wählt den nominalen Schlüssel
und den Kasus. Ein eigener Wert von `PFORM` verbindet sie mit der passenden
Verblesart. So kann man *Kosten in Rechnung stellen* und *Nachteile in Kauf
nehmen*. Ein Austausch der beiden artikellosen PPs scheitert. Das
Vorfeld, die Verbendstellung und das Passiv verwenden die normalen
Grammatikregeln. Das Nomen bleibt quantifiziert und sein Index erscheint
als Argument der Verblesart.

* Bei *unter Strafe stellen*, *in Rechnung stellen*, *in Kauf nehmen* und
  *über Bord werfen* selektiert das Verb außerdem ein Akkusativobjekt.
  *Über Bord gehen* nutzt dieselbe PP ohne verursachenden Akteur.
* *Bei Fuß gehen*, *zu Ende gehen*, *in Konflikt kommen* sowie *zu Mittag*
  und *zu Abend essen* beschränken die artikellose Ergänzung auf einen
  festen nominalen Kern. *In guter Erinnerung bleiben* erlaubt Modifikation.
  *In ärztlicher Behandlung sein* und *zu Ende sein* haben eine prädikative PP.
* Für die hier modellierten Lesarten von *in Kauf nehmen*, *in Rechnung
  stellen* und *über Bord werfen* wird kein eigenständiger Zustand des
  Objekts mit possessivem *haben* angenommen. Die Tests überprüfen,
  dass die Perfektformen nicht zusätzlich diesen Analyseweg bekommen.
  Das ist eine überprüfbare Einschränkung der jeweiligen Lesart.

### Wann steht die Bedeutung von *stellen* fest?

Zwei getrennte transitive Verbzeichen für *in Rechnung stellen* und
*unter Strafe stellen* erzeugten schon vor dem Anschluss der PP zwei
Suchpfade. Das betraf selbst Sätze ohne diese PPs. Die beiden Lesarten
teilen nun den transitiven Rahmen `stellen-support-v`. Die Spezialisierung
von `stellen-support-pform` am Präpositionskopf bestimmt über
Strukturteilung den Wert von `--SUPPORT-PRED` und damit das Prädikat
des Verbs. Auch die Beschränkung für den resultativen Gebrauch bleibt
an die jeweilige Lesart gebunden. Der Rahmen mit Empfängerdativ wählt
weiterhin ausschließlich `billing-pform`.

| Kontrollsatz | Zwei Verbzeichen | Gemeinsamer Rahmen |
|---|---:|---:|
| `hdt-s1269` | 67.546 Kanten, Abbruch bei 921.621 kB | 64.019 Kanten, Analyse bei 879.994 kB |
| `hdt-s8140` | 57.798 Kanten, Analyse bei 825.503 kB | 53.194 Kanten, Analyse bei 756.440 kB |

Die Werte sind ACE-Einzelmessungen mit dem Diagnoseprogramm, jeweils
eine angeforderte Analyse, 14 Sekunden und 900 MB pro Speicherlimit.
Beim ersten Satz ist der linke Wert eine Abbruchgrenze. Der Vergleich
betrifft diese beiden Kontrollfälle und erlaubt keine Aussage über die
mittlere Laufzeit aller Sätze.

### Dativ und Wortstellung

Bei *jemandem in Erinnerung bleiben* bezeichnet der Dativ den
Erfahrungsträger. Bei *jemandem etwas in Rechnung stellen* bezeichnet er
den Rechnungsempfänger. Neben der Variante ohne Dativ hat jede dieser
Lesarten einen eigenen Rahmen mit obligatorischem Dativ. Der Empfänger
ist im vierstelligen Abrechnungsprädikat ARG4, die Kosten sind ARG2 und
die nominale Ergänzung der PP ist ARG3. Dieselben Indizes bleiben im
Passiv erhalten.

Die GG listet für das vierstellige Verb zuerst die PP, dann Dativ und
Akkusativ. Damit steht das strukturelle Objekt an der für das Passiv
vorgesehenen Stelle. Im Verbendsatz liefert der vorhandene Tausch der
letzten beiden Elemente die Reihenfolge für den rechts stehenden Kopf.
Beim vorangestellten Verb erfordert *Er stellt dem Kunden die Kosten in
Rechnung* dagegen eine zyklische Verschiebung. Zwei nacheinander
angewendete Vertauschungen sind in der GG ausgeschlossen. Die zusätzliche
Variante von `reorder-lrule` arbeitet in einem Schritt, nur bei initialem
Verb mit genau diesen drei obligatorischen Komplementen. Sie ändert
weder die Valenz noch die Rollen. Der Test prüft auch beide möglichen
Objekte im Vorfeld, die umgekehrte Reihenfolge im Mittelfeld und die
Kasusverwechslung *Er stellt ihn die Kosten in Rechnung*.

## Drei Jahre Haft

Im früheren Treffer `hdt-s7241` klassifizierte ACE *Jahren* als
Eigennamen. Die Dativkorrektur beseitigte diesen Weg und machte ein
Problem der Pseudopartitivkonstruktion sichtbar. Die GG hat bereits
eine Regel für eine Maß-NP und ein gemessenes Nomen. Sie setzt beim
Maß eine gewöhnliche Nominalrelation und `PHRASE +` voraus. *Jahr*
trägt eine Zeitrelation. Außerdem erbt die NP nach dem leeren
Pluraldeterminierer das Merkmal `PHRASE` ihrer Tochter. Bei *drei Jahren*
meldete ACE im Unifikationsprotokoll den Konflikt zwischen Minus und Plus.

Die neue Unterregel teilt mit der bestehenden Maßregel den Kasusabgleich,
die Quantifikation und die Relation `unspec_mod_rel`. Deren ARG1 ist der
gemessene Inhalt und ARG2 die Zeiteinheit. Die Regel erfasst die Lesart
mit kongruierendem Kasus. Die [Übersicht des IDS zu Maßkonstruktionen](https://grammis.ids-mannheim.de/fragen/29)
beschreibt auch andere Formen. Die Wahl des syntaktischen Kopfes und die
Beschränkungen der neuen Unterregel sind Hypothesen für diese Grammatik.

* Als linke Tochter kommen gesättigte Zeitmaße in Betracht. Tage,
  Wochen, Monate und Jahre sind Einheiten, ein Wahltag beispielsweise
  bezeichnet einen Anlass. Ein leerer Pluraldeterminierer allein
  lizenziert die Messung nicht. Damit wird *zwei Jahre Knast* nicht
  in eine abgetrennte Uhrzeit *zwei* und *Jahre Knast* zerlegt.
  Ein Artikel (*ein Jahr*), ein Quantor (*mehrere Wochen*) oder eine
  Erweiterung des Maßnomens (*drei Monate*) kann die Stelle besetzen.
  Das Merkmal prüft die Struktur, keine arithmetische Größenangabe.
* Rechts stehen singuläre, zeitlich messbare Lesarten. Die Beschränkung
  auf Dauer gilt für eine lexikalisch definierte Klasse. Die gewöhnlichen
  Lesarten von *Gefängnis* und *Knast* bezeichnen weiterhin auch Orte.
  Eine gewöhnliche Determiniererphrase und eine verschmolzene Präposition
  wie *im* schließen die spezielle Maßlesart aus. Dadurch entsteht bei
  *im Knast* kein zweiter Analyseweg über die Haftdauer.
* Die Negativproben verwenden *Nach drei Litern … schläft er*, um die
  Einheit und das zweite Nomen im selben Vorfeld zu halten. Zusätzlich
  prüft die Suite bei *Er spricht von drei Litern …* alle Analysen auf
  eine unzulässige Haftdauer. Die ältere Grammatik kann an dieser Stelle
  auch ein separates Akkusativobjekt zu *sprechen* konstruieren, etwa bei
  *Untersuchungshaft*. Diese unabhängige Mehrdeutigkeit bleibt offen.
  Adjektivisch erweiterte Haftbezeichnungen, freie Genitivalternativen
  und das gesamte Spektrum der Maßkonstruktionen sind hier nicht untersucht.

## Reproduktion

Die [Regressionsfälle](../tests/localized_gaps.py) gehören zur allgemeinen
Suite. Der [Vergleich](../scripts/compare_localization.py) nutzt den
gespeicherten [Diagnoselauf](grammar-localization.md) mit GG 1335 als
Ausgangspunkt. Beide Läufe benötigen dieselben Texte und IDs. Die Tabelle
enthält Zeichenintervalle ohne Satztexte. Bei `gaps` und `covered` stehen
die alten Lücken und die jetzt überdeckten Positionen. Bei `pp` und
`joined` stehen die ursprünglichen und jetzt überbrückten PP-Spannen.

```sh
a=../ace-fork/build
"$a/ace" -g ace/config.parse.tdl -G build/repaired.dat
python3 -B tests/regression.py --ace "$a/ace" build/repaired.dat
python3 -B scripts/compare_localization.py build/diagnosis \
  --ace "$a/ace-diagnose" --image build/repaired.dat > build/repaired.tsv
python3 -B scripts/repair_report.py build/diagnosis/corpus.jsonl \
  build/repaired.tsv build/report.html --residuals docs/chart-residuals.tsv
```

Die Zuordnung der offenen Wortstellen zu Prüfbereichen ist manuell.
Bei einer geänderten Menge offener IDs verweigert der Bericht die
Übernahme der alten Zuordnung. Ohne `--residuals` kann man den neuen
Stand unabhängig davon ansehen.
