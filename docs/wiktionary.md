# Vom Stichwort zum HPSG-Zeichen

Dieser Bericht dokumentiert die Ausgangsversion GG 1325. Die [Erweiterungen in GG 1326](lexical-coverage.md) betreffen auch die Auswahlregeln und die nachfolgenden Bestandszahlen.

Die GG lädt den Wörterbuchimport beim Kompilieren über `common.tdl` und
`ace/config.tdl`. Der Explorer benötigt für die Lesartenerklärungen
zusätzlich `wiktionary-senses.tsv`. Es gibt weder einen Umschalter für
eine zweite Grammatik noch eine neue Regel für unbekannte Wörter.

## Was ist erschlossen?

Der deutsche Sprachanteil des Exports enthält nach Entfernung der
`form-of`-Datensätze 204.609 Datensätze zu 198.901 verschieden geschriebenen
Stichwörtern. Ein Stichwort kann mehreren Wortarten angehören. Der Index
zählt es in der ersten zutreffenden Zeile der folgenden Tabelle.

| Status | Stichwörter | Was die Zahl belegt |
|---|---:|---|
| generated | 105.839 | Mindestens ein neues lexikalisches Zeichen in der Importdatei |
| GG | 31.082 | Kollision mit Stamm, Mehrwortform oder Prädikatsname im bisherigen Lexikon |
| ACE-covered | 18.745 | ACE fand bereits mindestens einen lexikalischen Pfad |
| review | 43.235 | Keine der vorherigen Kategorien, weitere Prüfung erforderlich |

Eine Kollision kann auf ein Homonym zurückgehen. Ein vorhandener Analysepfad
kann auch aus Komposition oder einer Eigennamenanalyse stammen. Aus den beiden
mittleren Zeilen folgt daher keine vollständige Abdeckung der Wortbedeutungen.
Die letzten 43.235 umfassen unter anderem alte Schreibweisen ohne eigenen
Bedeutungstext, komplizierte Verbvalenzen, Mehrwortkonstruktionen mit freien
Argumenten, Abkürzungen und problematische Tokenisierungen.

**122.599 Zeichen** ersetzen die 6.628 Zeichen des ersten Imports. Alle
6.587 damals aufgenommenen Stichwörter sind weiterhin vertreten. ACE zählt
186.661 Lexikoneinträge im gesamten lokalen Build.

| Quelle | Erzeugte Zeichen |
|---|---:|
| Substantive | 94.177 |
| Adjektive | 14.906 |
| Eigennamen | 12.067 |
| Verben | 862 |
| Adverbien | 290 |
| Wendungen | 145 |
| Ausrufe | 140 |
| Abkürzungen | 12 |

Die Wortart bezeichnet das Wörterbuchfeld. Eine verbale Wendung liefert
auch einen Selektor für den festen Teil. Ein Adjektiv kann getrennte
attributive und prädikative Einträge erhalten. Die Zahlen sind deshalb
weder Bedeutungszahlen noch eine Schätzung der Grösse des Deutschen.

## Grammatische Entscheidungen

**Substantive.** Die vier Kasus je belegtem Numerus werden als Mengen
von Formen eingelesen. Die Klasse `nclass-dict` erhält ihre Formen nur
über die Tabellenregeln `nx-dict-*`. Die Tabelle enthält auch unveränderte
Formen. Die GG fasst synkretische Kasus möglichst in einem Unifikationstyp
zusammen. Varianten eines Genus werden bei gemeinsamer Tabelle durch
die vorhandenen Genusvereinigungen repräsentiert. Der Kleinschreibung
technischer Tabellenschlüssel steht ein eigener Filter für die Grossschreibung
der tatsächlichen Nomen im Satz gegenüber.

Der Plural *Hübe* gehört zur Hebebewegung. *Hubs* kann Netzwerkgeräte oder
Verteilzentren bezeichnen. Weil ACE seine Ausnahmetabellen nach Stämmen
indiziert, bekommen konkurrierende Paradigmen eines Lemmas eigene interne
Stammschlüssel. Eine nur im Singular belegte Wortbedeutung erbt dadurch
keinen Plural einer anderen. Diese Schlüssel sind keine neuen Wortformen.
Die 258.611 Tabellenzeilen dienen der Analyse. Bei der umgekehrten
Generierung verwendet ACE je Regel und Stamm nur die erste Variante.

Ein Singularparadigma allein beweist keine Stofflesart. Gibt es keinen
hinreichenden Kontext für eine Zähl- oder Stofflesart, fordert
`dict-singular-noun-le` einen Determinierer und lässt den semantischen
Unterschied zwischen Masse und zählbarem Individuum offen. Dadurch fehlen
gegebenenfalls artikellose Verwendungen. Wo mehrere Numeri vorliegen,
ist die Zähllesart eine überprüfbare Arbeitshypothese. Hinweise auf Personen,
Tiere, Gegenstände, Stoffe und weitere Sorten stammen aus Bedeutungsangaben.
Andernfalls bleibt die Sortierung allgemein.

**Eigennamen.** Vor- und Familiennamen, Ortsnamen und geografische Namen
mit Artikel erhalten unterschiedliche Typen. So unterscheiden sich etwa
*die Aare* und *Aalborg*. Mehrwortnamen werden als Folge eigener Token
gespeichert. Die Erkennung über Glossentexte ist heuristisch.

**Adjektive.** Eine vollständig passende starke Tabelle stützt die
attributive Verwendung, ein Kopulabeleg die prädikative. Für unflektierte
Herkunftsadjektive wie *Amsterdamer* bleibt die Grossschreibung erhalten.
Die Klasse `aclass-st` lizenziert den Komparativ auf *-er* und den
Superlativ auf *-st*. Die allgemeinere Alternation mit *-est* bleibt
anderen Klassen vorbehalten. Nicht abgesicherte Steigerungsformen werden
zurückgestellt. Adverbiale Verwendungen werden getrennt untersucht.

**Verben.** Ein Verb erhält einen Rahmen pro belegter Bedeutung.
Der automatische Pfad beschränkt sich auf ausgewählte schwache Verben
mit *haben*. Präsens, Präteritum, Konjunktiv II und Partizip müssen zum
Paradigma passen. Für die Endung berücksichtigen wir Dentale und Sibilanten.
Transitivität erfordert zusätzliche Hinweise im Glossentext oder Beispiel.
Die neun manuell geprüften Tätigkeitsverben des ersten Imports bleiben
erhalten. Bei trennbaren Verben müssen getrennte Präsensform, Partizip
und ein vorhandener Partikeltyp der GG zusammenpassen. So verbinden sich
*Er fotografiert den Text ab* und *Er hat den Text abfotografiert* mit
demselben Prädikat. Obligatorische weitere Argumente können in einem
Wörterbuchbeispiel fehlen. Die erschlossenen Rahmen sind daher Vorschläge
mit unterschiedlicher Belegstärke.

**Idiomatik.** Für 57 verbal gebundene Wendungen ist der feste Teil
ein vom flektierenden Verb selektiertes Zeichen. Die bestehende
GG-Analyse orthografisch selbstständiger Verbzusätze dient als Modell.
`--VCOMPKEY` bindet das Verb an den konkreten Ausdruck. Das verhindert
eine beliebige Kombination von *werfen* mit *ins Gras*. Das Verb trägt
das Prädikat für die gesamte Wendung. Bei *Er biss ins Gras* bleibt auch
die wörtliche Analyse verfügbar. Freie Modifikation im festen Teil,
Pronominalisierung und sämtliche Umstellungsvarianten sind damit noch
nicht modelliert. Die Liste ist lexikografisch ausgewählt. Eine beliebige
Wortfolge mit Verb am Ende liefert keinen verlässlichen Valenzrahmen.
Weitere feste Wendungen wie *Hals über Kopf* bilden adverbiale Zeichen.

**Bedeutungen im Explorer.** 109.735 Prädikate sind mit deutschen
Erklärungen verknüpft. Bei 11.214 Stichwörtern enthält die Tabelle mehr
als einen Prädikatsschlüssel. Unterschiedliche Rollenrahmen können
denselben Sinn beschreiben. Die GG übernimmt die Bedeutungsdifferenzierung
der Quelle ohne automatische Entscheidung, welche Lesart in einem Satz
die plausibelste ist. So kann *Marienkäfer* ein Exemplar oder eine Familie
bezeichnen. Der Explorer zeigt nur Erklärungen zu Prädikaten des aktuellen
Satzes und verlinkt den Artikel. Namen mit CARG und strukturelle
Selektoren bekommen keine künstlichen zusätzlichen Bedeutungsprädikate.

## Quelle und Reproduktion

Die Wortdaten stammen von den [Mitwirkenden des deutschen Wiktionary](https://de.wiktionary.org/wiki/Wiktionary:Lizenzbestimmungen).
[Kaikki](https://kaikki.org/dewiktionary/rawdata.html) extrahierte die
Daten mit [Wiktextract](https://github.com/tatuylonen/wiktextract) von
Tatu Ylönen und Mitwirkenden am 13.12.2026 aus dem Dump vom 01.12.2026.
Die abgeleiteten Dateien `wiktionary.tdl`, `wiktionary.tab` und
`wiktionary-senses.tsv` stehen unter [CC BY-SA 4.0](https://creativecommons.org/licenses/by-sa/4.0/).
Die Einträge enthalten Links zur jeweiligen Artikelseite mit Versionsgeschichte.
Änderungen umfassen Auswahl, Normalisierung, Verknüpfung von Bedeutungen
und Formtabellen sowie die Abbildung auf GG-Typen und MRS-Prädikate.
Für die GG gilt die [bestehende Lizenz](../LICENSE).

Zum normalen Kompilieren genügen die drei generierten Dateien im Checkout.
Für eine Regeneration wird der geprüfte Export als `build/wikt/de.jsonl.gz`
benötigt. Die [Downloadadresse](https://kaikki.org/dewiktionary/raw-wiktextract-data.jsonl.gz)
wird regelmässig aktualisiert. Das Skript prüft den archivierten Stand per
SHA-256. Bei einem neuen Stand sind Schema, Belege und Regressionen erneut
zu prüfen.

```sh
python3 scripts/wiktionary.py --ace ../native/ace
../native/ace -g ace/config.parse.tdl -G build/gg.dat
python3 tests/wiktionary.py --ace ../native/ace build/gg.dat --forms
python3 tests/regression.py --ace ../native/ace build/gg.dat
```

Für den Abgleich kompiliert der Generator eine temporäre Referenz ohne
Wörterbuch oder akzeptiert ein passendes Abbild über `--baseline`.
`--reuse-extract` setzt einen unveränderten geprüften Extrakt voraus.
In `build/wikt` enthält `headwords.tsv` den Gesamtindex, `audit.tsv` die
Entscheidungen pro Datensatz und `senses.jsonl` die belegten Bedeutungen
mit Formen und Beispielen. Die Einträge des Imports werden ohne Netz genutzt.

## Auswertung vom 15. Dezember 2026

Die lokalen Läufe verwenden die gleichen 799 Sätze von UD German GSD
und 800 mit Startwert 1311 gezogene Sätze aus UD German HDT. Als Vergleich
dient GG 1324 mit dem ersten Wörterbuchimport. Die Wortartenschätzung war
ausgeschaltet. ACE suchte mit den regulären Wurzeln einschliesslich
Fragmenten je eine Analyse. Alle 55 Statusänderungen wurden mit höherem
Zeitlimit wiederholt.

| Ergebnis | Erster Import | Erweiterter Import |
|---|---:|---:|
| Mindestens eine Analyse | 430 | 442 |
| Gemeldete lexikalische Lücke | 367 | 326 |
| Sonstige Fälle ohne Analyse, einschliesslich Ressourcenlimits | 802 | 831 |
| Gesamt | 1.599 | 1.599 |

18 hinzugewonnenen Sätzen stehen sechs verlorene gegenüber. 424 Sätze
blieben analysierbar. Von den 41 Fällen ohne die bisherige lexikalische
Lücke erreichten zehn eine Gesamtanalyse. Beispielsweise wurde *Das
herausnehmbare Gerät ist in etwa so groß wie ein normales Autoradio*
analysierbar. Die Zahl erfolgreicher Analysen misst weder die Korrektheit
der ausgewählten Bedeutung noch die Akzeptanz ausschliesslich ganzer Sätze.

### Welche Analysen gingen verloren?

In allen sechs Fällen war zuvor eine generische Eigennamenanalyse
verfügbar. Die vorhandene GG-Filterung bevorzugt einen gefundenen
Lexikoneintrag. Die neuen Einträge decken nicht zwangsläufig die
beabsichtigte Verwendung ab.

| Satz-ID | Zu untersuchende Verwendung |
|---|---|
| dev-s235 | *zu einem Pläuschen bereit* |
| dev-s269 | *Flat - TV* als Teil eines getrennt geschriebenen Kompositums |
| dev-s682 | *20,52 Zähler* als Massangabe |
| dev-s760 | *der Grenzpolizei* im Dativ |
| hdt-s103117 | *absolutes Alkoholverbot* ohne Artikel |
| hdt-s105813 | *Warner* als Name statt Personenbezeichnung |

Die Regressionstests unterscheiden zwischen einer akzeptierten Zeichenfolge
und dem tatsächlich erwarteten Prädikat. Sie prüfen unter anderem *Hub*,
*Hubs* und *Hübe*, die wörtliche und übertragene Lesart von *ins Gras
beissen*, alle 57 verbalen Idiome in je einem finiten Satz, Kasus,
Schreibung und unerlaubte Kombinationen. Der Formenlauf prüft alle
Schlüssel und Tabellenverweise strukturell sowie eine feste Stichprobe
von 2.500 Oberflächenformen mit ACE. Diese Stichprobe kann auch durch
Homonyme abgedeckt sein. Es gibt noch keine manuelle Prüfung jeder
einzelnen Bedeutungszuordnung.
