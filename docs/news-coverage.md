# Wie viel Zeitungsdeutsch versteht die GG?

[Aktuelle Untersuchung der syntaktischen Fehlerschwerpunkte](news-syntax.md)

Der [vollständige Lauf QF2 für GG 1341](news-syntax.md#stand-qf2-am-1-januar-2027)
erreichte 55,36 % auf den 5.000 Leipziger Entwicklungssätzen. Gegenüber
GG 1339 kamen 243 Treffer hinzu. Vier frühere Treffer überschritten das
Zeitlimit. Sämtliche 99 Ressourcenabbrüche stehen im Nenner.

## Getrennte Messungen

Die bisherige [Fehlerlokalisierung](grammar-localization.md) arbeitet mit
2.199 Entwicklungseingaben aus UD German GSD und HDT. Für GG 1336
(`2b38bf5`) ergaben sich 853 Analysen mit allen Startsymbolen. Davon
gelangen 774 auch mit den drei Satzstartsymbolen. Die 79 übrigen Treffer
zählen nur in der weiter gefassten Metrik. Die Analyse eines Textes kann
trotzdem falsch sein. Beide Kennzahlen messen nur, ob eine vollständige
Ableitung existiert.

Als unabhängige Quelle für Nachrichten dient die
[Leipzig Corpora Collection](https://cls.wortschatz-leipzig.de/de?corpusLanguage=deu),
[deu_news_2023_100K](https://downloads.wortschatz-leipzig.de/corpora/deu_news_2023_100K.tar.gz),
Stand 11. Januar 2024. Übernommen werden die 100.000 unveränderten
Textzeilen der Satzdatei. Das ist ein Ersatz für den Test an Nachrichtentexten.
Eine Auswertung gegen die syntaktischen Referenzbäume von TIGER ist damit
nicht möglich. Das Archiv und die Diagnose mit Wortformen bleiben lokal.

Vor dem ersten Lauf wurden die Quell-IDs nach dem SHA-256 von
`GG-news-v1/<ID>` sortiert. Die ersten 50.000 Zeilen dienen zur Entwicklung,
die übrigen 50.000 bleiben für die Abschlussmessung zurück. Die beiden
Mengen haben keine exakt gleichen Texte. Fast identische Agenturmeldungen
und Texte derselben Quelle sind möglich. Es gibt auch Überschriften,
Fremdsprachen, fehlerhafte Zeichen und abgebrochene Zitate. Alle bleiben
im Nenner. Die Skripte prüfen die Prüfsumme des gesamten Archivs.

Für 95 Prozent auf der Prüfhälfte sind mindestens 47.500 vollständige
Treffer nötig. Als strengere Kennzahl werden Satzstartsymbole separat
ausgewiesen. Ein Bericht benennt den gewählten Modus und die Anzahl
der Eingaben. Ein Ergebnis von 95 Prozent mit Fragmenten allein würde
keine Abdeckung von 95 Prozent vollständiger Sätze nachweisen.

## Ausgangslage und Fehlerklassen

Auf den ersten 1.000 Entwicklungszeilen liefert GG 1336 mit allen
Startsymbolen 329 Treffer. In 144 Fällen fehlen lexikalische Kanten,
492 Eingaben bleiben ohne vollständige Analyse und 35 erreichen ein
Ressourcenlimit. Auch bei perfekter Wortabdeckung fehlen hier also
mindestens 477 zusätzliche Analysen für 95 Prozent. Nur ein Teil
der 144 Eingaben wird nach einer lexikalischen Ergänzung sofort lösbar.

Die separate ACE-Diagnose beobachtet den regulären lexikalischen
Reduktionsschritt. Sie meldet alle Positionen ohne überdeckende Kante.
Eine solche Position kann eine fehlerhafte Tokenisierung, Flexion oder
fehlende lexikalische Auswahlbedingung anzeigen. Eine einzelne Lücke ist
kein Beweis für ein fehlendes Lemma. Umgekehrt kann eine Kante aus der
falschen Wortart stammen. Die Diagnose berechnet keine Syntax.

In der ersten Auswertung mit dem Zwischenstand nach den Änderungen an
Präpositionalgruppen und Geldbeträgen erreichten 42.323 von 50.000 Zeilen
den nächsten Schritt. In 7.677 Zeilen fehlten insgesamt 9.466 Positionen.
6.551 Zeilen hatten genau eine Lücke und 1.126 mehrere.
Auf den ersten 1.000 Zeilen war die Menge der betroffenen IDs mit dem
ursprünglichen ACE-Lauf identisch. Die maximale Abdeckung mit diesem
Zwischenstand betrug im Entwicklungsteil 84,646 Prozent. Mindestens
5.177 der 7.677 lexikalisch blockierten Zeilen müssten zusätzlich gelingen,
selbst wenn alle bereits lexikalisch abgedeckten Eingaben analysierbar wären.

## Linguistische Entscheidungen

* **Artikellose Nominalgruppen.** Aufbauend auf der
  [Analyse der GG](pnc.md) und den von
  [Kiss (2011)](https://ids-pub.bsz-bw.de/files/8205/Kiss_Bedingungen_fuer_den_Wegfall_eines_Artikels_2011.pdf)
  untersuchten Bedingungen selektiert *durch* bestimmte erweiterte
  Vorgangsnomina. Ein Genitiv kann die Erweiterung realisieren.
  *Bei laufendem Motor* und *wegen defekter Heizung* verlangen zusätzlich
  einen passenden Zustandsausdruck. Die Beschränkung auf ausgewählte
  Prädikate ist eine eigene konservative Hypothese. Ein produktiv gebildetes
  Partizip allein belegt diese Lesart noch nicht. Koordinierte Adjektive
  dürfen verschiedene Prädikate tragen. Die Kontrollsätze prüfen das
  ebenso wie die Indexbindung und die Quantifizierung.
* **Geldbeträge.** *Eine Milliarde Dollar* enthält ein flektiertes
  Zahlsubstantiv. Die Währung trägt die Betragsvariable. Die Skala ist
  über die Modifikationsrelation angeschlossen. *Mehr als* und *weniger als*
  beziehen sich auf den Betrag. Die [Kongruenz bei Mengenangaben](https://grammis.ids-mannheim.de/systematische-grammatik/1626)
  kann zwischen Menge und Einheiten variieren. Bei einer expliziten Skala
  übernimmt die GG deren Numerus. Die Einheit nach der Zahl bleibt bei
  [Euro](https://www.duden.de/rechtschreibung/Euro_Waehrung) und
  [Dollar](https://www.duden.de/rechtschreibung/Dollar) ohne Plural-s.
  Der bisherige Test *zehn Francs* bleibt gültig. Unbestimmte Formen
  wie *Millionen Euro* sind in dieser Regel noch offen. Ihre unbeschränkte
  Zulassung erzeugte bei *drei Millionen Euro* eine zweite Deutung von
  *drei* als Uhrzeit.
* **Valenz und Flexion.** Das Skript `frame_evidence.py` untersucht
  finite Verben mit explizitem Subjekt und einem nominalen, morphologisch
  als Akkusativ belegten Objekt. Getrennte Partikeln werden mit ihrem
  Verb zusammengeführt. Zusätzliche Ergänzungen, Reflexiva und PP-Objekte
  bleiben aus dieser Stichprobe heraus. Die Belege stammen aus den
  vier Trainingsdateien von [UD German HDT r2.17](https://github.com/UniversalDependencies/UD_German-HDT/tree/r2.17)
  (153.035 Sätze, [Universität Hamburg, CC BY-SA 4.0](https://universaldependencies.org/treebanks/de_hdt/index.html)).
  631 Lemmata haben mindestens zwei verschiedene nominale Objektlemmata.
  Bei *verwalten* sind es zehn in elf verschiedenen Texten. Das liefert
  Kandidaten für eine lexikographische Prüfung. Es begründet weder eine
  obligatorische Ergänzung in jeder Lesart noch die automatische Erzeugung
  aller Valenzrahmen. Die GG nutzt ihre Flexionsklassen und
  [Partikelregeln](https://grammis.ids-mannheim.de/rechtschreibung/6153).
  Die beiden Rahmen von *abkühlen* trennen verursachte und selbständige
  Zustandsänderung. Der Abgleich der Präteritalformen deckte unter anderem
  die Verwechslung von *gewannen* und *gewonnen* auf. Die Kontrolle nutzt
  unter anderem die Einträge zu [*gewinnen*](https://www.duden.de/rechtschreibung/gewinnen),
  [*verzeihen*](https://www.duden.de/rechtschreibung/verzeihen),
  [*erweisen*](https://www.duden.de/rechtschreibung/erweisen),
  [*zerreißen*](https://www.duden.de/rechtschreibung/zerreiszen)
  und [*vertuschen*](https://de.wiktionary.org/wiki/vertuschen).
* **Ergebnisse.** In *das 2:1* ist der Spielstand ein neutrales Nomen.
  In *mit 2:1* regiert die Präposition den Dativ. In *2:1 gewinnen* ist
  das Ergebnis ein ereignisbezogener Modifikator. *Es steht 2:1* hat ein
  expletives Subjekt und eine obligatorische Ergebnisergänzung. Die
  besondere Kasuslizenz für deren Nullartikel folgt der Architektur der
  Funktionsverbgefüge. Sie verhindert, dass die übrigen Verben einen
  bloßen Spielstand als gewöhnliches Objekt auswählen können. Bei der
  Modifikation trägt das Ereignis den lexikalischen Prädikatsnamen und
  einen eindeutigen Ursprung für die Ergebnisangabe. Das schließt auch
  zwei unmittelbar aufeinanderfolgende Ergebnisangaben aus. Der Zahlenwert
  bleibt als CARG erhalten. Die Regeln geben syntaktische Verträglichkeit
  wieder. Sie entscheiden weder über die Reihenfolge der Teams noch
  über die Plausibilität eines Unentschiedens bei *gewinnen*. Bei
  Überschneidung hat die bestehende Uhrzeitenerkennung Vorrang.
* **Koordination ohne Artikel.** Bei *Kind und Hund* verlangt jedes
  Nomen für sich einen Artikel. [Heycock und Zamparelli, Coordinated Bare
  Definites](https://www.lel.ed.ac.uk/~heycock/coordination/bare-nouns-coord10.pdf)
  beschreiben, wie die Koordination zählbare Bare Singulare in mehreren
  Sprachen lizenziert. Die folgende deutsche HPSG-Umsetzung ist eine
  eigene Hypothese. Die Konjunktion verbindet zwei flektierte,
  unmodifizierte nominale Köpfe mit offenem Artikelplatz und gleichem
  Kasus. Erst die vollständige Koordination sättigt beide Plätze.
  Die gemeinsame Gruppe ist pluralisch. Die MRS führt drei verschiedene
  Indizes und je einen eigenen Quantor mit qeq-Bindung. Die GG lässt die
  Frage nach Definitheit mit `udef_q_rel` offen. Die Lesarten können
  kontextuell bestimmt sein. Die Regel modelliert weder die Vertrautheit
  der Referenten noch die Erwartbarkeit des Paares. Sie verlangt keine
  Liste von Wortpaaren. Eine zusätzliche Ableitung für zwei ohnehin freie
  Nominalgruppen wird durch `--BARE-ARG` vermieden. Die Artikelfreiheit
  von *Vater* als Prädikatsnomen allein macht es noch nicht zu einem
  freien Subjekt. *Sie hilft Mann und Jungen* verlangt am zweiten Nomen
  Dativ. *Sie hilft Mann und Junge* verletzt diese Forderung. Die
  Regel gilt zunächst für *und*. Gemischter Numerus und *oder* werfen
  eigene Kongruenzfragen auf.
* **Wortbildung.** Bei 45 weiteren Erstgliedern wurden mindestens zehn
  verschiedene mögliche Grundwörter in der Vereinigung von GG und den
  lokal vorliegenden deutschen Wiktionary-Substantiven gefunden. Gezählt
  wurden unterschiedliche kleingeschriebene alphabetische rechte Stämme
  ab drei Zeichen, die selbst als Nomen vorliegen. Insgesamt waren für
  *Rad-* 48 solche Segmentierungen möglich. Die Zählung liefert Kandidaten
  und kann zufällige Zeichenfolgen einschließen. Die manuelle Auswahl
  berücksichtigt die Bedeutung und die [Fugenanalyse der GG](compounds.md).
  Beispielsweise würde eine mechanische Rückführung von *Ent-* auf *Ente*
  bei *Entbündelung* scheitern. In 118 Familien prüfen 323 Proben die
  Fugen und konkurrierende Namensanalysen. Ein vorhandenes *s* kann
  zum Anfang des zweiten Stammes gehören, etwa in *Radsport*.
* **Wörterbuchköpfe.** Die GG flektiert ein neues Kompositum wie
  *Radkränze* am rechten Rand. ACE kann jedoch die unabhängige
  [Wörterbuchtabelle](wiktionary.md) für *Kutschern* erst nach Abtrennen
  des Präfixes *Panzer-* nachschlagen. Beim Aufbau der Ableitung liegt
  der geprüfte Dativ Plural damit schon vor der Zusammensetzung vor.
  `--JOIN-AFTER` macht die Reihenfolge von der Flexionsklasse abhängig.
  Das ist eine Eigenschaft des Tabellenzugriffs. Linguistisch trägt
  weiterhin das Gesamtwort die Flexionsmerkmale seines Kopfes. Das
  Kompositum erbt den semantischen Anknüpfungspunkt, und Satzzeichen
  kommen erst nach Abschluss der Wortbildung hinzu. Die selbständigen Lexeme *En*
  und *Ern* sind mit produktiven Endungen homograph. Als rechtes Glied
  benötigen sie eine sichtbare Grenze. So entfallen *Datenbank + En*,
  *Lehrer + En* und *Holz + Ern*. Die isolierten Wörter bleiben im
  Lexikon. Eine absichtlich zusammengeschriebene Neubildung
  mit dieser Lesart ist eine Grenze der Abdeckung.
  [Teil](https://www.duden.de/rechtschreibung/Teil) hat getrennte
  Lesarten für Anteil und Einzelstück. Die lexikalisierten Wörter
  [Haarteil](https://www.duden.de/rechtschreibung/Haarteil),
  [Ersatzteil](https://www.duden.de/rechtschreibung/Ersatzteil) und
  [Bestandteil](https://www.duden.de/rechtschreibung/Bestandteil)
  behalten ihre jeweiligen Genusbedingungen.
* **Herkunftsangaben.** Das
  [amtliche Regelwerk](https://grammis.ids-mannheim.de/rechtschreibung/6195)
  verlangt Großschreibung bei geografischen Ableitungen auf *-er*.
  Bei den 109 entsprechenden Altbeständen im Kernlexikon und 100
  ergänzten Formen gilt eine gemeinsame Klasse. Sie verlangt eine
  großgeschriebene, attributiv verwendete Form ohne Adjektivflexion.
  Ausgangspunkt für die Auswahl waren im HDT-Training vorangestellte
  Attribute mit dem STTS-Tag ADJA, der Relation amod und einer
  Großschreibung außerhalb der ersten Wortposition. Die Auswahl wurde
  manuell geprüft. Darunter sind Stammanpassungen wie *Dresdner* und
  *Ratinger*. Weitere Ortsbelege stammen aus der Entwicklungsanalyse,
  etwa *Wunsiedler* und [*Helmstedter*](https://www.stadt-helmstedt.de/rathaus/presse/aktuelles/artikel/nachlass-bietet-schatz-fuer-helmstedter-stadtarchiv.html).
  Die Großschreibung allein erlaubt keinen beliebigen Namen als Attribut.
  Einwohnerbezeichnungen wie
  [*Schweizer*](https://www.duden.de/rechtschreibung/Schweizer_Einwohner)
  flektieren nominal. Die Speise
  [*Hamburger*](https://www.duden.de/rechtschreibung/Hamburger_Speise)
  erhält zusätzlich zum regulären Plural eine Variante mit *-s*.
  Bei ausgelassenen Bezugsnomen bleibt eine kontextabhängige
  Adjektivellipse möglich.

## Zusätzliche Diagnose nach der lexikalischen Filterung

`lexical_profile.py` vergleicht die Kategorien der verbliebenen Kanten
mit den unabhängig annotierten STTS-Tags. Der Vergleich findet erst
nach dem ACE-Lauf statt. Mehrwortkanten und geteilte Tokens bleiben
bei unsicherer Zuordnung außen vor. Abweichungen zwischen den
Annotationssystemen, unterschiedliche Großschreibung und Segmentierung
können Treffer vortäuschen. Ein von GG als Name analysiertes NN kann
beispielsweise eine Marke sein. Der Test prüft bei Nomina das Prädikat
`named_rel` und unterscheidet dabei keine gespeicherten und geratenen Namen.

Beim Zwischenstand nach der Erweiterung der Erstglieder, vor dem
Umbau der Tabellenflexion und der Ortsadjektive, gab es 1.119
Nullergebnisse bei vollständig überdecktem lexikalischem Gitter.
288 davon enthielten mindestens ein NN mit ausschließlich
Namensanalysen. Bei 151 von 877 analysierten Eingaben trat dasselbe
Signal auf. Es betraf 369 von 4.071 gegenüber 189 von 2.376 überprüften
NN-Positionen. Satzlänge und Zahl der Nomen beeinflussen die Satzquoten.

Für 186 der 288 Eingaben ließ sich anhand der annotierten Flexion
ein Nomen durch ein häufiges Vergleichswort ersetzen. Bei 178 war eine
zweite, unauffällige NN-Position für ein Kontrollexperiment vorhanden.
`profile_probes.py` hat pro Eingabe je eine Position vor dem Parsen
ausgewählt. Die beiden Eingriffe werden am unveränderten Ausgangssatz
getrennt ausgeführt. In drei Fällen half nur der gezielte Austausch,
in zwei nur der Kontrolleingriff. 172 Paare blieben beiderseits ohne
Ableitung. In einem Paar erreichte der gezielte Austausch das Limit.
Diese fünf unterschiedlichen Erfolge sind keine belastbare Evidenz
für eine breite Lockerung. Eine Ersetzung verändert auch die Bedeutung
und kann die Valenz oder die Artikelfähigkeit beeinflussen. Diese
Diagnoseergebnisse fließen nicht in die Abdeckung ein.

## Zwischenmessung vor der Ergänzung der Steigerungsformen

Die Messung bezieht sich auf den Stand mit Komposita auf flektierten
Wörterbuchköpfen und Herkunftsadjektiven. Spätere Änderungen sind hier
noch nicht enthalten. Alle Werte stammen aus dem Entwicklungsteil.

| Quelle und Stand | Eingaben | alle Startsymbole | davon Satz | davon nur Fragment | lexikalisch blockiert | ohne Ableitung | Limit |
|---|---:|---:|---:|---:|---:|---:|---:|
| GSD/HDT 1336 | 2.199 | 853 | 774 | 79 | 142 | 1.149 | 55 |
| GSD/HDT Zwischenstand | 2.199 | 878 | 797 | 81 | 143 | 1.114 | 64 |
| Nachrichten 1336 | 1.000 | 329 | 315 | 14 | 144 | 492 | 35 |
| Nachrichten Zwischenstand | 1.000 | 342 | 328 | 14 | 131 | 492 | 35 |

Die Satzspalte beruht auf einem zweiten Lauf über die Treffer.
Die letzten drei Spalten beschreiben die Fehlschläge des ersten Laufs.
Auf den Nachrichten entstanden 14 neue Treffer, einer entfiel. Die
Analyse des Namens *Bayerische Staatsgemäldesammlungen* hatte zuvor
vom Rückgriff auf ein unbekanntes Namenswort profitiert. Mit der
korrekten Pluralanalyse des zweiten Wortes fehlte eine Lizenz für den
großgeschriebenen Bestandteil des Eigennamens. Im GSD/HDT-Lauf fielen
drei frühere Treffer ans Ressourcenlimit, ein isolierter Titel
(*DVD-Audio :*) verlor die generische Namenslesart.

Im Worttest auf 50.000 Nachrichten waren 42.714 Zeilen vollständig
lexikalisch überdeckt (85,428 %). Die 7.286 verbleibenden Zeilen
enthielten 8.901 Lücken. Gegenüber der ersten Wortmessung kamen 391
Zeilen hinzu, ohne Verluste bei dieser Kennzahl. Unter den 391 gelangen
79 Satzanalysen, 296 blieben ohne Ableitung und 16 erreichten ein Limit.
Die 79 sind keine Schätzung für das gesamte Korpus. Nur die zuvor
blockierte Teilmenge wurde in diesem Vergleich syntaktisch analysiert.

### Gegenprobe zur Zeichensetzung

Auf den ersten 1.000 Zeilen enthielten 154 ein doppeltes Anführungszeichen
oder einen typografischen Apostroph. Der Zwischenstand lieferte hier
13 Treffer, GG 1336 zwölf. Bei 53 Zeilen ergab die Folge der doppelten
Anführungszeichen keine einfache Folge vollständiger Paare, eine weitere
enthielt nur den Apostroph. Die übrigen 100 enthielten Paare der Form
„…“, “…” oder »…«, «…» und gerade doppelte Zeichen. 80 davon scheiterten
ohne Ressourcenabbruch. Das Löschen aller Anführungszeichen ermöglichte
in vier Fällen einen Satztreffer, die Vereinheitlichung auf gerade
Zeichen bei 55 betroffenen Eingaben in keinem. Die Änderungen können
die Konstruktion und Bedeutung verändern. Keiner dieser Eingriffe geht
in die Messung ein. Die Gegenprobe liefert keinen Grund für eine
allgemeine Aufweichung der
[Redewiedergabe nach § 79](https://grammis.ids-mannheim.de/rechtschreibung/6211).

### Flexion und Rektion

* In der [Komparation](https://grammis.ids-mannheim.de/kontrastive-grammatik/3931)
  muss der Umlaut vor dem Suffix der Steigerungsstufe verfügbar sein.
  Die bisher fehlenden Abbildungen *-ark → -ärk* und *-arg → -ärg*
  greifen nur unter der lexikalischen Umlautbedingung. Die selbständige
  Adverblesart *stärker* wird durch *stark* plus Komparativ ersetzt.
  Eine valenzfreie Lesart von *scharf* steht neben *scharf auf*.
* Das [Quantifikativpronomen](https://grammis.ids-mannheim.de/progr%40mm/5206)
  *allem* erhält den Dativ Singular Neutrum. Der Quantifikativartikel
  im Singular verlangt ein mit artikellosem Gebrauch verträgliches
  Nomen. Diese Eigenschaft ist eine Annäherung an die nichtzählbare
  Verwendung. Weder alle möglichen Umdeutungen noch alle Ausnahmen
  sind damit erklärt. Das Mehrwortadverb *vor allem* bleibt erhalten.
* Ungefähre Mengen *hunderte*, *tausende* sind als Quantifikatoren
  mit Pluralkongruenz und als selbständige Pluralnomina verfügbar.
  [Beide Schreibungen](https://www.duden.de/sprachwissen/rechtschreibregeln/Gro%C3%9F-%20und%20Kleinschreibung)
  sind möglich. Die exakte Kardinalzahl *hundert* bleibt getrennt.
  Bei *von*-Gruppen bleibt auch Anbindung an ein passendes Verb möglich.
* *Oberhalb*, *unterhalb*, [*aufseiten*](https://www.duden.de/rechtschreibung/aufseiten)
  und [*vonseiten*](https://www.duden.de/rechtschreibung/vonseiten)
  erhalten einen Genitivrahmen. Dieser deckt die Verwendung mit *von*
  oder abweichenden regionalen Kasus noch nicht systematisch ab.

### Mehrteilige Eigennamen

[§ 60](https://grammis.ids-mannheim.de/rechtschreibung/6195) umfasst
auch die adjektivischen Bestandteile institutioneller Namen. In den
vier HDT-Trainingsdateien finden sich 3.765 als `ADJA` und `amod`
annotierte großgeschriebene Attribute links von einem nominalen Kopf
nach Ausschluss von Satzanfang, vorangehender Interpunktion und
unflektierten Formen auf *-er*. Darunter sind auch Fachausdrücke,
die keine Eigennamen sind. HDT liefert Kandidaten, keine automatische
Zuweisung einer Namenslesart. Ein weiterer Beleg ist die Eigenbezeichnung
der [Bayerischen Staatsgemäldesammlungen](https://www.pinakothek.de/de/museum).

[Der Generator](../scripts/institution_names.py) erzeugt 110 Formen für
44 geprüfte Kombinationen. Die flektierte Form realisiert den Eigennamen
mit einer gemeinsamen Semantik (`named_rel`, Grundform unter `CARG`).
Die Formen verteilen sich nach Kasus und Numerus. Die schwache Flexion
verlangt einen definiten Spezifikator. *Die deutsche Bank* bleibt eine
reguläre Adjektiv-Nomen-Gruppe. Die Auswahl erfasst keine freien
Kombinationen beliebiger großgeschriebener Adjektive. Artikellose
Verwendungen und komplexe Binnenmodifikationen sind noch offen.

Bei *Deutsche Presse-Agentur* konkurriert eine Analyse des Bindestrichworts
als Doppelname mit der regulären Aufteilung. Eine Tokenregel hängt das
Satzzeichen auf dem parallelen Namenspfad an und lässt es auf dem
regulären Pfad für die andere Analyse verfügbar. Beide Pfade unterliegen
der normalen Interpunktion. Die Tests prüfen auch *Anna Müller-Schmidt*.

### Verbstämme, Valenz und Stoffnamen

Wortformen aus dem Wörterbuch dienen als Suchhinweise. Ein Treffer im
Paradigma belegt weder die richtige Lesart noch ihre Valenz. Für
[88 geprüfte Rahmen](../tests/news_verbs.tsv) gibt es Satzproben in
mehreren Formen. Für [trennbare Verben](https://grammis.ids-mannheim.de/fragen/6722)
ist das Verhältnis zwischen Verbzweitstellung, Verbendstellung und Partizip
entscheidend. *Umfahren* liefert zwei Lexeme. *Er umfährt das Hindernis*
hat das Partizip *umfahren*, *er fährt den Pfosten um* hat *umgefahren*.
Bei [anwenden](https://www.duden.de/rechtschreibung/anwenden) gelten
*angewandt* und *angewendet*.

Ein fakultiver Dativ an erster Stelle der Komplementliste war bei mehreren
Partikelverben in der Verbzweitstellung nicht mehr als volle NP realisierbar.
Die Lesart mit offener Empfängerrolle und die mit explizitem Dativ haben
jetzt getrennte Valenzrahmen. Die [Tests](../tests/news_verbs.py) prüfen
auch die Rollenindizes, etwa in *Er sichert der Frau den Erfolg zu*.
Die Änderung betrifft im Wörterbuchgenerator nur die ausgewählten Rahmen
von *anlasten* und *zusichern*. Für diesen Schritt wurden die betroffenen
Einträge und die Lesartentabelle synchron geändert. Eine vollständige
Neugenerierung des Wörterbuchs steht aus.

Das [transitive hängen](https://grammis.ids-mannheim.de/fragen/78) flektiert
schwach, ebenso [aufhängen](https://www.duden.de/rechtschreibung/aufhaengen).
Das intransitive Zustandsverb behält *hing* und *gehangen*. Die historische
Null in der Tabelle zur PP-Anbindung für *Peter hat das Bild an die Wand
gehängt* war eine Lücke. Im neuen Lauf gibt es acht Bäume. Die Tests
prüfen ausdrücklich, dass *Bild* als Objekt und die Richtung als Modifikator
des Aufhängens analysiert werden können. Daneben entstehen durch die
Kasusgleichheit beider Nominalgruppen, die tiefe PP-Anbindung und das
Vollverb *haben* mit sekundärer Prädikation auch wenig plausible Lesarten.
Die acht Bäume sind kein Goldstandard.

[Stoffnamen](https://grammis.ids-mannheim.de/terms/view/248) wie *Holz*
erlauben im Singular die Stofflesart ohne Artikel, daneben bleibt *Hölzer*
möglich. Wo die zählbare Lesart eine andere Bedeutung hat, etwa bei
*Ton* als Klang gegenüber dem Material, gibt es eigene Prädikate.
Der Test unterscheidet auch die Eigennamen *Twitter* und *Nord Stream*
von den Verbstämmen in *twittern* und *streamen*.

### Messstände vor der Partitivkonstruktion

Nach den Korrekturen an Quantifikatoren, Adjektiven und Genitivpräpositionen
erreichten 42.827 der 50.000 Entwicklungszeilen vollständige Wortabdeckung.
Die Erweiterung um die institutionellen Namen wurde außerdem an 16 betroffenen
GSD/HDT-Eingaben und 248 Nachrichten isoliert untersucht. Dabei kamen
6 bzw. 58 Satzanalysen hinzu. Die Auswahl anhand der Namensformen dient
der Diagnose und erlaubt keine Hochrechnung auf fremde Nachrichten.

Nach Namen, Verben und Stoffnamen waren 43.251 Zeilen lexikalisch
vollständig (86,502 %). 6.749 Zeilen hatten noch 8.277 problematische
Positionen. Gegenüber der ersten Wortmessung kamen 929 vollständige
Zeilen hinzu und eine ging verloren. Auf den ersten 1.000 Nachrichten
lieferte ein direkter Lauf mit den drei Satzstartsymbolen 331 Treffer,
509 ohne vollständige Ableitung, 125 mit Wortlücken und 35 am Limit.
Auf GSD/HDT gelangen 888 Analysen einschließlich Fragmenten, davon
807 als Sätze. 37 vorher fehlende Sätze kamen hinzu. Vier frühere
Satztreffer erreichten ein Ressourcenlimit.
Die 315 Satztreffer von GG 1336 waren alle enthalten. Bei der Erstfassung
wurden die Satzstartsymbole nur auf den 329 Treffern mit allen
Startsymbolen erneut geprüft.

### Gebundene Ergebnisse

Der einzelne Verlust bei der Wortabdeckung betraf die Zeichenfolge
*1:3-Pleite*. Eine eigene Zerlegung bindet ein Paar nichtnegativer
ganzer Zahlen ohne führende Nullen mit Bindestrich an ein groß
geschriebenes nominales Zweitglied. Das Ergebnis wird als unveränderlicher
Modifikator mit dem Index des Nomens verknüpft und bleibt als Zeichenfolge
unter `CARG` erhalten. Der nominale Kopf trägt die Flexionsmerkmale.
Die [Kontraste](../tests/verb_scores.py) umfassen auch Getrenntschreibung,
Kongruenz und die Abgrenzung von Uhrzeiten. Wertpaare ohne führende Nullen
können auch Verhältnisse ausdrücken. Die Ergebnislesart unterscheidet das
noch nicht. In den 94 Nachrichten mit dem Muster `\b\d+:\d+-\w+` waren
zuvor alle 94 lexikalisch blockiert. Danach waren 75 vollständig
überdeckt, 30 davon ergaben eine Satzanalyse, 40 keine und 5 erreichten
eine Ressourcengrenze. Dies ist eine Messung an der betroffenen Teilmenge.

### Nominalgruppen als Eingriff

Das Skript `phrase_probes.py` ersetzt zusammenhängende, nicht eingebettete
Testbereiche durch flektierte Nominalgruppen. Kasus, Numerus und im
Singular Genus kommen aus der Annotation. Präpositionen bleiben stehen,
auch in Verschmelzungen wie *im*. Nicht zusammenhängende Bereiche,
Koordination, Apposition, Nebensätze und unsichere Grenzen werden
ausgespart. Bei verschachtelten Kandidaten hat die äußere Gruppe Vorrang.
Die Diagnose kann auch eine Valenz- oder Bedeutungsänderung messen.
Sie ist kein Nachweis für eine bestimmte fehlerhafte Regel.

In einem Durchlauf auf GSD/HDT mit 808 Satztreffern und 1.103 Eingaben
ohne vollständige Ableitung gab es 913 geeignete Fehlschläge. 111
gemeinsame Ersetzungen führten zu einem Satztreffer, in 798 Fällen
blieb die Ableitung aus und viermal griff ein Limit. In der Kontrollgruppe
blieben 648 von 698 Treffern erhalten, 48 gingen verloren und zwei liefen
ins Limit. In der zweiten Runde wurden erfolgreiche Mehrfachänderungen
einzeln ausgeführt. Bei 98 verschiedenen Ausgangssätzen genügte bereits
eine einzige Ersetzung. Keine dieser künstlichen Eingaben zählt als
erfolgreich analysierter Korpussatz.

### Partitive Pronomen

Das [IDS zur partitiven Konstruktion](https://grammis.ids-mannheim.de/kontrastive-grammatik/3756)
motiviert eine Trennung der Auswahl von der Bezugsgruppe. Der Kopf
trägt in *einem der Kinder* den Dativ und bleibt singularisch. Die
Gruppe steht im Genitiv Plural. *Einem von uns* enthält stattdessen
eine von-PP mit Dativ. Das Genus kann bei nominalen Bezugsgruppen
die Form des Kopfes einschränken. Persönliche Pronomen liefern häufig
keine Genusinformation. Die Regel setzt keine Personengleichheit voraus.
Das lexikalische Merkmal `--PARTITIVE` erlaubt die Konstruktion bei
*ein-*, *kein-* und *jed-* und unterscheidet sie von *etwas* und
*nichts*. Das ist eine Beschränkung am Lexem, daher berührt sie die
Selektion von Frageinhalten in *Er fragt mich etwas* nicht.

`member_of_rel` teilt sein Label mit dem abstrakten Nomen im Restriktor
des Quantors. ARG1 bezeichnet das ausgewählte Element, ARG2 die Menge.
Die von-PP behält ihre präpositionale Relation. Die 80 Fälle in
`tests/partitives.py` prüfen unter anderem die Zuordnung dieser Argumente.

In 369 Entwicklungszeilen mit möglichem Genitiv nach solchen Pronomen
stieg die Zahl vollständiger Satzanalysen von 16 auf 94. 79 Treffer
kamen hinzu, davon einer mit zuvor lückenhaftem Wortzugriff. Ein früherer
Treffer erreichte das Speicher- oder Zeitlimit. Die Auswahl prüft
Wortfolgen und enthält auch andere Konstruktionen.

### Beruf, Amt und Personenname

In den vier Trainingsdateien von UD German HDT gab es 5.425 direkt
verbundene, groß beginnende Paare NOUN + PROPN ohne vorausgehendes
DET, ADJ, PROPN, NOUN oder NUM. 3.240 hatten ein weiteres PROPN
rechts. Die Zahlen enthalten auch andere Relationen als Titel.
Aus dieser Evidenz und der Prüfung des Wortschatzes entstand eine
Liste von 155 zusätzlichen Bezeichnungen für Personen. Die Grundform
ist an den folgenden Personennamen gebunden. *Trainer schläft* bleibt
ausgeschlossen. Eine Bindestrichbildung wie *US-Präsident* ist möglich,
wenn ihr Kopf ein solcher Titel ist.

Für [Professor Müllers Buch](https://grammis.ids-mannheim.de/fragen/20)
trägt der Name das Genitivzeichen. Im Gegensatz dazu verwendet
*das Buch des Professors Müller* die reguläre Nominalflexion.
`--TITLE-ONLY` betrifft den offenen Artikelplatz der Titelverbindung.
Das Merkmal wird bei einer Koordination wie *Frau Müller und die Kinder*
nicht auf den zweiten Konjunkt übertragen. Der Titel teilt seine
Referenz und sein Label mit dem Namen. Die Namensbestandteile bleiben
über `compound_rel` verbunden. Die Analyse schreibt einer Person
kein Geschlecht aufgrund eines geratenen Vornamens zu.

Der Wörterbuchimport unterscheidet Orts- und Personennamen mit gleicher
Schreibweise. Für 11.961 bereits aufgenommene Schreibweisen stieg die
Zahl der lexikalischen Zeichen von 12.067 auf 12.474. Dieselbe Sortierung
und derselbe Artikeltyp werden nur einmal angelegt. Abweichende
Genusangaben innerhalb derselben Klasse werden zusammengeführt.
Eine Vermutung zu einem unbekannten ersten Namensteil verlangt
einen lexikalisch belegten Personennamen auf der rechten Seite.
Eine Vermutung ist kein Genitivzeichen.

Auf 1.399 Entwicklungszeilen mit einer der Berufsbezeichnungen oder
einem schon vorhandenen Titel vor einem großgeschriebenen Wort stieg
die Anzahl der Satztreffer von 224 auf 359. 143 kamen hinzu, vier
frühere Treffer scheiterten und vier erreichten das Limit. Diese
Zwischenmessung lag vor der Erweiterung der Doppelnamen. Die
Stichprobe schließt zahlreiche Verwendungen ohne Titel ein.

Von den vier grammatischen Verlusten enthielten zwei einen doppelten
Vornamen. `scripts/given_names.py` gewinnt 1.595 einfache Vornamen aus
expliziten Vornamenslesarten des gleichen Wiktionary-Dumps. Im HDT-Training
gab es 52 verschiedene Bindestrichbildungen aus je zwei solchen Komponenten
mit PROPN-Markierung und ohne gleichlautenden KEYTAG im Grundlexikon.
Die Tokenregel prüft beide Teile getrennt, behält den ganzen Namen als
CARG und lässt die reguläre Tokenisierung daneben bestehen. Ein passender
Mehrworteintrag wie *Hans-Peter* hat Vorrang. Eine bloße Analogie zu einem
Familiennamen erzeugt keine zusätzliche Analyse. Beide Zeilen mit
*Frank-Walter Steinmeier* gelangten bei der Einzelprüfung zur Satzanalyse.
Bei den zwei übrigen Zeilen nutzte die frühere Ableitung einen
unmarkierten Namen als vorangestellten Genitiv. So wurde in einem Fall
*Pro* in einem Gruppennamen zum Bezugsnomen eines Possessors.
Die Einzelprüfungen ändern den Messwert der Vergleichsreihe nicht.

### Fokus und Begründung

Das [IDS zu Fokuspartikeln](https://grammis.ids-mannheim.de/systematische-grammatik/408)
unterscheidet Bezugsgrößen verschiedener Komplexität. Die Partikel steht
oft unmittelbar davor. Für *sogar die Kinder* nutzt die GG die vorhandene
NP-Modifikation mit einer qeq-Verbindung zum Quantor. In *auch im Garten*
hat die Partikel den Ereignisindex der lokalen Präposition als ARG1.
Bei einer regierten Präposition wie in *Auch auf ihn wartet sie* bleibt
der Referent des Objekts als Argument von *warten* erhalten. Die GG
unterscheidet diese lokale Assoziation von satzweitem Skopus. Betonung
und Fokusalternativen sind aus dem Schriftbild nicht eindeutig erschließbar.
Ein Filter verwirft die erste von zwei unmittelbar benachbarten identischen
PP-Fokusanalysen. *Auch nur* bleibt möglich.

Das [IDS zur Sonderstellung von denn](https://grammis.ids-mannheim.de/systematische-grammatik/2565)
begründet die Abgrenzung von frei koordinierbaren Wörtern und Nebensätzen.
Am Satzanfang verwendet die GG eine auf V2 beschränkte Diskursverbindung.
Ihr linkes Argument wird aus dem Kontext erschlossen. Diese technische
Verwendung der Koordinationssemantik lizenziert keine NP-Koordination mit
*denn*. Zwischen zwei Teilsätzen bleibt die bestehende Begründungsrelation
erhalten. Die Abtönungspartikel in *Wer schläft denn?* hat einen eigenen
Eintrag und füllt das Vorfeld nicht allein. Uninterpunktierte
Adjektivformen markieren ihr rechtes Ende explizit als kommalos.
Das verhindert, dass ein fehlendes Komma nach *müde* durch eine noch
unbestimmte Merkmalsstruktur ergänzt wird.

### Zwischenergebnisse zu Namen, Fokus und Konnektoren

Nach dem Ausbau der Namen und vor der Fokusänderung stieg die
Wortabdeckung auf 43.624 von 50.000 Entwicklungszeilen (87,248 %).
Alle 43.251 zuvor abgedeckten Zeilen blieben erhalten. Von den 373
zusätzlich abgedeckten Zeilen erreichten 44 eine vollständige
Satzanalyse, 319 blieben ohne Ableitung, zehn erreichten ein Limit.
Der Worttest ist eine notwendige Vorprüfung. Ein vollständiger Pfad
durch das Lexikon kann syntaktisch unbrauchbar sein.

Für einen paarweisen Vergleich wurden 1.215 Zeilen mit einem
Fokuspartikel-Kandidaten vor einem möglichen nominalen oder
präpositionalen Bezugsausdruck am Satzanfang sowie Zeilen mit
anfänglichem *Denn* ausgewählt. Bei identischen Satzstartsymbolen
und Ressourcenlimits gelangen vor dem Eingriff 201, danach 450
vollständige Analysen. Alle früheren 201 Treffer blieben erhalten.
Die kombinierte Änderung umfasste auch Doppelnamen und eine
Korrektur der Partitivselektion. Die Differenz kann daher weder
allein den Partikeln noch dem Gesamtkorpus zugerechnet werden.

Auf GSD/HDT ergaben sich bei diesem Stand 822 Satztreffer gegenüber
774 für GG 1336. Mit Fragmenten waren es 902. 67 Satztreffer kamen
hinzu, zwölf frühere Satztreffer ergaben keine Analyse und sieben
erreichten ein Limit. Die Kontrolle der Bäume zeigte, dass einige
vermeintliche Verluste auf fehlerhaften Genitiven beruhten. So hatte
*17.45 Uhr* einen Besitzer namens *17.45*. Die folgende Korrektur
erkennt eine Punktuhrzeit vor *Uhr* vor der Erkennung technischer
Versionsnummern. Der Stundenbereich reicht von 0 bis 23, der
Minutenbereich von 00 bis 59. Der Wert in der MRS behält den Punkt.

### Vornamen als unabhängige Evidenz

Die [Berliner Vornamenstatistik](https://github.com/berlin/haeufige-vornamen-berlin/tree/34ce79c5eccb7bc1f24087a7a3edb1a100bf39e4)
des Landesamts für Bürger- und Ordnungsangelegenheiten ist unter
[CC BY 3.0 DE](https://creativecommons.org/licenses/by/3.0/de/) veröffentlicht.
Für die zwölf Jahre von 2012 bis 2023 aggregiert das Skript häufige und
seltene Formen über Bezirke, Positionen und Geschlechtsangaben hinweg.
Einmalige, nicht ausgewiesene Namen gehen nicht in die Summe ein.
Mindestens zehn Nachweise in insgesamt mindestens drei Jahren und
eine einfache Schreibung mit mindestens drei Buchstaben ergeben
4.050 Kandidaten. Die Schwellen sind eine konservative Heuristik.
Sie bevorzugen jüngere und in Berlin verbreitete Namensformen.

Der Eintrag ist gebunden und kann keine freie NP und keinen Genitiv
bilden. Ein natives Lexem hat Vorrang. Nur vor einem unbekannten,
großgeschriebenen Familiennamen steht diese zusätzliche Analyse
zur Verfügung. Die GG leitet kein Geschlecht aus den Häufigkeiten ab.
So kann *Torsten Burrichter* als Personenname analysiert werden.
Ein geläufiges Gattungswort als Familienname, etwa *Bourgeois*, bleibt
ohne eigene Evidenz eine Lücke. Bei *Frau Doktor* und *Frau Mitterrand*
liefert die Anrede die Genusinformation.

### Gedankenstrich und Ergänzungsstrich

Nach dem [amtlichen Regelwerk zum Gedankenstrich](https://grammis.ids-mannheim.de/rechtschreibung/6209)
kann ein Gedankenstrich einen Wechsel, Zusatz oder Einschub markieren.
Vor einer Konjunktion übernimmt diese die Verknüpfung einschließlich
ihrer Relation. Der Strich fügt keine zweite Koordinationsrelation
hinzu. Ein präpositionaler oder adverbialer Zusatz behält die
Modifikationsanforderung an seinen verbalen Bezugsausdruck. Ein
Einschub hat zwei Grenzen, ein Nachtrag die rechte Satzgrenze.

Die [Regelung zum Divis](https://grammis.ids-mannheim.de/rechtschreibung/6213)
behandelt den Ergänzungsstrich innerhalb von Wörtern. Die Implementierung
verfolgt eine Analyse als Koordination unterhalb des Wortes mit einem
gemeinsamen, sichtbaren Kopf. Das ist eine überprüfbare Modellentscheidung.
Eine alternative Ellipsenanalyse kann insbesondere bei distributiver
Referenz oder abweichender Numeruskongruenz andere Lesarten ergeben.

* Die Tokenabbildung erhält die gewöhnlichen Pfade. Die zusätzliche
  Zerlegung setzt ein lizenziertes Erstglied mit Ergänzungsstrich, ein
  kleingeschriebenes *und* oder *oder* und rechts ein großgeschriebenes
  Wort mit einem zweiten lizenzierten Erstglied voraus.
* Beide gebundenen Zeichen können nur in der gemeinsamen Konstruktion
  vorkommen. Die Formen stammen aus dem Inventar der produktiven
  Komposition und einzelnen weiteren gebundenen Formen. Die Fugen sind
  Teil der jeweiligen Form. *Forschungs-* ist zugelassen, *Forschung-*
  erhält auf diesem Weg keine Analyse.
* Das Grundwort liefert eine flektierte lexikalische Nomenanalyse,
  ihren Kasus, ihre Kongruenz, die Determiniereranforderung und ihren
  semantischen Index. Die Relation `compound_rel` verbindet diesen
  Index mit dem Gruppenindex der Konjunktion. Deren linker und rechter
  Index verweisen auf die beiden Erstglieder. Die Tests kontrollieren
  die Referenzen und die Anzahl der Relationen.
* Die Regel erfasst einen gemeinsamen rechten Kopf. Rahmen mit
  ausgelassenem linken Bestandteil, weitere Konjunktionen und
  Koordination verbaler Präfixe bleiben eigene Aufgaben. Bei mehreren
  möglichen Zerlegungen wird das längste passende Erstglied zuerst
  gewählt. Das kann eine gültige kürzere Zerlegung verdecken.

### Flexionsklassen und Ländernamen

Die bisherige Klasse `nclass-0` legt keinen vollständigen
Flexionsweg fest. Die Überprüfung ihrer 59 Einträge trennt unter
anderem den [s-Plural von Team](https://www.duden.de/deklination/substantive/Team)
und seiner Komposita von *Prinzipien*, *Korpora* und den
Singularformen der Festnamen. Für die Zuordnung wurden auch die
Paradigmen der vorhandenen Wiktionary-Daten herangezogen. Ein
Mehrfachplural wie *Prinzipien* und *Prinzipe* hat nur einen
Singular. Die Prüfregel für ein unpassendes *-e* unterbindet bei
ausgewählten s-Plural-Stämmen nach Artikel die Ausweichanalyse
als Eigenname. Die Prüfregel kann keine Satzanalyse erzeugen.
*Gehäuseinnere* und *Vielfache* erfordern eine getrennte Betrachtung
der Adjektivflexion. Die hier ergänzten Klassen erfassen nicht alle
Nebenformen, etwa alternative Plurale einzelner Fremdwörter.

Für die [Ukraine](https://www.duden.de/sprachwissen/sprachratgeber/Staatennamen)
gilt im Satz der feminine Name mit Artikel. Die GG hatte parallel
zwei neutrale Einträge. Schlagzeilen und artikellose Länderlisten
sind über die Satzanalyse nicht allgemein abgedeckt.

### Was leisten die neuen Konstruktionen?

Zwei gepaarte Zwischenmessungen betrachten unterschiedlich ausgewählte
Teilmengen der 50.000 Entwicklungszeilen. Die Muster dienen allein der
Auswertung. Der Parser erhält die ganze unveränderte Zeile. Beide Läufe
verwenden die Satzstartsymbole. Die Zugewinne sind keine Prognose für die
Prüfhälfte und dürfen wegen möglicher Überschneidungen nicht addiert werden.

| Auswahl | Zeilen | Vorher | Nachher | Treffer verloren | Neu am Limit |
| --- | ---: | ---: | ---: | ---: | ---: |
| zwei freistehende Striche oder einer vor ausgewählten Konnektoren, Präpositionen oder Adverbien | 1.417 | 98 | 242 | 0 | 15 |
| Wort mit Ergänzungsstrich vor *und*, *oder*, *sowie* oder *bzw.* und weiterem Wort | 867 | 0 | 62 | 0 | 3 |

Die erste Messung ging der Ergänzung von Nebensätzen voraus. Ein
eingeschobener oder nachgetragener Nebensatz muss selbst als freie Angabe
lizenziert sein. Ein vom Verb geforderter *dass*-Satz lässt sich so nicht
als freier Nachtrag unterbringen. Das Abgrenzungszeichen übernimmt die
Funktion des Kommas an dieser Grenze. Die innere Verbstellung und die
Anschlussbedingungen des Nebensatzes bleiben erhalten.

In der zweiten Messung enthielt die erste Ableitung aller 62 neuen
Treffer die Regel `shared-compound`. Das allein bestätigt die Wortgrenze
noch nicht. Deshalb wurden 45 im Lexikon belegte komplexe Erstglieder
ergänzt. Für 44 sind dort mindestens zwei verschiedene Fortsetzungen
belegt, für *Straßenbahn* eine. Bei *Schul- oder Kindergartentag* bleibt
*Tag* als Grundwort. Die erneute Prüfung mit diesen Grenzen ergab 61
Treffer im Zeitlimit. Eine weitere Zeile gelang erst im Einzelversuch
mit längerer Frist.

Bei den 2.199 GSD/HDT-Eingaben waren nach der ersten Fassung der
Ergänzungsstrichregel 834 vollständige Satzanalysen möglich (37,9 %,
GG 1336 hatte 35,2 %). Hinzu kamen 80 reine Fragmenttreffer. Von den
774 bisherigen Satztreffern blieben 760 erhalten und 74 kamen hinzu.
Sechs der 14 Verluste waren Ressourcenlimits. Unter den übrigen gibt es
einen fehlenden Schlusspunkt und problematische Namen, unter anderem
Produktbezeichnungen mit Versionsnummer. Bei früheren Treffern tauchten
hier auch unbelegte Genitive auf. Ein Ausgleich allein über eine
unmarkierte Genitivform würde die Fehlanalyse wieder einführen.

### Mengen, Richtungen und Quellen

Die [unflektierten Mengenwörter](https://grammis.ids-mannheim.de/kontrastive-grammatik/3610)
*mehr* und *weniger* können mit Pluralen und mit Stoffbezeichnungen im
Singular kombiniert werden. Das schließt einen frei eingesetzten zählbaren
Singular aus. Bei *mehr als zehn Kindern* wirkt die Schwelle auf den
Kardinalwert. Der Kasus kommt weiterhin vom Regens. Ein Substantiv mit
*ein-* verlangt eine eigene Analyse der flektierten Form. Bei Geldbeträgen
bezieht sich die Schwelle auf den Betrag. Die Tests prüfen außerdem, dass
die Zahl in *mehr als zehn Kinder* keine Uhrzeit liefert und dass eine
Schwelle nicht mehrfach auf dieselbe Größenangabe angewendet wird.
Die Konstruktion deckt komplexe Maßphrasen und Vergleiche mit
nachgestelltem Vergleichsstandard noch nicht allgemein ab.

Bei [*in Richtung*](https://www.duden.de/rechtschreibung/Richtung)
unterscheiden die Einträge eine Beschreibung im Genitiv, einen geografischen
Namen und eine artikellose Ortsbezeichnung im Singular. Der Genitiv
braucht ein sichtbares Kasusmerkmal. Die Lesart des Adjektivs *in* wird nur
innerhalb der mehrteiligen Präposition gefiltert. In *die Farbe ist in*
bleibt sie erhalten. Geografische Namen und Himmelsrichtungen können
homograf sein, etwa *Norden*.

Die [Quellenpräposition *laut*](https://grammis.ids-mannheim.de/praepositionen/299306)
regiert Dativ oder Genitiv. Artikellose Singularformen sind auf lexikalisch
ausgewiesene Quellen wie *Polizei*, *Bericht* und *Studie* beschränkt.
Die Auswahl geschieht über das Prädikat des Nomens. Die neue Klasse
ändert die Artikelanforderung außerhalb der Präposition nicht. Die Tests
kontrollieren für beide Präpositionen die Verknüpfung des Ereignisses
mit dem Ziel bzw. der Quelle in der MRS.

### Zahlen bei Personen und Quellenangaben

Nach dem [amtlichen Regelwerk zu Klammern](https://grammis.ids-mannheim.de/rechtschreibung/6208)
und der [IDS-Beschreibung der Nominalphrase](https://grammis.ids-mannheim.de/systematische-grammatik/1483)
kann ein Zusatz die ganze Nominalphrase ergänzen. Die Konstruktion
`person-number-supplement` verlangt eine gesättigte Personenbezeichnung im
Singular und eine vollständig eingeklammerte, ein- bis dreistellige Zahl
ohne führende Nullen. Kasus und Numerus bleiben erhalten. Ein abschließendes
Satzzeichen wird separat verarbeitet. Die MRS speichert die Ziffern als
`CARG` und bindet die Zahl über `ARG1` an den Personenindex. Der semantische
Typ der Person wird durch Unifikation geprüft. Bei unterspezifizierter
Wortbedeutung ist dies kein unabhängiger Nachweis einer Personenreferenz.

In den 272 Entwicklungszeilen mit dem Muster Leerzeichen, öffnende
Klammer, ein bis drei Ziffern und schließende Klammer stieg die Zahl
vollständiger Analysen von 15 auf 71. 57 kamen hinzu, eine entfiel.
Die entfallene Analyse hatte die Zahl als pluralisches Objekt von
*heißen* interpretiert. Drei bisher erfolglose Zeilen erreichten erstmals
ein Zeit- oder Speicherlimit. Gemessen wurde die erste Fassung, die noch
ein Alter von 0 bis 129 Jahren annahm. Eine Sichtprüfung zeigte, dass
die Zahlen bei Sportlern auch Ergebnisse bezeichnen können. Die aktuelle
Fassung lässt diese Interpretation in `parenthetic_number_rel` offen.
Die kurze Zahl als Verweisnummer außerhalb der Personenbezeichnung,
etwa in Fachtexten, bleibt eine Lücke.

Bei der [wörtlichen Rede](https://grammis.ids-mannheim.de/sgt/2182?termini=term)
ist die wiedergegebene Äußerung syntaktisch selbständig. Die neue Regel
ordnet einer vollständigen Äußerung eine nominativische Quelle zu.
Vor dem Zitat sind ein Doppelpunkt und paarige Anführungszeichen nötig.
Nach einer zitierten Aussage leiten äußeres Komma und *so* die Quelle ein.
`udef_communicat_rel` verbindet die Quelle mit dem Inhalt. Der Fragemodus
in *Peter: „Schläfst du?“* gehört zur Äußerung. Diese Hypothese erfasst
keine beliebigen Folgen aus Überschrift, Doppelpunkt und Fragment.

Die [Valenzbeschreibung von *antworten*](https://grammis.ids-mannheim.de/verbs/view/400306/1)
stützt eine Antwort mit und ohne genannten Adressaten. Bei einem
Inhaltssatz ist das Dativobjekt daher unabhängig vom Satzkomplement.
Wie bei [*glauben*](pronouns.md) braucht die zusätzliche Folgelesart von
*dass* einen Hinweis im übergeordneten Satz, etwa *so laut*. Diese
Einschränkung ist eine linguistische Arbeitshypothese.

Auf den 1.259 Zeilen mit einer möglichen Zitatquelle stieg die Zahl
vollständiger Treffer von 179 auf 209. Kein früherer Treffer ging verloren.
Eine weitere Eingabe erreichte das Ressourcenlimit.

### Fragesätze als Argumente

Die Analyse orientiert sich an den Beschreibungen des IDS zu
[W-Sätzen](https://grammis.ids-mannheim.de/systematische-grammatik/2167),
[Attributsätzen](https://grammis.ids-mannheim.de/systematische-grammatik/1643)
und [Korrelaten](https://grammis.ids-mannheim.de/vggf/2283?termini=both).
Bei einem mit *ob* eingeleiteten Fragesatz prüft die GG die Valenz des
übergeordneten Prädikats. Ein Satzargument kann den Subjektplatz besetzen.
In *Ob sie kommt, ist unklar* bestimmt es die dritte Person Singular.
In *Es bleibt unklar, ob sie kommt* wird das Subjekt des prädikativen
Adjektivs angehoben. Der Inhalt des Fragesatzes ist das semantische
Argument von *unklar*. Das Expletiv besetzt keine Teilnehmerrolle.
Auch *die Frage, ob sie kommt* und ausgewählte Verben wie *prüfen*
nehmen Frageinhalte. Die Tests prüfen die Verknüpfung in der MRS sowie
die Abgrenzung zu Aussagesätzen, freiem Anschluss und falscher Kongruenz.
Die Verteilung eingebetteter W-Fragen ist noch nicht vollständig erfasst.

Im HDT-Training sind 221 mit *ob* markierte Teilsätze als Subjekte von
Adjektiven annotiert, davon 53 bei *fraglich* und 48 bei *unklar*.
Bei Verben finden sich 237 Subjektbelege, davon 81 bei *bleiben*.
Von 453 mit `ccomp` annotierten Verbergänzungen stehen 58 bei *prüfen*.
Die Auswertung zählt annotierte Dependenzen. Sie liefert Hinweise für die
lexikographische Prüfung. Bei der Suche nach dem Wort *ob* ohne
Unterscheidung der Großschreibung gab es 452 Entwicklungszeilen.
Die Zahl vollständiger Treffer stieg von 24 auf 59, alle 24 blieben
erhalten. Darin stecken auch andere Verwendungen und die Abkürzung OB.

### Messbare Eigenschaften und zählbare Einheiten

Die GG unterscheidet bei *mehr Leistung* und *zwei Leistungen* den
Beitrag des Determinierers und des Numerus. 82 geprüfte Einträge lassen
eine Mengenlesart zu. Der Typ `quantity-alternating-noun-le` erhält das
Flexionsparadigma und die unabhängige lexikalische Angabe zum Nullartikel.
Ein unbestimmter Singular wie *mehr Buch* wird durch diese Regel nicht
freigegeben. Eine kontextuelle Umdeutung eines zählbaren Gegenstands zum
Stoff ist damit noch nicht modelliert. Die
[starke Flexion](https://grammis.ids-mannheim.de/kontrastive-grammatik/3627)
nach dem endungslosen Quantifikator unterscheidet *mehr bezahlbaren
Wohnraum* und *mehr bezahlbare Häuser*.

75 der 82 Lemmata finden sich auch im HDT-Training mit *mehr, weniger,
viel, wenig* oder *genug*. Berücksichtigt wurden direkte Dependenzen
`det`, `amod`, `advmod` oder `nummod` zu einem ein bis zwei Positionen
weiter rechts stehenden Nomen im Singular. Besonders häufig sind
*Wettbewerb* (24), *Leistung* (20) und *Umsatz* (18). Ergänzt wurden
*Aroma, Inhalt, Lohn, Ordnung, Produktionskapazität, Streit* und
*Wohnraum*. Ein gemeinsames Testmuster für alle Lemmata prüft die
syntaktische Verfügbarkeit. Die Plausibilität des jeweiligen Objekts
für das Testverb ist kein Bestandteil dieser Probe.

Das [amtliche Wörterverzeichnis](https://grammis.ids-mannheim.de/rechtschreibung/6790)
unterscheidet *ein paar* im Sinne von *einige* und *ein Paar*.
Der mehrteilige Quantifikator verlangt ein Nomen im Plural, trägt
selbst keine Kasusendung und lässt das Adjektiv stark flektieren.
Auf 102 Zeilen mit der Wortfolge in beliebiger Großschreibung stieg
die Zahl vollständiger Treffer von 0 auf 24. Eine Eingabe erreichte neu
das Limit. Die explizite Zähleinheit in *ein Paar Schuhe* ist ein
weiteres Problem.

Für den produktiven Umlaut normalisiert ACE bei der Rückwärtssuche
die Muster auf Kleinschreibung. Die Vorwärtsprüfung verwendet den
Stamm mit seinem ursprünglichen großen Anfangsbuchstaben. Die
Großschreibung der neun betroffenen Umlautstämme ist deshalb in
`nx-irregs.tab` explizit hinterlegt. Die Kasusendungen entstehen weiterhin
über die allgemeinen Regeln. Die Tests verlangen für *Äpfel*, *Ärzte*,
*Öfen* und die übrigen Formen die richtige nominale Relation und
schließen die Ersatzanalyse als Eigenname aus.

### Wie viele der Mengenangaben führen zu Satzanalysen?

Für die 1.853 Entwicklungszeilen mit einem selbständigen *mehr* oder
*weniger* (unabhängig von der Großschreibung) stieg die Zahl vollständiger
Analysen von 374 auf 487. Von den 133 neuen Treffern hatten 130 zuvor
keine Ableitung und drei ein Limit. Elf frühere Treffer scheiterten an
der Analyse, neun an einem Limit. Die Messpunkte umfassen neben dem
Quantifikator auch Änderungen an den möglichen Bezugsnomen.

Eine zweite Auswahl betrifft zum Beispiel *mehr Speicher*, *weniger
Rechenleistung*, *mehr Verständnis* und *mehr Spielraum*. Bei einem
HDT-Treffer ist auch die Lesart zu prüfen. So kann die Markierung
Singular bei *mehr Mitarbeiter* auf einem Annotationsfehler beruhen.
Für solche zählbaren Personen wurde keine Mengenlesart angelegt.
*Material*, *Erfüllung* und *Ausrüstung* sind Ergänzungen anhand des
Entwicklungsbestandes. In einer Nachprüfung gelangen damit unter anderem
*mehr offizielles Material* und die Koordination *mehr Unterstützung
und mehr militärische Ausrüstung*. Der Vergleichsstandard in *mehr
Besucher als 2022* bleibt offen.

### Uhrzeiten und Maßeinheiten

Eine Zahl von 0 bis 24 vor *Uhr* liefert jetzt eine Uhrzeit mit dem
ursprünglichen Zahlenwert. Für das
[Ende eines Tages](https://www.timeanddate.de/uhrzeit/am-pm-bedeutung)
sind *24 Uhr* und *24:00 Uhr* zulässig. Eine Minutenangabe nach
24 muss null sein. Die Zeitlesart der linken Zahl in *von 10 bis 17 Uhr*
und *zwischen 10 und 12 Uhr* stützt sich auf die rechte Einheit.
Die alternative Anzahl muss sich in dieser Umgebung auf einen
ausgesprochenen nominalen Kopf beziehen. In *von 25 bis 17 Uhr geöffneten
Läden* bleibt daher nur die Anzahl 25. Bei 10 sind beide Deutungen
möglich. Ein PP-Modifikator innerhalb des Attributs blockiert weitere
vorangestellte Attribute auf der Ebene des Nomens nicht mehr.
Ein Punkt zwischen Ziffern kann außerhalb der Uhrzeitanalyse auch als
Trenner in einer Versionsnummer erkannt werden. Das kann in einem
Intervall noch zu einer unpassenden Ersatzanalyse führen.

Bei [Maßbezeichnungen](https://grammis.ids-mannheim.de/fragen/14)
wird die skalare Einheit vom Zeitmaß unterschieden. *20 Grad* kann
als nominale Messgröße stehen oder bei Temperaturadjektiven die Skala
spezifizieren. Im zweiten Fall verbindet `measure_degree_rel` den
Zustand mit der quantifizierten Größe. Die Konstruktion bewahrt den
für die Kopula erforderlichen Status als Prädikat. Der nominale
Messwert fungiert hier weder als Dauer noch als empfindende Person.
*Es sind 20 Grad möglich* und *20 Grad sind warm* prüfen eigenständige
Subjekte. Zu diesem Zeitpunkt fehlten unter anderem *minus 20 Grad* und die
Inhaltsangabe in *20 Kilo Kartoffeln*.

Auf den 876 Zeilen mit einem der Wörter *Uhr, Grad, Gramm, Kilo*
in beliebiger Großschreibung kamen zu 98 stabilen Satztreffern 144
hinzu. Ein bisheriger Treffer erreichte das Limit. Das ergibt 242
gegenüber 99 Treffern. Weitere 16 bisher erfolglose Zeilen erreichten
ein Limit. Die [Uhrzeitproben](../tests/clock_hours.py) und
[Messwertproben](../tests/measurements.py) prüfen auch die Zuordnung
der Zahlen und die Abgrenzung von *20 Kilo warm* und *20 Grad müde*.

### Eingeklammerte Namen

Die [Klammer](https://grammis.ids-mannheim.de/rechtschreibung/6208)
kennzeichnet einen Zusatz. Die Analyse verwendet die vorhandene
[Apposition](https://grammis.ids-mannheim.de/systematische-grammatik/1676).
Die linke Klammer muss auch bei einem intern mit Unterstrich beginnenden
Platzhalter regulär ableitbar sein. Ein generischer Token mit äußerer
Klammer muss diese Grenze im Interpunktionsmerkmal tragen. Die Initialen
werden dabei wie bei der klammerlosen Form klassifiziert. Ein frei
verwendbarer Name bildet über den stillen Determinierer eine vollständige
NP. Seine ungesättigte Form wird für die einfache, lose Apposition ohne
Gedankenstrich nicht ein zweites Mal verwendet. Die bloße Apposition
bleibt für andere Nomina verfügbar.

`appos_rel` verbindet den Bezugsausdruck mit dem Zusatz. Ob das Kürzel
eine Institution abkürzt oder die Zugehörigkeit einer Person angibt,
bleibt offen. Der Explorer zeigt es direkt am Bezugsausdruck an.
Die [Tests](../tests/parenthetic_names.py) prüfen auch zwei verschiedene
Zusätze in demselben Satz und einseitig fehlende Klammern. Eine
eigenständige Valenzfrage bleibt *Das Institut warnt.* ohne Objekt
oder Präpositionalgruppe. *Das Institut (RKI) warnt ihn.* und
*Das Institut (RKI) warnt vor der Gefahr.* sind analysierbar.

Bei 2.659 Zeilen mit Klammerpaar stieg die Zahl der vollständigen
Satztreffer von 269 auf 372. 258 gelangen in beiden Läufen, 114 kamen
hinzu, elf entfielen. 17 weitere Nulltreffer überschritten das Limit,
zwei frühere Grenzfälle wurden reguläre Nulltreffer. Zu den Verlusten
gehören eingeklammerte Spielminuten. Eine Ortsangabe nach einem Kürzel
wie *RB Leipzig* nutzt eine eigene Namensregel. Das rechte Element muss
eine geografische Lesart haben. Zwei unbekannte Zeichenfolgen genügen
dafür nicht.

### Maß und Inhalt

Bei *zwei Liter Milch* und *eine Million Menschen* kann der Inhalt den
externen Kasus tragen. Ein Attribut am bloßen Inhalt flektiert stark.
Die quantitative Konstruktion bindet den Referenten der Einheit über
`unspec_mod_rel` an den Inhalt. Im Nominativ mit verschiedenen Numeri
lässt die GG zusätzlich die Kongruenz mit der Einheit zu. Das vermeidet
zwei Ableitungen aus derselben Kongruenz bei *zwei Millionen Menschen*.
Siehe [IDS zur Kongruenz](https://grammis.ids-mannheim.de/systematische-grammatik/1626)
und [Schäfer zur Kasuswahl](https://rolandschaefer.net/wp-content/uploads/2024/04/07-Schaefer2018.pdf#page=7).
Der adnominale Genitiv bleibt eigenständig. Seine Abdeckung ist noch
lückenhaft, etwa bei *20 Kilo guter Kartoffeln*. In der
[Testsuite](../tests/measure_content.py) steht *mit einem Kilo roter Äpfel*
für die bereits mögliche Variante. Ein zählbares Paar, die Zähleinheit
*Paar* und der Quantor *ein paar* bleiben getrennt.

In 933 Entwicklungszeilen mit ausgewählten Zahlwörtern, Einheiten oder
Behältern (auch ohne Inhaltsangabe) stieg die Zahl der Satztreffer
in einem ersten Vergleich von 266 auf 290. 265 blieben erhalten,
25 kamen hinzu. Ein Treffer und sieben weitere erfolglose Eingaben
gerieten ans Limit. Diese Messung liegt vor den folgenden Korrekturen.

Bei 70 als feminine Singulare geführten Einträgen wie *Milch* überlappten
mehrere Nullflexionen. Eine eigene Flexionsklasse erhält die jeweilige
Nomenlesart. Die [Probe](../tests/invariant_singular.py) prüft explizit
den Lexikoneintrag und das Prädikat. Eine Ausweichanalyse als Name würde
den Test verfehlen. Das Genus aller historischen Einträge wurde damit
nicht unabhängig validiert. In der Koordination *Beratung und Belieferung*
kann ein Glied neben der Zähllesart die Mengenlesart besitzen.

### Kalenderangaben und Funktionsverbgefüge

Die Genus- und Numerusangaben von [*März*](https://www.duden.de/rechtschreibung/Maerz)
und *Winter* wurden korrigiert. Die Monatsnamen sind Singularformen.
*Ende* hat nun denselben typisierten Anschluss an Zeitangaben wie
*Anfang* und *Mitte*. Das gilt auch unter *bis*. Die [Tests](../tests/calendar_frames.py)
prüfen daneben *zu Ende gehen* und *zu Ende sein*. Der Explorer erkennt
die Zeitfunktion an der Relation des Bezugsnomens, auch wenn die
Präposition selbst eine lokale Relation beiträgt.

Die Zustände *in Betrieb* und *in Gefahr* können als Prädikate bei
*sein* stehen. Für Übergänge verlangen die Verben bestimmte Formen der
PP, etwa *in Betrieb nehmen*, *außer Betrieb setzen*, *in Gefahr geraten*
und *zu Wort kommen*. Dadurch kann der Akkusativ der Zielangabe nicht
beliebig gegen den Dativ der Zustandsangabe getauscht werden. Zum
Zusammenspiel von Verb und PP siehe [IDS, Funktionsverbgefüge](https://grammis.ids-mannheim.de/vggf/2202).

### Präposition, attributive Erweiterung und Verbvalenz

Auf den ersten 5.000 Entwicklungszeilen wurden vor dem Ausbau der Kalenderangaben
automatisch vorhergesagte Abhängigkeiten mit dem ACE-Chart verglichen.
Der dafür eingefrorene Stand hatte 1.768 Treffer im damaligen Satzmodus,
596 lexikalisch blockierte Zeilen und 187 Abbrüche. Von den 2.449
regulären Nulltreffern zeigten 1.788 eine lokale Lücke zwischen
Teilzeichen und 325 bereits eine satzlange Kante. Diese muss weder
die Startbedingungen erfüllen noch vollständig entpackbar sein.

| Vermutete Verbindung | Betroffene Nulltreffer | Signal bei Treffern | Überschuss nach Länge |
|---|---:|---:|---:|
| Präposition vor Nomen | 345 / 1.644 | 41 / 1.247 | 275,27 |
| Adjektiv vor Nomen | 157 / 1.243 | 10 / 884 | 141,79 |
| Determinierer vor Nomen | 110 / 1.804 | 6 / 1.456 | 102,35 |
| Koordination zweier Nomen | 163 / 338 | 33 / 170 | 80,72 |

Im unabhängigen HDT-Training identifiziert
[`preposition_evidence.py`](../scripts/preposition_evidence.py) eine
Präposition am singularischen Nomen. Ausgeschlossen sind links
angeschlossene Determinierer, Zahlen und nominale Attribute sowie
abweichende Oberflächenformen der Präposition. Ein links angeschlossenes
`amod` zählt als Erweiterung. Die Vergleichsgruppe hat stattdessen
unmittelbare Nachbarschaft. Sie kann rechts noch erweitert sein, z. B.
*aus Sicht des Ministeriums*.

| Verbindung | Vorangestelltes Attribut | Unmittelbar benachbart |
|---|---:|---:|
| auf ... Sicht | 29 | 0 |
| auf ... Boden | 9 | 0 |
| in ... Weise | 36 | 0 |
| aus ... Sicht | 13 | 28 |
| in ... Kürze | 0 | 92 |
| an ... Bord | 0 | 31 |

Die Nullen sind kein Nachweis von Ungrammatikalität. Beispielsweise gibt
es auch nautisches *auf Sicht fahren*. Das belegt keine freie Verwendung
jedes artikellosen Singulars mit *auf*. Die implementierten Lesarten
unterscheiden den Zeithorizont in *auf lange Sicht* von der Perspektive
in *aus rechtlicher Sicht*. Das lexikalische Nomen allein trägt
`unmodified`. Die attributive Konstruktion liefert `modified` und bei
*in freier Wildbahn* zusätzlich das Adjektivprädikat. *In Kürze* und
*an Bord* erfordern keine Attributanalyse. Bei *von Bedeutung sein*
ist die PP prädikativ. Der Kasus in *wegen schweren Diebstahls* wird
durch die Präposition festgelegt. Die neue Konstruktion lizenziert nur
den Genitiv des Deliktstyps. Die Grammatik behandelt Dativvarianten
dieser Konstruktion noch nicht.

Im Entwicklungsvergleich mit 1.141 Zeilen, ausgewählt über die
Präposition und eines der untersuchten Nomen mit bis zu zwei Wörtern
dazwischen, gelangen 332 statt 208 Satztreffer. 203 blieben erhalten,
129 kamen hinzu, fünf frühere Treffer und elf weitere Nulltreffer
erreichten ein Limit. Der Vergleich umfasst auch *zu Fuß* und die
Nominalverwendung von *Vorschlag* ohne Satzergänzung. Es handelt sich
um einen Zwischenstand vor der Verfeinerung des Koordinationsstarts.
Ein Treffer wie *Und dort ... an Bord.* zeigte, dass auch ein Anschluss
ohne finites Verb als Satz gewertet werden konnte.

Die [Valenzproben](../tests/modified_pp.py) unterscheiden bei
[*kommen*](https://grammis.ids-mannheim.de/verbs/view/400724) den
Experiencer in *Mir ist eine Idee gekommen* vom Ort und der Herkunft.
Das Perfekt verlangt *sein*. Der Dativ bezeichnet bei dieser Lesart
einen möglichen Erlebenden. Die Präposition *aus* darf die Endung
in *aus deutscher Perspektiven* nicht lizenzieren. Bei der bisherigen
Ausweichanalyse wurde der Plural als Dativobjekt von *kommen* behandelt.
Das Partizip des einfachen Bewegungsverbs liefert für sich keinen
Resultatszustand eines Objekts von lexikalischem *haben*. Die Tests
prüfen auch die unabhängige Dativlesart in *Er ist mir dumm gekommen*.

*In Verbindung bringen* und *in Zusammenhang bringen* teilen einen
Selektionswert für die Akkusativ-PP. Nur der erste Untertyp steht auch
bei *sich oder jemanden in Verbindung setzen*. Die Dativ-PP in *in
Verbindung stehen* bleibt getrennt. Die semantische Argumentposition
der PP unterscheidet sich zwischen der reflexiven und der transitiven
Variante. Beim Wechsel der beiden Muster schließen die vorhandenen
Person-Numerus-Typen der GG ein ungebundenes *mich* bei *ich*, *dich*
bei *du*, *uns* bei *wir* und *euch* bei *ihr* lokal aus. Diese
Näherung gilt nur für dieses Alternationsmuster. Sie modelliert keine
unterschiedlichen Gruppenreferenzen von zwei Vorkommen der ersten
Person Plural. Die Analyse von *euch* als Reflexivpronomen hat jetzt
zweite Person Plural. Die beiden Schreibweisen *Russland* und *Rußland*
erhalten einheitlich Neutrum und die semantische Klasse für Orte.
Die frühere Lesart mit prädikativem *aus* und einem als Erlebenden
aufgefassten Land ist damit ausgeschlossen.

### Weitere geografische Attribute

Der [Generator](../scripts/place_adjectives.py) bildet zu einteiligen
Namen aus DE, AT, CH und LI in [GeoNames](https://www.geonames.org/)
Ortsattribute auf *-er*. Die Auswahl verwendet eine begrenzte Menge
transparenter Ortsendungen wie *-berg*, *-burg* und *-heim* und prüft
auf bereits vorhandene Adjektive in Kernlexikon, Supplement und deutschem
Wiktionary. Die Ableitung ist eine morphologische Hypothese. Jeder
erzeugten Form einen lokalen Sprachgebrauch zuzuschreiben wäre zu stark.
Eine zweite, manuell ausgewählte Liste enthält auch Kürzungen, Umlaut,
Regionen, weitere Länder und gebräuchliche Kurzformen. Zur Beschränkung
auf attributive, ungebeugte Formen siehe
[Duden](https://www.duden.de/sprachwissen/sprachratgeber/Von-Ortsnamen-abgeleitete-Adjektive-auf-isch-er).
Die 3.754 zusätzlichen Lexikoneinträge übernehmen die bisherige Klasse.
Die [Regressionstests](../tests/news_morphology.py) prüfen auch die
unterschiedlichen Lesarten, z. B. *Weimarer* mit Bezug auf Stadt oder
Republik, *Züricher* mit Bezug auf Stadt oder Kanton.

Das Ortsverzeichnis ist unter [CC BY 4.0](https://creativecommons.org/licenses/by/4.0/)
veröffentlicht. Die Datenquelle und die Änderungen sind auch im Kopf
der abgeleiteten Datei dokumentiert. Der Download ändert sich mit der
Zeit. Für eine exakte Wiederholung ist das Archiv mit der dort
angegebenen SHA-256-Summe nötig.

```sh
curl -fsSL https://download.geonames.org/export/dump/cities500.zip -o "$D/cities500.zip"
python3 scripts/place_adjectives.py "$D/cities500.zip" --check
```

Bei neuen Ortsableitungen verdrängte der Filter für bekannte Schreibungen
ursprünglich einen möglichen Familiennamen. Eine Ableitung mit *-er*
ist auch als Herkunftsname motiviert, vgl. die
[Leipziger Namenforschung](https://www.philol.uni-leipzig.de/fileadmin/Fakult%C3%A4t_Philo/Namenberatungsstelle/NBS_Webseite/Onomastica_Lipsiensia_Band06_Familiennamen_im_Deutschen_Teilband1_2009.pdf#page=247).
Der Generator erhält dafür 3.679 gebundene Hypothesen nur bei bisher
unbelegten Stämmen. Sie verlangen im zusammengesetzten Namen links
einen belegten, mit einer Person verträglichen Namen. Auch ein
passender Titel kann sie lizenzieren. Die Hypothese ist kein Nachweis,
dass alle Formen tatsächlich als Nachnamen existieren. Die Ellipse
eines Nomens unter einem Ortsattribut erlaubt weiterhin *die Kehler*,
aber keinen freien artikellosen Singular aus dem Attribut.

Auf der eingefrorenen Auswahl von 806 Entwicklungszeilen mit mindestens
einer Form des ersten Entwurfs gelangen vor der Erweiterung 160,
nach der Nachkorrektur 287 Satzanalysen. 158 Treffer blieben erhalten.
129 frühere Nulltreffer gelangen. Zwei Treffer und zehn Nulltreffer
erreichten ein Limit. Der zunächst verlorene Personenname *Timm Kehler*
ist wieder analysierbar. Der Vergleich umfasst auch die geänderten
Satzstarts und Änderungen an Funktionsverbgefügen. Das aktuelle
Formenverzeichnis allein wählt nach der Dublettenbereinigung 563
Zeilen aus. Der historische Vergleich verwendet die früheren IDs.

### Weitere Verbparadigmen und ihre Gegenproben

Die Ausgabe des englischen Wiktionary zu
[deutschen Lemmata bei Kaikki](https://kaikki.org/dictionary/German/)
dient als zusätzliche Prüfreferenz. Sie beruht auf den Beiträgen der
Wiktionary-Autorinnen und -Autoren, siehe
[Wiktextract](https://aclanthology.org/2022.lrec-1.140/). Eine Übereinstimmung
der Flexion belegt keine Valenz. Die Valenzrahmen, Trennstellen und
deutschen Testsätze wurden einzeln festgelegt. 109 Einträge haben ein
Akkusativobjekt, 81 einen intransitiven Rahmen. Die Auswahl beschreibt
jeweils eine Verwendung. Weitere Alternationen bleiben möglich.
Beispiele sind *ein Buch herausbringen*, *einen Gegner überflügeln*,
*einen Lehrer duzen* und *ein Schiff ankert*.

Das [Prüfskript](../scripts/check_news_forms.py) verlangt in einem
Eintrag die drei Formen für Präsens und Präteritum der dritten Person
Singular und Partizip II. Bei Partikelverben wird auch der abgetrennte
Teil verglichen. Das Hilfsverb muss in mindestens einem der beiden
Wörterbuchauszüge belegt sein. Alle 190 Paradigmen bestanden die Probe.
Die Prüfsumme des lokalen Archivs ist
`e16ea346863a1d0bc9e0533f83015b3847ec8b0a065ad2620b76a19bb005b520`.

```sh
curl -fsSL https://kaikki.org/dictionary/German/kaikki.org-dictionary-German.jsonl.gz -o "$D/german-en.jsonl.gz"
python3 scripts/check_news_forms.py "$D/german-en.jsonl.gz" build/wikt/entries.jsonl
```

Alle 570 [Flexionsproben](../tests/news_verbs.tsv) ergaben
den vorgesehenen Verbbeitrag. Der erste Versuch ließ bei allen 109
transitiven Perfektbeispielen zusätzlich eine Lesart mit lexikalischem
*haben* zu. Eine Tätigkeitslesart wie *jemanden interviewen* bezeichnet
selbst keinen selbständigen Resultatszustand eines Patienten. Die
entsprechenden Lexikoneinträge verwenden den bestehenden Mechanismus
für sekundäre Prädikation. Diese Einschränkung gilt nur beim
Zusammenbau dieser Lesart. *Die interviewte Frau* und *Die Frau ist
interviewt worden* bleiben möglich.

Die vollständige Wortdiagnose vor dieser Gruppe von Änderungen ergab
43.658 abgedeckte Zeilen und 7.794 unbesetzte Positionen in 6.342 Zeilen.
Im anschließenden Lauf über genau diese 6.342 Zeilen waren noch 7.467
Positionen offen. Dieser Vergleich enthält auch die Korrekturen an den
Namen und Funktionsverbgefügen. 278 Zeilen waren erstmals lexikalisch
abgedeckt. Davon erhielten 81 eine Satzanalyse, 182 keine und 15
erreichten eine Ressourcengrenze. Dieser Lauf über frühere Lücken kann
keine Aussage über mögliche Verluste unter den 43.658 anderen Zeilen
liefern.

### Satzstart und unvollständige Analysen

Vom ersten Vergleich der 5.000 Zeilen blieben 325 Nulltreffer mit
einer satzlangen Chartkante. 181 ergaben im Modus `-O` einen gepackten
Wald für einen Satzstart. Keine davon lieferte beim regulären Entpacken
eine Analyse, auch bei zusätzlich erlaubten Fragmenten. Von den
übrigen 144 Zeilen lieferten 34 eine Analyse im allgemeinen Modus.
Eine vollständige Kante oder ein gepackter Wald reicht deshalb als
Erfolgskriterium nicht aus.

Der Satzstart `utterance-coord` prüft die Kopfmerkmale des angeschlossenen
Konjunkts. Es muss eine vollständige Phrase mit finitem Verb in linker
Klammer sein. Dadurch bleiben Entscheidungsfragen und Imperative
erhalten, die eine bloße Forderung nach Verbzweitstellung verlieren
würde. Der allgemeine Start `utterance-any-coord` lässt weiterhin
nicht-satzförmige Anschlüsse zu. Die [Kontraste](../tests/coord_root.py)
prüfen beide Modi.

Unter den 1.768 Treffern vor der Korrektur wurden alle 116 mit
mindestens einer satzlangen Kante vom Typ `coord-head` erneut
analysiert. Vor der Startbedingung gelangen 116, danach 107. Sieben
der ausgeschlossenen Beispiele sind syntaktisch unselbständige
Anschlüsse, darunter Infinitivgruppen und ein Verbletztsatz. Sie
können als selbständige Äußerungen sinnvoll sein. In zwei Fällen mit
initialem *Wie* ist eine vollständige Satzanalyse erforderlich. Die
bisherigen Ableitungen verwendeten fälschlich `_sowie_coord_rel`.
Die komparative Vorfeldgruppe und der vorangestellte indirekte
Fragesatz sind eigene offene Analyseaufgaben.

### Vergleichsmaßstab und indirekte Frage

Ein vorangestelltes *wie* kann einen Vergleich oder einen eingebetteten
Fragesatz einleiten. Bei *Wie ein Kind schläft er* war eine Koordination
mit der Relation für *sowie* ein möglicher Ausweg. Diese Konjunktion
verlangt jetzt einen linken Partner innerhalb der Koordination.
Die [Beschreibung der Adjunktoren beim IDS](https://grammis.ids-mannheim.de/terminologie/9)
motiviert die Kasuskongruenz in *ein Mann wie er*, *einem Mann wie ihm*
und *einen Mann wie ihn*. `wie-nominal-le` identifiziert den morphologischen
Kasus der beiden Nominalgruppen. Genus und Numerus können verschieden
sein. Bei *Er schläft wie ein Kind* hat der Vergleich einen Ereignisbezug.
Als erste Näherung steht der Maßstab dann im Nominativ. Die beiden
Argumente von `_wie_p_compare_rel` sind der Bezugsausdruck bzw. das
Ereignis und der Vergleichsmaßstab. Der Standard nach einem direkt
vorangehenden Komparativ bleibt *als*. Eine weiter reichende Analyse
objektbezogener Vergleiche wie *Er behandelt ihn wie einen Freund*
bleibt offen.

[Zamaraeva (2021)](https://doi.org/10.21248/hpsg.2021.13) diskutiert
die Weitergabe nichtlokaler Information bei Ergänzungsfragen.
Hier bindet die vollständige indirekte Frage den lokalen QUE-Beitrag
der W-Phrase. *Wann er schläft* kann damit als Ganzes ins Vorfeld
treten. Die eingebettete Frage behält ihren Satzmodus. Die Auswahl
durch das Matrixprädikat bleibt wirksam. *Wann er schläft, weiß ich*
weist der Frage die Objektrolle zu, *Wann er schläft, interessiert mich*
die Subjektrolle. Derselbe Subjekttyp ist nachgestellt möglich.
*Wann er schläft, behaupte ich* erhält damit keine Satzanalyse.

In *Wie weit er reist, sagt etwas darüber aus, wann er ankommt* verlangt
die neue Lesart ein Akkusativobjekt, ein [Korrelat](https://grammis.ids-mannheim.de/vggf/2283?termini=both)
und einen finiten Inhaltssatz. Das Korrelat besetzt einen syntaktischen
Platz. Den semantischen Inhalt liefert der folgende Satz. Die Valenzliste
ist bei getrenntem Verb, Verbendstellung und Perfekt gleich geordnet.
Die Regel für die abgetrennte Partikel verlangt genau diese drei
Ergänzungen. Das freie anaphorische *darüber* bleibt verfügbar.
Diese Analyse ist eine lexikalische Hypothese für die Themenlesart
von *aussagen*.

`tests/fronted_questions.py` prüft die Satzklassifikation sowie die
Verknüpfungen innerhalb derselben MRS. Im Beispiel mit zwei Fragesätzen
verweist ARG1 des Matrixverbs auf den ersten und ARG3 auf den zweiten
Satz. Die Kopulalesart von *aus* bleibt in *Das Licht ist aus* verfügbar.
Als freies sekundäres Prädikat hatte sie auch *sagt … aus* und
*von der Brücke aus* analysiert. Die beiden historischen Passivproben
haben jetzt vier bzw. sechs Ableitungen. Jede muss die Ortsangabe
enthalten und die zusätzliche Zustandslesart ausschließen.

### Wiederholbare Teilvergleiche

Das [Skript](../scripts/news_domains.py) wählt Entwicklungszeilen anhand
der Oberflächenform aus. Beim zweiten Lauf werden exakt die IDs des
ersten verwendet. Der Vergleich zeigt auch Wechsel zwischen Wortlücke,
Nulltreffer und Ressourcenlimit. Bei überlappenden Gruppen dürfen die
Zugewinne nicht addiert werden.

```sh
python3 scripts/news_domains.py "$D/deu_news_2023_100K.tar.gz" "$OLD" "$D/pp-old.jsonl" --ace "$A/ace" --domain pp
python3 scripts/news_domains.py "$D/deu_news_2023_100K.tar.gz" "$G" "$D/pp-new.jsonl" --ace "$A/ace" --baseline "$D/pp-old.jsonl"
```

### Erster vollständiger Satzlauf

Die Zwischenfassung mit 43.251 lexikalisch abgedeckten Zeilen erreichte
16.082 vollständige Satzanalysen (32,164 Prozent) auf den 50.000
Entwicklungszeilen. 6.749 scheiterten am Wortzugriff, 25.601 blieben
ohne vollständige Ableitung, 1.568 erreichten ein Ressourcenlimit.
Der spätere Wortdiagnoselauf nach der Erweiterung der Komposita
erreichte 43.651 lexikalisch abgedeckte Zeilen. Von 27 gegenüber
43.624 zusätzlich abgedeckten Zeilen ergaben drei eine vollständige
Analyse, 22 keine und zwei erreichten ein Limit.

2.477 Entwicklungszeilen enthalten eine ungerade Anzahl der Zeichen
`„ “ » « " ”`. Keine ergab eine vollständige Analyse. 2.393 enthalten
genau eines dieser Zeichen. In 848 Fällen steht das einzelne Zeichen
am Ende oder vor einem abschließenden Satzzeichen, in 353 am Anfang,
in 446 nach einem Doppelpunkt und in 614 direkt vor einem Komma.
Die Kategorien werden in dieser Reihenfolge vergeben. Das Muster spricht
für satzübergreifende Zitate, beweist jedoch keinen Segmentierungsfehler.
Auch Zollzeichen und fehlerhafte Schreibungen sind möglich.
Die Zeilen wurden unverändert gewertet.

### Zweiter vollständiger Satzlauf

In einer Zwischenfassung nach dem Ausbau der Verbvalenzen, aber vor den
folgenden Maß- und Adjektiverweiterungen, lief die gesamte Entwicklungshälfte
erneut durch ACE. Alle 50.000 IDs sind mit dem ersten Lauf gepaart.

| Erster Lauf | Satz | Keine Ableitung | Wortlücke | Limit |
|---|---:|---:|---:|---:|
| Satz | 15.761 | 258 | 0 | 63 |
| Keine Ableitung | 1.434 | 24.025 | 0 | 142 |
| Wortlücke | 68 | 321 | 6.345 | 15 |
| Limit | 33 | 59 | 0 | 1.476 |
| Zweiter Lauf | 17.296 | 24.663 | 6.345 | 1.696 |

17.296 Sätze entsprechen 34,592 Prozent. Der Zuwachs von 2,428
Prozentpunkten umfasst 1.535 neue und 321 entfallene Treffer. Einige der
entfallenen Analysen hatten zwei unbekannte Wörter zu einem Personennamen
zusammengezogen. Unter den 321 Zeilen gelangen später zunächst 64 und nach
den unten dokumentierten Erweiterungen 75 Satzanalysen. Im letzten
Teillauf blieben 185 ohne vollständige Ableitung und 61 am Limit.
Der Teillauf liefert keine neue Gesamtquote. Der getrennte lexikalische
Gesamtlauf vor der Adjektiverweiterung ergab 43.936 Zeilen ohne Lücke
(87,872 Prozent) und 7.467 Lücken in den übrigen 6.064 Zeilen.

### Maßangaben innerhalb der Adjektivphrase

Die Unterscheidung von absoluten und differentiellen Maßen folgt der
Fragestellung von [Schwarzschild, Measure Phrases as Modifiers of Adjectives](https://semanticsarchive.net/Archive/DgzYmM1Y/.Measure%20Phrases%20in%20AP.pdf).
Die Auswahl der Dimensionen und die Regeln für die deutsche GG sind
eigene Analysen. In *dem zwei Jahre alten Kind* erhält die Maß-NP
lokal Akkusativ. *Alten* kongruiert mit der äußeren Dativ-NP. Die
Relation `measure_degree_rel` verbindet das Zustandsereignis der
Eigenschaft mit der quantifizierten Maßgröße. Das Kind bleibt Argument
von *alt*. Die [Tests](../tests/extent.py) prüfen die Indizes in
derselben MRS sowie die Kongruenz in mehreren Kasus.

Das Adjektiv fordert einen Dimensionstyp. *Alt* misst Zeit, *hoch* und
*breit* räumliche Ausdehnung, *schwer* Gewicht. *Lang* kann auf Dauer
oder Länge angewandt werden. Bei *60 Meter alt* scheitert der
Dimensionsabgleich. Auch eine Gleichsetzung mit einer Maßzahl und ein
danach frei angefügtes *alt* würden das Beispiel fälschlich zulassen.
Das Merkmal `--BARE-SCALE` blockiert diesen zweiten Weg.
Die Kalenderanalyse einer zweistelligen Zahl unmittelbar zwischen Verb
und zeitlicher Pluraleinheit vor dem Adjektiv wird lokal unterdrückt.
Bei längeren Ziffernfolgen bleibt teils Mehrdeutigkeit. Auch ein Alter
und die Dauer eines Zustands können verschiedene Analysen ergeben.

*Über* und [*bis zu*](https://grammis.ids-mannheim.de/fragen/3138) können
eine Zahl begrenzen. Der Kasus der umgebenden NP kommt weiter vom äußeren
Regens. Das Gradwort in *zu schnell* darf nicht direkt eine Kardinalzahl
steigern. Bei invarianten Einheiten verhindert `--UNIT-COUNT` eine zweite
Anbindung von *mehr als* oder *weniger als*, wenn die äußere Konstruktion
schon den Maßausdruck erfasst. Freie Richtungs-PPs bleiben möglich und
können die Diagnose eines Kasusfehlers bei oberflächlichem *über* verdecken.

| Entwicklungsauswahl | Vorher | Danach | Neu | Entfallen |
|---|---:|---:|---:|---:|
| Maßwort vor Adjektiv, 350 Zeilen | 75 | 124 | 50 | 1 |
| Grenzangabe vor Zahl, 779 Zeilen | 204 | 260 | 62 | 6 |

Die zweite Auswahl umfasst auch *unter* und gewöhnliche Präpositionen.
Die Ergebnisse überlappen. Die entfallene Zeile der ersten Auswahl ist
auch in der zweiten enthalten. Alle sechs früheren Treffer der zweiten
Gruppe blieben zunächst ohne Analyse. Die Abbrüche stiegen in der ersten
Gruppe von 25 auf 27 und in der zweiten von 56 auf 63.

### Dauerangabe mit nachgestelltem lang

In *Zwei Stunden lang schläft er* bildet das nachgestellte
[*lang*](https://dictionary.cambridge.org/dictionary/german-english/lang)
mit der Zeitspanne eine Konstituente. Die GG nutzt dafür die bestehende
Postpositionsanalyse. `_lang_p_temp_rel` fordert als ARG1 das Ereignis
und als ARG2 die Zeitspanne. Nur die Akkusativ-NP einer Zeiteinheit
passt in diesen Rahmen. Die prädikative Dimensionslesart in *Der Film
ist zwei Stunden lang* bleibt daneben erhalten. Der lokale Filter
vor unflektiertem *lang* nach Zahl oder unbestimmtem Artikel und
Zeiteinheit lässt *länger* und ein trennendes Komma unberührt. Bei
komplexeren Determinierern bleiben weitere Lesarten zu prüfen.
Die [Dauerproben](../tests/duration_postposition.py) prüfen Vorfeld,
Mittelfeld, MRS-Verknüpfung und negative Kontrollen.

### Adjektive und Vornamen aus unabhängigen Quellen

Die [Adjektivauswahl](../scripts/property_adjectives.tsv) umfasst 1.845
Lemmata. Der [Generator](../scripts/property_adjectives.py) prüft pro
Lemma alle 48 Felder der starken, schwachen und gemischten Flexion
gegen die deutschen Einträge des englischen Wiktionary über
[Kaikki](https://kaikki.org/dictionary/German/). Für 448 Lemmata ist
auch eine prädikative Verwendung vorgesehen, für 415 die regelmäßige
Steigerung mit *-st-*. Die Ausgabe enthält 2.047 Lexeme mit Quellenlink
pro Lemma. Der strenge Paradigmenabgleich ist keine Prüfung aller
Verwendungsweisen. Fehlende Freigaben können zu Untergenerierung führen.
Alle 2.545 syntaktischen [Proben](../tests/lexical_properties.py)
lieferten das erwartete Prädikat. Sie prüfen keine Weltkenntnis.

Ein früherer Stand mit 1.463 Lemmata schloss bei 161 der 6.064 zuvor
lexikalisch blockierten Zeilen die letzte Lücke. 52 erhielten eine
Satzanalyse, 96 blieben ohne Ableitung und 13 am Limit. 7.274 offene
Wortpositionen blieben in der nachgeprüften Teilmenge.

Die [US-Vornamendaten](https://www.ssa.gov/oact/babynames/limits.html)
ergänzen die Berliner Daten um 8.689 unterschiedliche Formen.
Der [Generator](../scripts/international_names.py) summiert die
nationalen Meldungen von 1900 bis 2020 über die Geschlechtskategorien
hinweg. Er verlangt mindestens 1.000 Meldungen in mindestens 20
verschiedenen Jahren und entfernt Überlappungen mit Berlin. Diese
Schwellen sind Heuristiken. Die Daten lizenzieren die gebundene
Vornamenposition vor einem möglichen Familiennamen. Sie liefern keine
Geschlechtsmerkmale. [Kontrollen](../tests/titled_people.py) unterscheiden
*Jodie Foster* von *Social Media* und *Predictive Maintenance*.
Homografie und regional ungleich vertretene Namensbestände bleiben
Fehlerquellen.

### Adverbiale Distanz, Höhe und Tiefe

[Meliss (2018) zu Expansivergänzungen und Verbklassen](https://ids-pub.bsz-bw.de/frontdoor/deliver/index/docId/8132/file/Meliss_Expansivergaenzungen_und_Verbklassen_2018.pdf#page=6)
diskutiert den Status von Maßangaben unter anderem bei Fortbewegung.
Hier bleibt die Wegangabe optional. Die Maß-NP steht innerhalb der
adverbialen Phrase. In *Er fliegt 40 Kilometer weit* verweist *weit*
auf das Flugereignis. `measure_degree_rel` verbindet den Grad von
*weit* mit den vierzig Kilometern. Das ist ein anderer Bezug als die
unmittelbare Eigenschaftszuschreibung in *eine vier Meter breite Brücke*.

Die Semantiksorte *situation* ist zu allgemein, um aus bloßer
Unifizierbarkeit auf Bewegung zu schließen. Eine erste Fassung erlaubte
dadurch sogar *Er schläft zwei Kilometer weit*. Die Verbeinträge
lizenzieren jetzt die gemessene Strecke ausdrücklich. Das bewegte
Argument ist beim intransitiven Verb das Subjekt, bei kausativem
*werfen* das Objekt. Beim Passiv bleibt es semantisch dasselbe Argument.
Erst die Maßkonstruktion verlangt einen räumlichen Bezug. Eine begrenzte
Klasse von Skalenbegriffen wie *Umsatz* blockiert die Übertragung der
räumlichen Analyse auf eine Wertänderung. Für diese Lexeme können
metonymische Lesarten fehlen. *Das Dorf liegt 500 Meter hoch* hat
einen statischen Höhenbezug. Dadurch allein kann *liegen* keine
durchlaufene Strecke ausdrücken.

Eine konkurrierende Ableitung in *Er wirft den Ball zehn Meter weit*
deutete *zehn Meter* als Genitivattribut des Balls und setzte *weit*
unabhängig hinzu. Die rechte Grenze einer bereits als Komplement
verbrauchten artikellosen Längeneinheit verhindert diese Anbindung
des Dimensionsworts. *Er wirft drei Bälle weit* bleibt möglich. Die
Grenze wirkt lokal im verbinitialen Aufbau. Im Verbendbereich,
bei anderen Einheiten oder mit Partikelverben wie *hochsteigen*
können weitere unpassende Ableitungen bestehen. Die [Proben](../tests/measured_paths.py)
prüfen Wortstellung, die Verknüpfung von Maß und Verb und die
Mehrdeutigkeit im Verbalkomplex.

### Lokale Anbindung im Mittelfeld

Die Sperre gegen doppelte Adverbanbindung unmittelbar vor einem
angehobenen prädikativen Adjektiv stand ursprünglich auf dem vererbten
Kopf. So ging auch *Insgesamt sind bisher mehr als 500 Menschen betroffen*
verloren. Die lokale Projektion trägt nun `--RAISED-AP`. Eine
Extraktionsstelle oder ein weiterer Modifikator erhält den Wert.
Ein ausgesprochenes Subjekt oder Objekt eröffnet eine neue Stelle.
*Bisher* kann oberhalb des Subjekts auf denselben Zustand verweisen.

| Gepaarte Entwicklungsauswahl | Vorher | Danach | Neu | Entfallen |
|---|---:|---:|---:|---:|
| Längeneinheit vor *weit, hoch, tief*, 17 Zeilen | 3 | 5 | 2 | 0 |
| Adverb nach Form von *sein*, 52 Zeilen | 14 | 16 | 3 | 1 |

Der entfallene Treffer erreichte ein Limit. Vier der sechs entfallenen
Treffer der früheren Mengenmessung bekamen in der gezielten Nachprüfung
wieder eine Analyse. Eine Geschwindigkeitsangabe mit *mit bis zu 50
Kilometer pro Sekunde* und eine gemischte Koordination nominaler und
adjektivischer Prädikate blieben offen. Die frühere Analyse mit
*zu* als Gradwort vor der Zahl ist kein Erhaltungsziel.

### Aktualisierte Lokalisierung und Wortdiagnose

Die erneute Diagnose der ersten 5.000 Entwicklungszeilen nach dem
Ausbau der Maße, vor der Distanz- und Adverbänderung, ergab 1.832
Treffer, 573 lexikalische Lücken und 215 Abbrüche. Von 2.380 regulären
Nulltreffern hatten 1.692 eine lokale Lücke und 345 eine durchgehende
Kante. Der Rest verteilt sich auf Lücken, Teilbefunde und unbekannte
Ursachen. Die längenkorrigierte Rangfolge bleibt ein Diagnosehinweis.

| Verbindung | Auffällig bei Nulltreffern | Auffällig bei Treffern | Überschuss |
|---|---:|---:|---:|
| Präposition vor Nomen | 265 / 1.577 | 46 / 1.306 | 192,36 |
| Adjektiv vor Nomen | 121 / 1.191 | 11 / 926 | 105,73 |
| Determinierer vor Nomen | 106 / 1.744 | 8 / 1.511 | 94,40 |
| Koordination zweier Nomen | 163 / 328 | 37 / 178 | 81,98 |
| Apposition zweier Nomen | 114 / 236 | 14 / 70 | 62,83 |

Der spätere lexikalische Gesamtlauf mit den neuen Adjektiven, Vornamen
und den räumlichen Maßen erreichte 44.114 von 50.000 Zeilen ohne
Wortlücke (88,228 Prozent). Alle 43.936 bisher abgedeckten Zeilen
blieben erhalten. 7.248 Lücken in 5.886 Zeilen bestanden noch. Der
Parser benötigt in diesem Stand schon für 95 Prozent Wortabdeckung
mindestens 3.386 zusätzliche vollständig abgedeckte Zeilen.

### Genitiv von zwei und drei

Nach [Duden](https://www.duden.de/sprachwissen/sprachratgeber/Die-Zahlw%C3%B6rter-zwei-und-drei)
tragen die beiden ausgeschriebenen Zahlwörter ohne vorausgehendes
Artikelwort im Genitiv die Endung *-er*. Die Flexionsregel teilt Stamm
und MRS mit dem gewöhnlichen Kardinalzahlparadigma. Die Endung fordert
Genitiv Plural und starke Flexion. Bei den beiden Grundformen
ist die artikellose Pluralregel im Genitiv blockiert. Die Formen
in *das Spiel der zwei Mannschaften* und *das Spiel zweier Mannschaften*
bleiben verschieden. Eine nachgestellte Kennzahl wie in *Kapitel zwei*
und die Uhrzeitkonstruktionen verlangen die unmarkierte Form.
Die [Tests](../tests/genitive_numbers.py) verfolgen Zahl und Genitivattribut
über die Indizes. Sie schließen auch die frühere Nummerierung
von *Vater* in *der Vater zweier kleiner Kinder* aus.

### Flexion von Herz und freie Singularlesarten

Das Lexikon behandelte *Herz* bislang mit unbestimmtem Genus und
unpassender Pluralflexion. Die neue Flexionstabelle unterscheidet
Nominativ und Akkusativ Singular von den übrigen Formen und setzt
Neutrum voraus. Sie enthält die traditionellen Varianten *dem Herzen*,
*des Herzens* und die besonders medizinisch gebräuchlichen Varianten
*dem Herz*, *des Herzes* sowie den Plural *Herzen*. Siehe den
[Flexionseintrag im Duden](https://www.duden.de/rechtschreibung/Herz).
Der Stamm ist auch für *im Herzen der Stadt* verfügbar. Eine gelungene
Ableitung von *Das liegt mir am Herzen* belegt noch keine idiomatische
Bedeutungsanalyse.

In der vorab nach Formen abgegrenzten Teilmenge `case_forms` mit 101
Nachrichtenzeilen stieg die Zahl der Satztreffer von 9 auf 19. Alle
neun alten Treffer blieben erhalten. 14 Zeilen hatten weiter Wortlücken,
neun erreichten in beiden Läufen ein Limit und zwei wechselten vom
regulären Nulltreffer zum Limit. Die Änderung umfasst auch *zweier*
und *dreier* sowie die zeitgleich integrierten Nomen. Auf den Anteil
einer einzelnen Änderung lässt sich aus dem Vergleich nicht schließen.

Das [HDT-Skript](../scripts/free_singular_evidence.py) trennt Argumente
am Verb von artikellosen Ergänzungen einer Präposition. Es verlangt
Singular, eine großgeschriebene Form gleich dem Lemma und schließt
u. a. Zahlwörter, Determinierer, nachgestellte nominale Attribute und
Koordination aus. Der konservative Filter unterschätzt die Vielfalt.
Die vier Trainingsdateien liefern fünf verschiedene verbale Köpfe bei
*Zugang*, vier bei *Stimmung*, drei bei *Nahrung*. Bei *Planung* gibt
es in dieser Auswahl nur Präpositionen. Die Einzelfallprüfung berücksichtigt
zusätzlich Stoff-, Zustands- und Ereignislesarten. Manche Fälle wie
*Asyl* haben nur einen verbalen Kopf in dieser Auswahl. Der Befund ist
ein Suchhinweis, kein Mindestwert und keine automatische Zulassung.

Bei *Gefahr*, *Lebensgefahr*, *Stimmung* und *Missbrauch* bleiben freie
Argumente und ausgewählte PPs über dasselbe Lexem zugänglich. Das
Merkmal für die leere Artikelposition hat entgegengesetzte Werte in
beiden Konstruktionen. Bei freier Determination verhindern die
Selektionsmerkmale der jeweiligen Präposition eine erneute räumliche
Lesart etwa von *in Gefahr*. Der normale Artikel in *über den Missbrauch*
bleibt möglich. Die Zustandsprädikation *in Gefahr sein* unterscheidet
sich von der Umstandsangabe *in Gefahr schweben* und der
Zustandsänderung *in Gefahr geraten*.

Eine lokale Hypothese betrifft *in guter Stimmung*. Zwei frühere
Lesarten machten aus *in guter* eine räumliche Angabe mit Nomenellipse
und aus *Stimmung* ein selbständiges Argument von *sein*. Die
Wechselpräposition meldet jetzt eine artikellose Adjektivellipse an den
rechten Rand der PP. In dieser Konfiguration wird ein unmittelbar
folgendes artikelloses, nicht erweitertes Abstraktum als separates
Argument ausgeschlossen. Das ist eine konservative Einschränkung
bei fehlendem Diskurskontext. Eine stark kontrastierte Ellipse über
zwei Satzglieder bleibt ein mögliches Gegenbeispiel. Artikel und
koordinierte Ellipsen bleiben unabhängig. Die [Kontrollen](../tests/bare_readings.py)
prüfen die Argumentindizes, gewöhnliche NPs, falsche Endungen und
produktive Ellipsen mit den drei Satzstartsymbolen.

In `unbounded_nouns` (536 Entwicklungszeilen mit den untersuchten
Lexemen) stieg die Zahl der Satztreffer von 128 auf 192. 64 Treffer
kamen hinzu, kein früherer Treffer ging verloren. 65 Eingaben mit
Wortlücke und 25 am Ressourcenlimit blieben in diesen Kategorien.
Zehn reguläre Nulltreffer erreichten nun das Limit, 244 blieben
reguläre Nulltreffer. Die Messung umfasst alle zeitgleichen Eingriffe
ab dem Stand mit Distanz- und Adverbregeln. Sie ersetzt keine Prüfung
der gefundenen Strukturen.

### Wochentage mit Tageszeit und zeitliche Grenzen

Die [IDS-Grammatik](https://grammis.ids-mannheim.de/kontrastive-grammatik/3396)
unterscheidet temporale Nominalgruppen und Präpositionalgruppen.
Die GG hat bereits ein Schema für die Verwendung einer Tagesangabe
als temporales Adjunkt. Bei *Dienstagmittag* war die benötigte
semantische Klasse im Lexikon nicht zugänglich. Bei *Freitagabend*
ermöglichte eine offene Flexionsklasse sogar einen falschen Plural.
Siehe [Duden zur Flexion von Freitagabend](https://www.duden.de/rechtschreibung/Freitagabend).

Die 48 lexikalisch belegten Zusammensetzungen aus Wochentag (einschließlich
*Sonnabend*) und Tageszeit haben nun den gemeinsamen Typ
`weekday-part-noun-le`. Der nominale Kopf bestimmt Genus und Flexion.
Die zehn älteren GG-Einträge verwenden die Flexionsklassen für *Morgen*
bzw. *Abend* oder *Nachmittag*. Die 38 Einträge aus dem Wörterbuch
behalten ihre Flexionstabellen und ihre Kennungen. Der semantische
Typ `std-day-rel` ermöglicht die bestehende Akkusativregel `day-v-mod`.
Die Zeitrelation verknüpft das Ereignis mit der Zeitangabe.
*Seit Freitagabend* bleibt eine PP mit dem Datum als Argument.
Das leere Artikelwort übergibt den Numerus an die zeitliche Selektion.
*Freitagabende sind schön* bleibt ein regulärer Plural.
Bei offenen elliptischen Konstruktionen bleiben Grenzen. Beispielsweise
kann in *in der frühen Montagmorgen* ein deiktisches Pronomen *der*
als Komplement von *in* dienen. Das ergibt keine wohlgeformte
Nominalgruppe *der frühen Montagmorgen*.

Bei *seit Jahresbeginn*, *zu Saisonbeginn* oder *vor Spielbeginn*
lizenziert die konkrete Präposition die artikellose Zeitgrenze.
Die Einträge teilen die vorhandenen temporalen Typen für Dativ und
Akkusativ. Die [Kontrollen](../tests/weekday_parts.py) prüfen alle
Wochentagskombinationen als Adjunkt und nach *seit* und *bis*,
die Argumente der temporalen Relation, Numerus, Genus und die
Abgrenzung gegenüber falschen Nomenellipsen.

In der auf 682 Zeilen vorab abgegrenzten Entwicklungsmenge `weekdays`
stieg die Zahl vollständiger Treffer von 231 auf 250. 228 blieben
erhalten, 22 kamen hinzu. Bei den beiden regulären Verlusten stand
ein einzelnes *in* vor *verprügelt worden* bzw. *gekommen*. Im dritten
Fall, bei einem längeren Bericht über ein Fernsehinterview, wurde das
Ressourcenlimit erreicht. In allen drei früheren Ableitungen mit Rang eins
trat `in-prd` auf. Die gleichzeitige Einschränkung des Adjektivs *in*
auf prädikative Stellung nimmt diese Lesarten zurück. Die Titelfolge
allein lässt sich einbetten. Die Analyse des ganzen Berichts fehlt
trotzdem. Die Standänderung umfasst auch die Nomenkorrekturen.

Im Regressionstest verloren *Peter hat in Berlin gewohnt* und
*Die Frau hat das Haus in Berlin gekauft* jeweils genau vier
Ableitungen mit abgetrenntem `in-prd`. Die neuen Bedingungen verlangen
eine lokale PP-Lesart und erhalten *Das Kleid ist in*. Die früheren
zwei Tests der Patientenbindung beim ditransitiven Partizip nutzten
*Berlin* als Dativ neben dem Adjektiv *in*. Derselbe Indexvergleich
läuft jetzt mit einem expliziten Dativ in *Die Frau hat das Haus dem
Mann gekauft*. Die beiden Kandidaten sind eine Strukturprobe, keine
Behauptung über bevorzugte Lesarten. Die GG kennt auch noch die
fragliche Richtungslesart von *in Berlin* bei *wohnen*.

### Eigennamen am Satzanfang

Die Großschreibung am Satzanfang liefert allein keinen hinreichenden
Hinweis auf einen Namen. Das [Auswahlskript](../scripts/news_family_names.py)
beginnt mit den [Familiennamen aus Wikidata](https://names.toolforge.org/).
Es berücksichtigt einfache Schreibungen mit mindestens vier Buchstaben
und verwendet eine andere Ausgabe der Leipziger Nachrichtensammlung
([2022, eine Million Zeilen](https://downloads.wortschatz-leipzig.de/corpora/deu_news_2022_1M.tar.gz))
zur Belegprüfung. Die 2023er Prüf- und Entwicklungszeilen gehen nicht
in den Generator ein.

Für dieselbe Kombination von registriertem Vornamen und Familiennamen
werden zwei Belegzeilen verlangt. Alternativ genügt eine Kombination,
wenn zusätzlich mindestens zwei Vorkommen nach einer Personenanrede
oder einem Amtstitel vorliegen. Die Auswertung zählt je Paar höchstens
einmal pro Zeile. Fortsetzungen mit einem großgeschriebenen Namensteil
oder bestimmten Namenspartikeln zählen nicht. Häufige kleingeschriebene
Wörter werden ausgeschlossen. Das mindert Verwechslungen mit *von*,
das auch in der Vornamenliste vorkommt. Die Schwellen sind Heuristiken.
Gleichlautende Titel, Marken und Personen lassen sich damit nicht
zuverlässig trennen. Wiederholte Agenturtexte können Belege vervielfachen.

7.263 Schreibungen bestanden die Belegprüfung. Für jede wurde im Stand
vor der Erweiterung die lexikalische Abdeckung von *Name schläft.*
bestimmt. 2.836 hatten schon eine durchgehende Kante. Auch eine dem
Kontext nach unzutreffende Kante genügte hier, um keine zusätzliche
Lesart einzuführen. Die übrigen 4.427 wurden mit Blick auf homonyme
Flexionsformen geprüft. *Herren* wurde für das Paradigma von *Herr*
zurückgestellt. Bei weiteren Homographen wie *Macron* bleibt die
Lesart als Personenname möglich. Die [Tabelle](../scripts/news_family_names.tsv)
dokumentiert diese Entscheidung. Die Prüfung auf bereits abgedeckte
Formen bezieht sich auf diesen Ausgangsstand. Eine Änderung der
Tabellenwerte erfordert einen neuen Vergleich.

Ein zunächst erprobter Ansatz zur Erkennung am Satzanfang erfasste
*Biden*, konnte aber *Bidens Frau* nicht ableiten. Die endgültige
Fassung gibt den 4.426 Namen einen einzigen Lexikoneintrag je Form
mit `proper-noun-name-le`, semantischer Sorte `human` und Singular.
Die reguläre Possessivflexion erhält den Namenswert. Namen und
Anreden bleiben kombinierbar. Das Kasusmerkmal der Anrede wird
mit der gesamten Namensphrase geteilt, auch bei einem dazwischenstehenden
Titel. *Herr Müller sieht den Mann* und *Herrn Müller sieht der Mann*
haben dadurch verschiedene Rollen. Der eigenständige Nachname *Herr*
bleibt im Altlexikon erhalten. Bei *den Herr* liefert er nach wie vor
eine Eigennamenlesart. Die [Tests](../tests/family_names.py) prüfen
Kasus, Kongruenz, Genitiv, Namenswerte und die Abgrenzung von *Herr*,
*Herrn* und *Herren* als Gattungswort nach dem
[Duden-Paradigma](https://www.duden.de/rechtschreibung/Herr).

Die beiden Varianten wurden auf denselben 1.079 Entwicklungszeilen
mit einem der Kandidaten am Anfang geprüft. Vorher ergaben sich 279
Satzanalysen, mit der ersten Variante 339 und mit den lexikalischen
Einträgen und der Unterscheidung von *Herrn* und *Herren* 343.
Alle 279 früheren Treffer blieben in beiden Läufen erhalten. Bei der
zweiten Variante scheiterten 108 statt 281 Zeilen an der Wortabdeckung.
Zwölf erreichten zusätzlich ein Ressourcenlimit. Die Auswahl gibt dem
Wort am Satzanfang Gewicht, sie ist keine Zufallsstichprobe. *Foster*
hat jetzt einen Lexikoneintrag und verbindet sich unter anderem mit
*Jodie*. *Jodie Kelley* prüft weiterhin den Weg über ein registriertes
Erstglied und einen unbekannten Familiennamen.

### Mehrteilige Ortsnamen und Ortsangaben

Ein amtlicher Name wie *Neustadt an der Weinstraße* kann eine interne
Präposition enthalten. Bei einer gewöhnlichen Ortsangabe kann die Präposition
dagegen eine selbständige Relation ausdrücken. Die Ortsnamenanalyse
erhält einen einzelnen Referenten mit vollständigem Namenswert.
Ein lokal anbaufähiger PP-Teil bleibt davon unabhängig analysierbar.
Die Form des Genitivs entsteht am rechten Rand (*New Yorks Straßen*).
Zur Unterscheidung von artikellosen Namen und Namen mit festem Artikel
siehe [IDS, Stadt, Land, Fluss](https://grammis.ids-mannheim.de/fragen/5).

Das [Skript](../scripts/multiword_places.py) wählt 1.079 zusätzliche
Schreibformen aus [GeoNames](https://www.geonames.org/export/) und dem
Bestandslexikon aus. Verwendet werden belegte Gesamtformen mit zwei bis
fünf Teilen. Der erste Teil oder eine interne Präposition schränkt die
Auswahl im deutschen Sprachraum ein. Außerhalb davon gilt für den
automatischen Import zusätzlich ein Schwellenwert von 100.000 Einwohnern.
Die Genusannahme ist für die ausgewählten artikellosen Ortsnamen Neutrum
Singular. Das Verfahren kann andere historische und fremdsprachliche
Gebrauchsweisen übersehen. Das vorhandene *San Francisco* wurde in der
mehrteiligen Schreibweise vereinheitlicht und gegen Doppelimport gesichert.

Der [Inventartest](../tests/multiword_places.py) findet in *Er lebt in X.*
für jede der 1.079 Formen genau eine lokale Relation mit dem ungeteilten
Namen als zweitem Argument. Er prüft die Anbindung, keine allgemeine
Eindeutigkeit des Satzes. Nichtinitiale Akzente erfordern den
Unicode-Vergleich des ACE-Forks. *San Luis Potosí.* prüft zusätzlich
die Zeichenklasse vor einem Punkt. Auf 214 vorab durch die Namen
ausgewählten Zeilen bleiben die 19 bisherigen Satztreffer erhalten.
44 weitere kommen hinzu, drei weitere Zeilen erreichen ein Limit.

Nach der [Beschreibung der Wechselpräpositionen beim IDS](https://grammis.ids-mannheim.de/progr%40mm/6858)
kann selbst eine Bewegung an einem Ort stattfinden. Die örtliche Lesart
von *Er läuft in Berlin* bleibt daher möglich. Bei einer statischen
Aufenthaltslesart wie *wohnen* scheidet die Lesart mit räumlichem Ziel
aus. Die Direktionalpräposition als freie Angabe teilt ein Merkmal des
Ereignisses mit der semantischen Sorte des Bezugsnomens. Ein Ortsbezug
verlangt die Möglichkeit eines räumlichen Ziels. Die kleine Klasse der
Aufenthaltsverben schließt diese aus. Das lässt Zeitdauer (*über den
Winter*), Zeitgrenzen (*bis in die Nacht*), Valenz und Angaben zu
Nomina unberührt. Die Einordnung als Ort hängt von der Granularität der
vorhandenen Ontologie ab. *Berg* bleibt etwa ein physischer Gegenstand
und erhält zusätzlich die Möglichkeit der räumlichen Bezugnahme.
[52 Tests](../tests/residence.py) prüfen u. a. Kasuspaare, Kontraktionen
und Kontrollverben. *Peter hat in Berlin gewohnt* hat genau eine lokale
Lesart. Die frühere zweite Lesart enthielt ein räumliches Ziel.

### Subjektbezogenes Partizip II

Die Interpretation eines [attributiven Partizips](https://www.duden.de/sprachwissen/sprachratgeber/Partizipien-als-Attribute)
und die Verfügbarkeit des [Passivs](https://grammis.ids-mannheim.de/terminologie/183)
werden getrennt erfasst. Bei *fliehen*, *flüchten* und *stürzen*
lässt sich ein Resultat der Bewegung vom Subjekt aussagen. Eine
Spezialisierung der intransitiven Bewegungsverben lizenziert dafür
die attributive Ableitung. Die bestehende ergative und die neue
Ableitung teilen die Zuordnung von Subjekt und Bezugsnomen sowie die
perfektive Interpretation. Nur die ergative verlangt die Gleichheit
von ERG und SUBJ. *Es wurde geflüchtet* bleibt analysierbar.
Eine pauschale Erlaubnis für jedes Perfekt mit *sein* würde unter
anderem *der gerannte Mann* als isoliertes Attribut freigeben.
Der bestehende Eintrag für *steigen* genügt für *gestiegene Preise*.

Der bei *der gestürzte Mann* mögliche Bezug auf das Objekt eines
transitiven Verbs bleibt eine eigene Passivableitung. Die neue
Subjektlesart darf über lexikalisches *haben* keine Akkusativstelle
für *fliehen* erzeugen. [Die Tests](../tests/result_participles.py)
kontrollieren die gebundenen Argumente, das Fehlen einer zusätzlichen
Passivrelation und das unpersönliche Passiv. Ergänzt wurden die
Zustandswechsel bei [verwaisen](https://www.duden.de/rechtschreibung/verwaisen),
[umstürzen](https://www.duden.de/rechtschreibung/umstuerzen),
[ausbrennen](https://www.duden.de/rechtschreibung/ausbrennen) und
[abbrennen](https://www.duden.de/rechtschreibung/abbrennen). Transitive
Verwendungen haben gesonderte Valenzrahmen. Die Unterscheidung einzelner
Fachbedeutungen wie der Behandlung einer Wunde bleibt offen.

Bei 102 Entwicklungszeilen mit einschlägigen Formen stieg die Zahl
der Satztreffer von 27 auf 38. Zwölf kamen hinzu, einer entfiel.
Hier hatte *Hunderttausende Geflüchtete* einen Namen *Geflüchtete*
als Apposition erhalten. Der unten beschriebene Ausbau der Mengenangaben
gewinnt auch diesen Satz mit der Partizipableitung zurück.

### Ausdehnung und Prädikativ

*Ganz Deutschland* und *halb Berlin* haben ein unflektiertes Attribut,
das im Unterschied zu *das ganze Deutschland* einen artikellosen
geografischen Eigennamen voraussetzt. Die Umsetzung beschränkt sich
auf das Neutrum im Singular und die nichtgenitivischen Kasus. Das
Attribut bindet semantisch den Namen. Die Projektion sperrt ein weiteres
solches Attribut und einen vorangestellten Artikel. Zur Distribution
vgl. [Deutsches Wörterbuch, ganz](https://lautwandel.de/lemma/ganz/dwb?formid=G01010).
Die bisherige Adverblesart von *anders* wird um die prädikative
Verwendung wie in *Die Lage ist anders* und *Er sieht anders aus*
ergänzt. Die [Valenz von aussehen](https://grammis.ids-mannheim.de/verbs/view/400338/1)
motiviert die Bindung an das Subjekt. Die Form eröffnet kein freies
Paradigma flektierter Attribute. [69 Tests](../tests/geographic_extent.py)
prüfen insbesondere die Rolle des Namens und die prädikative Lesart.

Von 210 Entwicklungszeilen mit *anders* oder potenziellen geografischen
Attributen erhielten 57 statt 29 einen Treffer. 29 kamen hinzu, ein
vorheriger Treffer überschritt die Ressourcengrenze. Fünf vorherige
Nulltreffer erreichten ebenfalls ein Limit.

### Lokale Gruppen und Funktionsverbgefüge

*Auf Höhe* und *in Fahrtrichtung* führen einen Bezugspunkt ein.
Ein bloßer Name kann diesen ebenso ausdrücken wie eine geeignete
Ergänzung mit Kasusmarkierung. Der interne Großbuchstabe bleibt
obligatorisch. Bei *an Land* und [*von Bord*](https://www.duden.de/rechtschreibung/Bord_Schiffsdeck)
lizenziert die lokale Verbindung das artikellose Nomen.
Die Wendungen *in Szene setzen*, *zu Fall bringen*, *zu Protokoll
geben* und *außer Kontrolle geraten* nutzen dagegen die Selektion
durch den verbalen Kopf. Das entspricht der Bindung nominaler und
verbaler Komponenten in [Funktionsverbgefügen](https://grammis.ids-mannheim.de/vggf/2202).
Die Reflexivvariante und die Komplementsatzvariante haben jeweils
ihre eigene Valenz. Zustand und Übergang werden getrennt erfasst.
[Die Tests](../tests/selected_phrases.py) prüfen neben Kasus und
Artikelgebrauch auch Argumentstellen und die unabhängige Lesart von
*geraten* als Partizip von *raten*. Eine freie PP kann weiterhin
eine zusätzliche Deutung erlauben, etwa bei *in Gefahr geraten*.

In der ersten Teilmessung stieg bei 57 einschlägigen Zeilen die Zahl
vollständiger Analysen von 0 auf 21. Fünf lexikalische Lücken blieben
erhalten, eine weitere Zeile stieß an ein Ressourcenlimit.

### Empfänger, Inhalt und Kontrolle

Der gemeinsame Rahmen für Verben mit Dativobjekt und regierter PP
verlangt am ersten Objekt nun explizit Dativ. Die Rektion in der PP
bleibt eigenständig. [Informieren](https://grammis.ids-mannheim.de/verbs/view/400688)
nutzt weiterhin die Akkusativvariante. Bei
[raten](https://grammis.ids-mannheim.de/verbvalenz/400824) bezeichnet
das Dativobjekt den Adressaten, der im Infinitivrahmen zugleich
das unausgedrückte Subjekt kontrolliert. Das zu erratende Objekt
der anderen Lesart steht im Akkusativ. Eine frei angefügte PP macht
es nicht zum Adressaten.

Bei [danken](https://grammis.ids-mannheim.de/verbs/view/400217)
bezeichnet der Akkusativ den Gegenstand des Dankes und der Dativ den
Empfänger. Die Angabe der [Reaktion mit *mit* oder *durch*](https://grammis.ids-mannheim.de/verbs/view/400217/3)
hat einen eigenen Rahmen. Eine artikellose Stoff- oder Mengenlesart
im Singular scheidet als Empfänger im ditransitiven Rahmen aus.
Sonst lässt sich *für die Hilfe* in *für die* und einen vermeintlichen
Dativ *Hilfe* aufteilen. Der Akkusativ in *Sie dankt ihm die Hilfe*
bleibt möglich. Diese Selektionsannahme gilt lokal und ist bei
Personifikation oder metonymischer Verwendung überprüfungsbedürftig.
[Die Gegenproben](../tests/dative_valence.py) prüfen die Rollen vor
der Gruppierung, auch wenn ein anderer Verbeintrag eine Analyse zulässt.

### Getrennte Partikeln, Jahreskürzel und Mengenangaben

[*Ausfindig*](https://www.duden.de/rechtschreibung/ausfindig) bleibt
auch im Infinitiv und im Partizip getrennt. Ein eigener transitiver
Valenztyp verknüpft die obligatorische Partikel mit dem Verb und
erhält die Passivierung. [*Infrage* und *in Frage*](https://www.duden.de/rechtschreibung/infrage)
haben denselben Formwert bei *stellen*, *kommen* und *stehen*.
Es entsteht keine freie Verwendung wie in *Er ist ausfindig*.
Von 33 Entwicklungszeilen mit den betreffenden Schreibungen erhalten
10 statt 0 eine vollständige Analyse.

Die Tokenregel für *2023/24* verlangt das direkte Folgejahr modulo
100 und einen vierstelligen Beginn zwischen 1800 und 2199. Sie
bewahrt die ganze Zeichenfolge als Wert der Jahresrelation.
Bei *1999/00* ist damit der Jahrhundertwechsel erfasst. Allgemeine
Schrägstrichkoordination und die schon vorhandene Behandlung von
Langformen wie *2023/2024* bestehen unabhängig davon weiter. Die
[Tests](../tests/particles_seasons.py) unterscheiden sie anhand der
Relation und des ungeteilten Werts.

*Zehntausende* und [*Hunderttausende*](https://www.duden.de/rechtschreibung/hunderttausend)
nutzen die Pluralmuster von *Hunderte* und *Tausende*. Im gleichkasusigen
Gebrauch quantifizieren sie das folgende Nomen. In selbständiger
Verwendung und vor *von* steht eine nominale Analyse zur Verfügung.
Beide Schreibweisen sind bei unbestimmten Mengen möglich. Die
[Flexionsregeln](https://www.duden.de/sprachwissen/sprachratgeber/Schreibung-und-Flexion-von-%E2%80%9Ehundert%E2%80%9C-und-%E2%80%9Etausend%E2%80%9C)
unterscheiden diese Verwendung von exakten Kardinalzahlen.
[Regressionen](../tests/news_paradigms.py) prüfen insbesondere
Dativ, Plural und starke Adjektivflexion.

Von 73 Entwicklungszeilen mit Jahreskürzeln oder den erweiterten
Mengenangaben erhielten 26 statt 4 einen Treffer. Alle vier alten
Treffer blieben erhalten. Ein weiterer Fall erreichte ein Limit.
Alle genannten Teilmessungen sind nach der äußeren Form ausgewählt,
können sich überschneiden und dienen der Fehleranalyse. Ihre Gewinne
lassen sich weder addieren noch auf das gesamte Material hochrechnen.

### Speicherbedarf und Grenze der Messung

Bei den ersten 13.400 identischen Entwicklungszeilen stieg die Zahl
der Satzanalysen gegenüber dem zweiten vollständigen Lauf von 4.607
auf 4.841. 317 neue Treffer standen 83 Verlusten gegenüber, darunter
32 Abbrüche. Ein diagnostischer Lauf mit höherem Limit gewann 30
dieser 32 zurück. Der Messwert unter den ursprünglichen Grenzen
bleibt unverändert.

Das Experiment mit dem ACE-Parameter `parsing-packing-restrictor`
nimmt weitere lokale Hilfsmerkmale von der Unterscheidung gepackter
Kanten aus. Die Unifikation der konkreten Ableitung beim Entpacken
prüft die Beschränkungen weiter. Die Grammatik verlangt weiterhin
die gleichen Kasus, Kongruenz und Interpunktion. Durch die veränderte
Suchreihenfolge können sich Zeit- und Speicherabbrüche verschieben.

| Gruppe | Anzahl | Bisherige Packung | Reduzierte Auswahl | Erweiterte Auswahl |
|---|---:|---:|---:|---:|
| Zuvor verlorene Treffer am Limit | 32 | 3 | 16 | 21 |
| Weitere Treffer | 85 | 84 | 84 | 84 |
| Reguläre Fehlschläge | 45 | 0 | 0 | 0 |
| Weitere Abbrüche | 25 | 0 | 0 | 1 |

Die erste Gruppe enthält gezielt ausgewählte Problemfälle.
Die übrigen Gruppen stammen aus den ersten 13.000 Zeilen des
Entwicklungslaufs mit Zufallsstartwert 26012. Alle drei Spalten
verwenden denselben Grammatikstand nach der Ergänzung von *anders*
und dasselbe experimentelle ACE. Der mittlere gemeldete Speicherbedarf
in der zweiten Gruppe sinkt von 200.501 auf 171.566 kB. Der Folgetest
mit dem regulären ACE samt Unicode-Korrektur und der Grammatik nach
den Partikeln erreicht 20, 84, 0 und 1 Treffer in den vier Gruppen.
Das Experiment prüft die Verfügbarkeit mindestens einer Satzanalyse.
Eine Aussage über die Vollständigkeit aller Lesarten folgt daraus nicht.

### Nachprüfung im Satzinneren und Koordination von Erstgliedern

Eine zweite Namenmessung erfasst 2.031 Entwicklungszeilen mit mindestens
einer der neuen Namensformen nach dem ersten Wort. Die Zahl der
Satztreffer steigt von 548 auf 561. Von 19 neuen Treffern stammen
drei aus lexikalischen Lücken, zwei aus Abbrüchen und 14 aus regulären
Fehlschlägen. Vier frühere Treffer bleiben regulär ohne Analyse, zwei
erreichen ein Limit. Die Auswahl nach Wortform sichert weder eine
Verwendung als Name noch eine richtige Namensgrenze.

Für den Ergänzungsstrich wurden aus dem unabhängigen Nachrichtenjahrgang
2022 Kombinationen der Form *X- und YZ*, *X- oder YZ* und *X- sowie YZ*
als Kandidaten gewonnen. Ein Beleg gilt als Anlass zur Prüfung. Er
lizenziert weder eine neue Konjunktion noch eine freie Form. Die
[geprüfte Tabelle](../scripts/suspended_forms.tsv) weist 101
Kompositionsformen je ein nominales Lexem und dessen existierendes
Prädikat zu. Die Prüfung beim Erzeugen der TDL-Dateien kontrolliert
diese Kombination. Beispielsweise bezeichnet *Banken-* die
Finanzinstitution, *Städte-* verweist auf *Stadt* und *Geruchs-* auf
*Geruch*. Der Kasus und die Kongruenz der gemeinsamen Projektion
stammen weiter vom ausgedrückten Grundwort. Die
[Tests](../tests/shared_compounds.py) prüfen auch die semantischen
Indizes beider Glieder. Verbale Erstglieder wie *Heiz-* und die Lesart
als zwei getrennte Referenten mit Pluralkongruenz bleiben offen.

In der Entwicklungsmenge `shared_head` (739 Eingaben) erhöhte sich
die Zahl vollständiger Satztreffer bei den ersten 99 der 101 Formen
von 76 auf 89. Alle 76 blieben erhalten, zwölf neue Treffer hatten
vorher keine Analyse und einer hatte ein Limit erreicht. Ein bisher
regulärer Fehlschlag lief ins Limit. *Finanz-* und *Bevölkerungs-*
kamen später hinzu.

### Zeitangaben und konkurrierende Gliederungen

*Er hat vor zwei Jahre gearbeitet* ließ sich als *[vor zwei] [Jahre]*
analysieren. Die Grammatik ergänzte eine implizite Uhrzeit und konnte
den Plural als unabhängige Dauer anschließen. Beide Teile sind für
sich möglich, etwa in *Er hat vor zwei gearbeitet* und *Er hat Jahre
gearbeitet*. Die lokale Bedingung vergleicht deshalb die angrenzenden
Ränder von Projektionen (`--NUMBER-END`, `--DURATION-START`). Sie
beschränkt das Aufspalten an dieser Stelle und lässt *vor zwei Uhr*,
*vor zwei Jahren* und *vor den Kindern zwei Jahre* zu. Die numerische
Anforderung an die Dauer (`--TIME-COUNT`) ist von der Interpretation
eines Kalendertags getrennt. Die [Regressionstests](../tests/scalar_nouns.py)
umfassen auch *seit drei Jahren* und *seit 20 Jahren*. Bei anderer
Rektion, etwa unter *nach* oder direktionalem *in*, bestehen noch
konkurrierende Analysen für inkorrekte Kasusformen.

### Nominale Alternativen und Kongruenz

Bei *Vater oder Mutter kommt* kann schon eine der beiden Personen das
Subjektprädikat erfüllen. Auch *Vater oder Mutter kommen* ist möglich.
Zur Variation bei ausschließender und einschließender Interpretation
siehe die [Sprachberatung von Dr. Bopp](https://blog.leo.org/tag/kongruenz/page/5/).
Die GG kodiert die beiden Numeri als mögliche Kongruenzwerte, ohne daraus
eine logische Exklusivität abzuleiten. Für die dritte Person verknüpft
`nominal-alternative-content` den Numerus beider Alternativen mit dem der
Gruppe. Ein pluralisches Glied schließt den Singular der Gruppe aus.
Zwei Singulare lassen die Entscheidung offen, bis ein Kongruenzpartner
sie verlangt. So erzeugt ein Objekt wie *Haus oder Wohnung* keine
zweite Analyse wegen einer ungenutzten Numeruswahl. Die bisherige
Behandlung der ersten und zweiten Person bleibt getrennt. Insbesondere
Annäherungskongruenz mit dem nächststehenden Konjunkt ist damit nicht
umfassend modelliert.

Die Konstruktion mit zwei offenen Artikelstellen ist auch für *oder*
verfügbar. Das ist eine eigene Erweiterung der oben beschriebenen
Analyse. Die [Tests](../tests/nominal_alternatives.py) prüfen die
zwei Einzelindizes, den Gruppenindex, die Bindung der drei Quantoren,
die Argumentstelle des Verbs sowie Kasus, Person und Numerus.
Eine Alternativfrage wie *Er arbeitet, oder?* behält ihren eigenen Weg.

Auf den 647 Entwicklungszeilen der Auswahl `nominal_alternative` gelangen
vor der Änderung 125 vollständige Satzanalysen, danach 147. Alle
bisherigen Treffer blieben erhalten. Zwei weitere reguläre Fehlschläge
erreichten das Ressourcenlimit. Die Auswahl anhand der Schreibweise
enthält auch andere Vorkommen von *oder*.

### Zählbarkeit und Koordination

In *Bienen und Honig* ist nur der zweite Referent als Stoff
konzeptualisiert. Die frühere Identifikation des gesamten syntaktischen
Kopfes übertrug die Bedingung an den jeweils anderen Konjunkt.
`MASS-NOUN` steht jetzt am individuellen Index neben `MASS-UNIT`.
Beide Vorkommen von *mit* in *mit Wasser* und *mit einem Hammer*
verlangen denselben Kasus. Auch in *mit Wasser und einem Hammer*
bleibt diese Bedingung erhalten. Der Inhalt beider Nominalgruppen
und ihre internen Selektionsbedingungen bleiben voneinander unabhängig.
Die [Tests](../tests/mixed_coordination.py) prüfen zusätzlich die
Quantoren, Prädikatsargumente und die Auswahl des gemessenen Stoffes.

### Gleichlautende Stämme im Wörterbuch

Die bisherige Dublettenkontrolle behandelte *schaufel* als Beweis für
ein bereits erfasstes Nomen *Schaufel*. Sie übersah auch den Unterschied
zwischen der Herkunftsangabe in *Kölner Dom* und der Personenbezeichnung
in *den Kölnern*. Der [Import](../scripts/wiktionary.py) unterscheidet
jetzt ausschließlich verbal belegte Stämme mit geprüftem substantivischem
Genus sowie Herkunftsadjektive des Typs `place-er-le` mit passender
Einwohnerbedeutung. Eine passende nominale Relation im Kernlexikon
sperrt die Ergänzung. Beide Gruppen verlangen vollständige Kasusparadigmen
in beiden Numeri. Gebrauchsbeschränkungen und die Bedeutung der einzelnen
Wörterbuchlesart werden vor der Generierung berücksichtigt.

Der isolierte Vergleich beider Generatorstände auf demselben
Wörterbuchauszug ergab 108 zusätzliche Lemmata, 237 Lesarten und 441
Flexionszeilen. Nur diese Ergänzungen wurden übernommen. Die
[Kontrollen](../tests/wiktionary.py) unterscheiden *das Schaufeln* als
substantivierten Infinitiv von *zwei Schaufeln* als Gegenständen.
Sie prüfen beim Einwohnernamen auch, dass eine mögliche Ellipse wie
*den Kölner [Vereinen]* keine Dativform des Nomens *Kölner* vortäuscht.

Für weitere elf Nomen wie *Käse*, *Kanu* und *Hoch* wurden auch
nichtverbale Homographen einzeln hinsichtlich ihrer Lexikontypen
geprüft. Die jeweils erwartete Menge nativer Kategorien dient als
Vorbedingung für die Ergänzung. Diese zweite Gruppe trägt 20
Lesarten und 48 Flexionszeilen bei. Stofflesarten von *Käse*, *Rum*
und *Fett* verwenden denselben Typ wie *Brot*.

### Paare mit unterschiedlichem Numerus

[Zwarts (2008)](https://www.phil.uu.nl/seminarai/Previous/Zwarts08.pdf)
diskutiert auch englische Paare mit singularischem und pluralischem
Glied. Für die deutsche Verteilung dienen hier unabhängige Belege.
In [Leipzig 2022, 1 Million Nachrichtensätze](https://downloads.wortschatz-leipzig.de/corpora/deu_news_2022_1M.tar.gz)
finden sich unmittelbar nach *mit, von, zwischen, für, ohne, an, auf,
aus, bei, gegen* oder *neben* je 16 Vorkommen von *Familie und Freunden*
und *Freunden und Familie*. Die Zählung ignoriert Großschreibung am
Anfang der Präposition und erfasst die genauen Wortfolgen. Die Daten
motivieren die beiden Reihenfolgen. Sie entscheiden nicht, welche
Kombinationen ohne Kontext natürlich sind.

Die Konstruktion verlangt mindestens einen artikelfordernden Singular.
Für *Mutter und Kinder* genügt die erste Stelle. Steht der abhängige
Singular rechts, muss die linke Seite entweder selbstständig artikellos
sein oder eine Pluralform eines sonst artikelpflichtigen Nomens.
Die drei Wege schließen sich aus. Zwei reguläre freie NPs bleiben
bei der alten Koordination. Die Flexion beider Wörter trägt unabhängig
zum selben Kasus bei. Die Pluralerweiterung setzt nominale Flexion
voraus. Der adjektivisch flektierte Singular bleibt etwa in
*Ratsmitglied und Vorsitzender* möglich. *Junge* als adjektivischer
Plural darf die falsche schwache Akkusativform in *Er sieht Junge und
Hund* nicht über die neue Regel umgehen. Die Reichweite dieser
Abgrenzung ist eine Arbeitshypothese. Die
[Tests](../tests/bare_pairs.py) prüfen beide Richtungen, den Kasus
und den gemeinsamen Referenten.

Eine Hilfsprobe verwendet die ersten 25.000 Entwicklungszeilen eines
festen Satzlaufs. Aus regulären Treffern und Fehlschlägen wurden die
durch die automatische Wortartannotation als NN eingestuften Nachbarn
von *und*, *oder* und *sowie* extrahiert. Beide Nachbarn müssen einfache
großgeschriebene Wörter ohne direkt abhängige Artikel, attributive
Adjektive oder Numeralia sein. Unter 910 verschiedenen Dreiergruppen
mit dem Startsymbol `utterance-non-v` gelangen zunächst 683 Analysen,
nach den Änderungen an *oder* 704, nach der Trennung von Stoff- und
Zählnomen 733, nach der ersten Wörterbuchergänzung 735 und mit
gemischtem Numerus 766. Die Annotation ist fehlerbehaftet. So konnte
*Liebe und Betrug* über ein Personenprädikat zu *lieb* analysiert
werden. Diese Zahlen beschreiben isolierte Gruppen und zählen nicht
zur Satzabdeckung.

### Rollen von Subjekt und Objekt bei Alternativen

In *Peter trinkt Bier oder Wein* erlaubte die neue Singularkongruenz
auch *Bier oder Wein* als Subjekt und *Peter* als Getränk. Für die
wörtlichen Rahmen von *essen* und *trinken* ist der Konsument mit
der vorhandenen semantischen Klasse `food_subst_poly` unverträglich.
Das Merkmal `--INGESTER` verteilt die Anforderung über Nominalgruppen,
ohne die Sorten der beiden Referenten zu identifizieren. Es gibt kein
generelles Belebtheitsgebot für Subjekte. Die [Kontrollen](../tests/mixed_coordination.py)
prüfen beide Vorfeldbelegungen, Personen als Alternativen, Passiv,
*der Motor trinkt viel Benzin* und *Bier oder Wein schmeckt gut*.
Personifikation und Metonymie bei expliziter Stofflesart bleiben eine
Grenze. Die Selektion kann die lexikalische Mehrdeutigkeit eines Wortes
nicht generell auflösen.

Beim propositionalen *glauben* wird die Bedingung für den Träger
der Überzeugung auf die einzelnen Alternativen übertragen. Sie betrifft
nur die Kombination aus stummem nominalem Kopf und stummem Artikel im
Singular. In *für die große oder sie glaubt* darf die Grammatik nicht
*für die* abtrennen und *große* als autonomes feminines Subjekt verwenden.
Die ganze NP *die große* bleibt zulässig. Der
[Mehrdeutigkeitstest](../tests/ambiguity.py) trennt die bisherige Grenze
von 13 Analysen von der neuen Singularstruktur *[Karl für die große]
oder [sie] glaubt*. Letztere verlangt Karl als linken Index, das
Pronomen als rechten, die PP an Karl und die Disjunktion als Subjekt
von *glaubt*. Für diese Struktur ist jede der drei bereits vorhandenen
lexikalischen Analysen des eingebetteten *eintreten* höchstens einmal
zulässig. Die kontextuelle Plausibilität der einzelnen Lesarten ist
dadurch nicht gesichert.

### Verlauf auf derselben Stichprobe

Die folgenden Zahlen beziehen sich jeweils auf die ersten 5.000
Entwicklungszeilen in der festgelegten Reihenfolge, mit Satzstartsymbolen,
strenger Zeichensetzung und unveränderter Ressourcengrenze. Das ist eine
wiederholt ausgewertete Entwicklungsstichprobe. Die zweite Hälfte des
Korpus war daran nicht beteiligt.

| Stand | Vollständige Treffer | Anteil |
| --- | ---: | ---: |
| Erster Gesamtlauf | 1.627 | 32,54 % |
| Zweiter Gesamtlauf | 1.749 | 34,98 % |
| Dritter Gesamtlauf, erster Abschnitt | 1.837 | 36,74 % |
| Zwischenstand vor dem Ausbau der Ergänzungsstriche | 1.867 | 37,34 % |

Im letzten Vergleich kamen 20 Sätze aus regulären Fehlschlägen,
zwölf aus Wortlücken und 15 aus Ressourcenabbrüchen hinzu. 15 frühere
Treffer blieben ohne Analyse und zwei erreichten ein Limit. Bei der
Nachprüfung mit der späteren Grammatik einschließlich gemischter
Stoff- und Zählnomen gelangen zehn dieser 17 Eingaben. Bei fünf der
sieben übrigen steht im früheren Ergebnis die Adjektivlesart von *in*.
Eine solche Kontrolle der Verluste ist auch bei positiver Bilanz nötig.

### Präposition mit Artikel und nachgestelltem Datum

Bei *am Mittwoch (28. Juni)* steckt der Artikel in *am*. Die frühere
Analyse erwartete als erstes Glied der Apposition eine vollständige
Nominalphrase. Die neue Regel lässt die Artikelstelle des Wochentags
offen. Sie verlangt dort eine definite schwache Form, die in diesem
Fall die Verschmelzung bereitstellt. Der Zusatz kann den Wochentag im
Dativ Singular präzisieren. Bei *am Mittwoch, 28. Juni, kommt er*
verlangt die Variante mit Komma eine tatsächlich gesetzte erste Grenze.
Die zweite Grenze folgt der vorhandenen Paarungsregel. Vgl.
[Duden, Datum, D 32](https://www.duden.de/sprachwissen/rechtschreibregeln/datum)
und zum Kasus bei ausgesprochenem Artikel
[IDS, Wochentage mit Datumsangabe](https://grammis.ids-mannheim.de/fragen/3185).

Der Tag und das Monatsdatum erhalten zwei Indizes mit `appos_rel`.
`ord_rel` beschränkt den Index des Monats, dessen eigener Quantor
über eine qeq-Bindung auf das gemeinsame Label zugreift. Nur die
Kalenderanwendung verlangt, dass die Klasse der Ziffernfolge zum
möglichen Tagesbereich des Monats passt. In *der 32. Mann* bleibt
dieselbe Ordinalbildung verfügbar. Der Februar erlaubt bis zu 29
Tage. Schaltjahre und die rechnerische Übereinstimmung des Datums
mit dem Wochentag werden nicht geprüft. Das Wort *Juni* kann in
anderen Kontexten unabhängig als Zeitangabe auftreten. Solche
Anschlüsse und asyndetische Reihungen können weiterhin Eingaben mit
fehlenden Kommas analysieren. Die [Tests](../tests/weekday_dates.py)
unterscheiden deshalb eine unzulässige Anwendung der neuen Regel von
einer selbstständigen anderen Ableitung.

### Lexikalische Zwischenmessung

Nach der ersten Ergänzung homographer Nomen hatten 44.378 der
50.000 Entwicklungszeilen durchgehende lexikalische Abdeckung
(88,756 Prozent). Alle 44.300 zuvor abgedeckten Zeilen blieben
erhalten. In 5.622 Zeilen fehlten insgesamt 6.947 Positionen.
Die 78 zusätzlich abgedeckten Zeilen betreffen mehrere Änderungen
zwischen den Messpunkten. Eine Lexikonkante kann die falsche
Wortart oder Lesart liefern. Diese Messung ist daher nur eine
notwendige Bedingung für eine vollständige Satzanalyse.

### Wie viel kann eine einzelne Erweiterung erreichen?

Der letzte vollständige Entwicklungslauf vor GG 1337 hatte 17.296
Treffer, also 7.704 zu wenig für 50 Prozent. Im dritten, abgebrochenen
Lauf sind es 13.604 von 37.286. Diese Zahl beschreibt nur den tatsächlich
verarbeiteten Teil. Für 50 Prozent fehlen dort 5.039 Treffer.
Die [Aufschlüsselung](../scripts/news_opportunities.py) teilt die Sätze
nach vorhergesagten UD-Konjunkten auf. Enthält ein Satz mehrere Typen,
hat ein nominales Konjunkt Vorrang vor einem verbalen. Ohne Konjunkt
bleibt auch eine Zeile mit einer satzinitialen Konjunktion in der letzten
Gruppe. Die automatische Annotation ist fehleranfällig.

| Konjunkt im dritten Lauf | Satz | Keine Ableitung | Wortlücke | Limit |
|---|---:|---:|---:|---:|
| Nomen oder Eigenname | 1.976 | 4.754 | 1.157 | 574 |
| Verb oder Hilfsverb, ohne nominales Konjunkt | 1.245 | 2.274 | 692 | 360 |
| Sonstiges | 326 | 642 | 212 | 59 |
| Kein Konjunkt vorhergesagt | 10.057 | 9.994 | 2.261 | 703 |

Selbst unter der extremen Annahme, alle 4.754 regulären Fehlschläge
der ersten Zeile würden gelöst und es ginge kein Treffer verloren,
fehlten noch 285 Treffer. Die 4.754 sind eine Obergrenze für einen
Eingriff, der sich auf genau diese Zelle beschränkt. In vielen dieser
Sätze scheitert bereits eine andere Konstruktion. Für die wiederholt
verwendeten 5.000 Zeilen mit 1.867 Treffern beträgt die Lücke 633.
Die unabhängige Prüfhälfte bleibt unberührt.

### Artikellose Reihen mit additivem Abschluss

*Hund, Katze und Maus* zeigt dieselbe Lizenzierung durch die Gruppe
wie *Hund und Katze*. [Heycock und Zamparelli](https://www.research.ed.ac.uk/en/publications/coordinated-bare-definites/)
untersuchen die Artikellosigkeit koordinierter Nomina. Die
[IDS-Beschreibung der Koordination](https://grammis.ids-mannheim.de/terms/view/1233)
betont die gemeinsame syntaktische Funktion. Die folgende Umsetzung als
rechtsverzweigende HPSG-Regel ist eine eigene, engere Hypothese.

Die vollständige Verbindung mit *und* ist die rechte Tochter. Links
steht ein flektiertes Nomen im Singular mit offener Artikelstelle.
Auch ein kongruierendes Attribut ist möglich.
Die Regel verlangt den Trennmarker und vererbt den von außen geforderten
Kasus an beide Seiten. Sie kann dieselbe Reihe weiter verlängern.
Die Gruppe steht in der dritten Person Plural. Die Regel setzt eine
neue Gruppenrelation mit eigenem Quantor und einen Quantor für das
erste Nomen ein. Die bereits quantifizierte rechte Gruppe bleibt
erhalten. Die semantischen Selektionsbeschränkungen der nominalen
Koordination gelten auch am impliziten Verbindungsknoten.
Die Lizenz liegt in `RESTR-COLL`, damit ACE bereits in der gepackten
Chart gewöhnliche Koordinationen von erweiterbaren Paaren unterscheidet.

Eine zusätzliche Variante für *sowie* wurde zurückgenommen. Sie
lizenzierte in Verbindung mit einer bestehenden Appositionsanalyse
etwa *Er sieht Junge, Mutter sowie Kind*. Dabei wurde *Junge* als
substantiviertes Adjektiv im Plural interpretiert. Die entsprechende
Ausweichanalyse mit *und* bestand bereits im Ausgangsstand. Eine
pauschale Sperre für substantivierte Adjektive würde auch korrekt
flektierte Formen ausschließen.

Die [Kontrasttests](../tests/bare_series.py) prüfen unter anderem
die drei möglichen Positionen von *Soldat* bzw. *Soldaten* im
Akkusativ und Dativ. Für jede Position gibt es 32 verschiedene
Kombinationen anderer Nomen. Das ergibt 192 positive und 192
negative Fälle. Eine Nominativreihe mit *Jungen* wäre kein
geeigneter Negativfall, weil das Wort auch ein Plural sein kann.
Weitere Tests prüfen Pluralkongruenz, Zeichensetzung, die Referenten
der Einzelglieder und die Rollen der Gruppe.

Die Teilmessung wählt vor dem Parsen nach dem Oberflächenmuster
`bare_series` aus. Sie enthält auch *sowie* als Kontrolle sowie
Eigennamen und mehrdeutige Wörter. Diese Trefferquote darf man nicht
auf das gesamte Korpus übertragen.


| Entwicklungsmenge | Stand | Satz | Keine Ableitung | Wortlücke | Limit |
|---|---|---:|---:|---:|---:|
| 863 ausgewählte Zeilen | vor der Erweiterung | 225 | 477 | 87 | 74 |
| dieselben 863 | mit der Reihenregel | 237 | 466 | 87 | 73 |
| erste 1.000 ohne Vorauswahl | früherer Zwischenstand vor GG 1337 | 391 | 467 | 103 | 39 |
| dieselben 1.000 | mit der Reihenregel | 391 | 468 | 103 | 38 |

Verglichen wurden für die Teilmenge der letzte Grammatikstand vor der
Versionsanhebung auf GG 1337 und der lokale Entwurf einschließlich
der Änderungen an der ACE-Speicherverwaltung. Für die 1.000 Zeilen
diente der Anfang eines älteren Laufs über 2.081 Zeilen als Vergleich.
Beide Vergleiche verwenden die drei Satzstartsymbole und die unten
genannten Standardgrenzen. Durch die unterschiedlichen Ausgangsstände
und mögliche Schwankungen am Zeitlimit lassen sich Differenzen nicht
allein der Grammatik zuschreiben.

In der Teilmenge stieg die Trefferquote von 26,07 auf 27,46 Prozent.
Alle 225 früheren Treffer blieben erhalten. Elf neue kamen aus der
Spalte ohne Ableitung, einer aus der Spalte mit Ressourcenlimit.
Bei allen zwölf enthielt die erste gesondert ausgelesene Ableitung
die neue Regel, unter anderem bei *Feuerwehr, Rettungsdienst und
Polizei*. Zwei bisher erfolglose Sätze liefen neu ins Limit,
zwei andere verließen es ohne Analyse.

Die zwölf Treffer sind keine zwölf validierten Bedeutungsanalysen.
Bei *Schaufenstertafeln* (ID 61994) liefert die erste Ableitung eine
Nominalisierung von *tafeln*. Gemeint sind wohl Tafeln im Plural.
Bei *unter einen Hut bringen* (ID 94759) bleibt die idiomatische
Lesart offen. Beides verlangt eine lexikalische Untersuchung.
Eine pauschale Sperre für substantivierte Infinitive in Reihen
würde auch Wörter wie *Lesen* und *Schreiben* betreffen.

Keine der zwölf IDs liegt unter den ersten 1.000 Entwicklungszeilen.
Dort blieb die Menge der vollständig analysierten Sätze gleich.
Für 50 Prozent fehlen 109 Treffer. Selbst wenn jede der 103 Zeilen
mit lexikalischer Lücke sofort eine vollständige Analyse erhielte,
läge der Anteil bei 49,4 Prozent. Von den 468 regulären Fehlschlägen
haben 264 kein vorhergesagtes Konjunkt, 117 ein nominales, 66 ein
verbales ohne nominales und 21 ein anderes. Die Prüfhälfte und
eine neue Gesamtmessung über die Entwicklungsdaten stehen noch aus.

### Wie ein vermeintlicher Kasusfehler die Steigerung betrifft

Die Gegenprobe *Er sieht junger Mann, Vater und Kind* erhielt über
`ax-comp_infl_rule` ein komparatives Adverb *junger*. Das Adjektiv
stand daher außerhalb der Nominalgruppe. Die adverbialen Einträge
von *arm, dumm, groß, hart, jung, kalt, krank, kurz, lang, schwach,
schwarz* und *warm* erben jetzt dieselbe Umlautanforderung
`aclass_+u` wie ihre attributiven und prädikativen Gegenstücke.
Die [Paradigmentests](../tests/news_paradigms.py) unterscheiden
*jünger* als Komparativ von *junger* in *ein junger Mann*. Sie
kontrollieren auch *jungen Mann* und *jüngeren Mann* im Akkusativ.

Die Korpusläufe in der Tabelle fanden vor dieser letzten Korrektur
statt. Danach wurden alle zwölf neuen Treffer und die Zeilen mit
möglicherweise betroffenen Zeichenfolgen (Stamm gefolgt von
`er`, `st` oder `est`, auch innerhalb von Wörtern, ohne Beachtung
der Großschreibung) erneut analysiert. Alle 25 geprüften IDs
behielten ihren Status. Sechs gezielte Testgruppen mit zusammen
726 Fällen und die 211 Paradigmentests liefen ohne Fehler. Diese
Kontrollen ersetzen weder eine vollständige Regression noch eine
manuelle Bewertung sämtlicher neuer Lesarten.

## Reproduktion

Die beiden Repositories liegen hier nebeneinander. Die folgende Folge
läuft aus dem Wurzelverzeichnis der GG. Sie erwartet das originale
Leipzig-Archiv unter `build/news/` und ein kompiliertes Image. Die Option
`--sentences` schränkt die Startsymbole auf `utterance-v-scnd`,
`utterance-turn-seq` und `utterance-coord` ein. Ohne diese Option gelten
die normalen Startsymbole der GG. Der Parser erhält keine Korpusannotation.
Großschreibung und `strictpunct` gelten unverändert. Die Standardgrenzen
sind 14 Sekunden und je 900 MiB für Chart und Entpacken. Grenzfälle werden
im jeweiligen Lauf als Fehlschlag gezählt. Ein nachträglicher Einzelerfolg
ändert den ursprünglichen Messwert nicht.

```sh
A=../ace-fork/build
D=build/news
F=$D/deu_news_2023_100K.tar.gz
G=$D/candidate.dat
(cd ../ace-fork && bash apple-silicon/build.sh --lexical-audit)
python3 tests/lexical_audit.py "$G" --ace "$A/ace" --audit "$A/ace-lexical-audit"
python3 scripts/news_lexical_audit.py "$F" "$G" "$D/lex.jsonl" --ace "$A/ace-lexical-audit"
python3 scripts/news_coverage.py "$F" "$G" "$D/dev.jsonl" --development 1000 --ace "$A/ace"
python3 scripts/news_coverage.py "$F" "$G" "$D/sentences.jsonl" --development 1000 --ace "$A/ace" --sentences
python3 tests/regression.py --ace "$A/ace" "$G"
```

Für die Abschlussmessung ersetzt `--evaluation` die Entwicklungsoption.
Die Abschlussmessung umfasst immer die gesamte Prüfhälfte. Für jeden
Lauf ist eine neue Ausgabedatei erforderlich. Die Ausgabe enthält IDs
und Status. Der Wortdiagnoselauf speichert zusätzlich die fraglichen
Formen und wird nur auf Entwicklungsdaten ausgeführt.

Für eine von der GG unabhängige Strukturhypothese kann man die 50.000
Entwicklungszeilen lokal mit [UDPipe](https://ufal.mff.cuni.cz/udpipe/1/models)
und dem Modell German HDT 2.5 annotieren. Das Modell und die erzeugten
Texte bleiben lokal. Das Skript kontrolliert die Prüfsumme des Modells.
Im ersten Lauf ließen sich alle 50.000 Eingaben zeichengetreu ausrichten.
Das besagt nichts über die Richtigkeit der vorhergesagten Dependenzen.

```sh
python3 -m pip install --disable-pip-version-check --no-deps --only-binary=:all: --target "$D/udpipe-python" ufal.udpipe==1.4.0.1
curl -fLsS https://raw.githubusercontent.com/jwijffels/udpipe.models.ud.2.5/master/inst/udpipe-ud-2.5-191206/german-hdt-ud-2.5-191206.udpipe -o "$D/hdt.udpipe"
PYTHONPATH="$D/udpipe-python" python3 scripts/news_dependencies.py "$F" "$D/hdt.udpipe" "$D/udnews.jsonl"
(cd ../ace-fork && bash apple-silicon/build.sh --diagnose)
python3 scripts/news_localize.py "$F" "$D/udnews.jsonl" "$G" "$D/loc.jsonl" --ace "$A/ace-diagnose" --workers 2
python3 scripts/news_ranking.py "$D/udnews.jsonl" "$D/loc.jsonl" > "$D/ranking.tsv"
```

Die Aufschlüsselung nach Koordination benötigt eine Ergebnisdatei mit
Satzstartsymbolen in der ursprünglichen Entwicklungsreihenfolge.
Für den gepaarten Vergleich der Reihen sind `G0` und `ACE0` das alte
Grammatikimage und die frühere ACE-Binärdatei. Die zweite Messung
übernimmt exakt die IDs der ersten.

```sh
python3 scripts/news_opportunities.py "$F" "$D/udnews.jsonl" "$D/sentences.jsonl" --percent 50
python3 scripts/news_domains.py "$F" "$G0" "$D/before.jsonl" --domain bare_series --ace "$ACE0" --workers 4
python3 scripts/news_domains.py "$F" "$G" "$D/after.jsonl" --baseline "$D/before.jsonl" --ace "$A/ace" --workers 4
python3 tests/test_news_opportunities.py
```

Standardmäßig werden die ersten 5.000 Entwicklungszeilen lokalisiert.
Eine fehlende kurze Spanne zählt je Satz und Kategorie höchstens einmal.
Satzumspannende Treffer werden ausgelassen. Innerhalb von Längenklassen
zu je sieben Wörtern ohne Interpunktion werden mindestens drei erfolgreiche
Vergleichssätze verlangt. Von den Problemfällen wird die erwartete Zahl
solcher Befunde nach der Rate in den erfolgreichen Analysen abgezogen.
Die Rangfolge dient der Fehlersuche. Mehrere Probleme können denselben
Satz betreffen, daher ergeben die Werte keine Prognose des Zugewinns.

Für die unabhängige Diagnose auf dem lokalen JSONL-Korpus der
[Fehlerlokalisierung](grammar-localization.md) dienen folgende Schritte.

```sh
C=build/diagnosis/corpus.jsonl
(cd ../ace-fork && bash apple-silicon/build.sh --lexical-profile)
python3 tests/lexical_profile_check.py "$G" --ace "$A/ace-lexical-profile"
python3 scripts/coverage_manifest.py "$C" "$G" "$D/scores.jsonl" --ace "$A/ace"
python3 scripts/lexical_profile.py "$C" "$G" "$D/profile.jsonl" --ace "$A/ace-lexical-profile"
python3 scripts/profile_probes.py "$C" "$D/profile.jsonl" "$D/scores.jsonl" "$G" "$D/probes.jsonl" --ace "$A/ace"
python3 tests/phrase_probes.py
python3 scripts/phrase_probes.py "$C" "$D/scores.jsonl" "$G" "$D/phrases.jsonl" --ace "$A/ace"
python3 scripts/phrase_probes.py "$C" "$D/scores.jsonl" "$G" "$D/single.jsonl" --follow-up "$D/phrases.jsonl" --ace "$A/ace"
python3 scripts/free_singular_evidence.py "$D"/hdt-?-?.conllu > "$D/free-nouns.tsv"
python3 scripts/preposition_evidence.py "$D"/hdt-*.conllu > "$D/pp.tsv"
python3 scripts/selection_evidence.py "$D"/hdt-*.conllu > "$D/selection.tsv"
python3 scripts/occupation_titles.py
python3 scripts/given_names.py
python3 scripts/combining_forms.py
rev=34ce79c5eccb7bc1f24087a7a3edb1a100bf39e4
curl -fsSL "https://raw.githubusercontent.com/berlin/haeufige-vornamen-berlin/$rev/data/[2012-2023]/all_names.json" -o "$D/berlin#1.json"
python3 scripts/registered_names.py "$D"
python3 scripts/news_family_names.py
# Optionale Evidenzprüfung mit den unabhängig bezogenen Archiven
curl -fLsS https://names.toolforge.org/downloads/familynames.csv.gz -o "$D/familynames.csv.gz"
curl -fLsS https://downloads.wortschatz-leipzig.de/corpora/deu_news_2022_1M.tar.gz -o "$D/deu_news_2022_1M.tar.gz"
python3 scripts/news_family_names.py --directory "$D"
python3 scripts/multiword_places.py "$D/cities500.zip"
```
