# Wie aus einem Verb ein Nomen wird

*Das Warten der Kinder auf den Bus* bezeichnet einen Vorgang. Die Kinder
warten, und auf den Bus richtet sich ihr Warten. Die GG gewinnt diese
Information direkt aus dem Lexikoneintrag für *warten auf*. Ein weiteres
Lexem pro regelmäßig gebildetem Nomen ist dafür entbehrlich.

## Sprachliche Grundlage

Die [IDS-Grammatik zur Infinitivkonversion](https://grammis.ids-mannheim.de/systematische-grammatik/1355)
behandelt den Kategorienwechsel als Wortbildung. In der GG motiviert das
eine Familie lexikalischer Regeln. Sie operieren auf einer morphologisch
lizenzierten Infinitivform. Die Beschränkung auf bestimmte Valenzrahmen
ist eine Entscheidung dieser Implementierung.

Die [IDS-Analyse des adnominalen Genitivs](https://grammis.ids-mannheim.de/fragen/4549)
zeigt für Ableitungen auf *-ung*, weshalb die syntaktische Form Genitiv
allein die Rolle des Beteiligten nicht festlegt. Für Infinitive prüfen wir
die folgende eigene Analyse an den Argumenten des zugrunde liegenden Verbs.

| Nominalgruppe | Verbbasis | Verknüpfung im Ereignis |
| --- | --- | --- |
| das Schlafen des Kindes | Das Kind schläft. | Das Kind besetzt ARG1. |
| das Lesen des Buches durch den Mann | Der Mann liest das Buch. | Das Buch besetzt ARG2, der Mann ARG1. |
| das Warten der Kinder auf den Bus | Die Kinder warten auf den Bus. | Die Kinder besetzen ARG1, der Bus ARG2. Die Präposition regiert den Akkusativ. |
| das Sichwaschen des Kindes | Das Kind wäscht sich. | ARG1 und ARG2 teilen den Index des Kindes. |
| das Nachdenken über den Plan | Jemand denkt über den Plan nach. | Das Partikelverb liefert das Prädikat. Der Plan besetzt ARG2. |

Bei *das Lesen der Kinder* können die Kinder selbst lesen. In einem
passenden Kontext kann auch jemand die Kinder „lesen“. Die Zuordnung ist
deshalb je Valenzrahmen festgelegt. Die GG kennt keine allgemeine Regel,
nach der ein Genitiv immer den Handelnden benennt. Weltwissen über
plausible Leser oder lesbare Gegenstände ist in diesem Modell begrenzt.

## Umsetzung in der GG

1. Die [Regeltypen](../conversion-types.tdl) verlangen einen einfachen
   Infinitiv ohne *zu* mit referentiellem Subjekt. Die vorhandene
   Verbmorphologie liefert die Form. Eine vom Verb geforderte Partikel
   muss bereits integriert sein. Die [Flexionstabelle](../vx-infinitive.tab)
   behandelt neun Ausnahmen der verbalen Endungswahl, darunter *feiern*
   und *leeren*. Sie enthält keine Nominalisierungen.
2. Die [lexikalischen Regeln](../conversion-rules.tdl) bilden einen
   nominalen Stamm. Die reguläre Nomenflexion liefert Neutrum Singular
   und den Genitiv auf *-s*, etwa *des Aufstehens*. Die Kasusbestimmung
   erfolgt erst im nominalen Kontext. Großschreibung gilt auch für
   vollständige Komposita wie *Zeitungslesen*.
3. In der MRS führt `nominalization_rel` einen eigenen nominalen Index
   ein. Ihr ARG1 verweist auf das Label des tempuslosen Verbereignisses.
   Beide Relationen haben dieselbe Textspanne. Das Verbprädikat stammt aus
   der gewählten lexikalischen Lesart. Pronomen, Genitiv und selektierte PP
   werden, soweit realisiert, mit den passenden Argumenten verbunden.
4. Die [Genitiv- und Agensregeln](../schemata.tdl) teilen den Index
   lokal mit der Projektion. Der Kopfeintrag `--INF-GEN` trägt den
   Argumentrahmen über attributive Adjektive hinweg. So bleiben bei
   *das schnelle Lesen des Buches* sowohl der Bezug von *schnelle*
   auf das Lesen als auch der Bezug des Buches auf das Verb erhalten.
   Ein Subjektgenitiv schließt ein weiteres
   Agens über *durch* aus. Nach einem Objektgenitiv bleibt ARG1 zugänglich.
   Eine freie Orts- oder Wegangabe kann unabhängig davon möglich sein.
5. [Lexikalische Filter](../lfr.tdl) geben der produktiven Analyse Vorrang
   vor einer gespeicherten Ereignisparaphrase und der Zerlegung einer
   Verbpartikel als nominales Erstglied. Eine eigenständige Lesart als
   Mahlzeit bei *Essen* oder als Brief bei *Schreiben* bleibt erhalten.
   Der Besitzrahmen von *besitzen* schließt die produktive Vorgangslesart
   seines Objekts aus. Das ist eine eng begrenzte Selektionshypothese.
6. In der [ACE-Konfiguration](../ace/config.tdl) bleiben die interne
   Kompositionsstelle und Merkmale der Genitivbindung beim Packen
   unberücksichtigt. Die vollständige Unifikation beim Entpacken prüft
   die Bedingungen. So müssen alternative Strukturen im Chart seltener
   getrennt verfolgt werden.

## Warum „Teilnehmen kann jeder“ ein Verb braucht

In der Korpuseingabe `hdt-s106825` hatte die frühere Grammatik
*Teilnehmen* in *Teil* und das nominalisierte *Nehmen* zerlegt. Sobald
die Analyse als Partikelverb Vorrang bekam, fehlte der absolute Gebrauch
mit einer aus dem Kontext erschlossenen Veranstaltung. Das
[IDS-Valenzwörterbuch, teilnehmen 1, Beleg 11](https://grammis.ids-mannheim.de/verbs/view/400947/1)
dokumentiert diesen Fall. Das Lexikon unterscheidet nun den absoluten
Rahmen und die Lesart mit *an* oder *bei*. Die Konversion greift auf
beide zu. Das Weglassen beliebiger Präpositionalobjekte folgt daraus
nicht.

## Reichweite und Grenzen

Die Regeln erfassen intransitive und einfach transitive Verben, Verben
mit einer ausgewählten PP sowie mehrere reflexive Rahmen. Produktives
*Sich-* und lexikalisch verlangtes *sich* werden unterschieden. Das
Verfahren deckt weder alle mehrstelligen Valenzmuster noch frei gebildete
mehrwortige Infinitivgruppen ab. Für konventionalisierte Bedeutungen wie
*Vermögen* oder *Können* bleiben eigene Einträge sinnvoll.

Sind mehrere Verbrahmen verfügbar, bleiben sie auch ohne ausgedrücktes
Objekt unterscheidbar. Bei *Nach dem Essen fragte er mich* ergeben
Mahlzeit, intransitives Essen und transitives Essen mit implizitem Objekt
je zwei Anbindungen von *nach*. Die sechs Analysen sind keine Behauptung
über sechs kommunikativ unterscheidbare Bedeutungen.

Die allgemeine Namenshypothese von ACE kann ungewöhnliche Großschreibungen
wie *Sichschlafen* weiterhin als Namen behandeln. Die Tests schließen
bei solchen Wörtern gezielt die ungerechtfertigte Verbableitung aus.

## Reproduktion

Die [2.569 Formen](../tests/infinitive-forms.txt) aus dem vorherigen
Arbeitsstand dienen ausschließlich den Tests. Der fehlerhafte Eintrag
*mitlieferen* wurde dort durch *mitliefern* ersetzt. Der frühere Generator
und die vorab erzeugten Nomen sind aus dem Grammatikbau entfernt.
Die [Inventarprüfung](../tests/infinitives.py) verlangt ein passendes
Verbereignis mit passendem Label und Textbereich. Weitere
[64 Kontraste](../tests/conversion.py) prüfen unter anderem die Rollen
in derselben Lesart, Genitivflexion und die Trennung von Komposita und
Partikelverben.

```sh
mkdir -p build
ace -g ace/config.parse.tdl -G build/gg.dat
python3 tests/regression.py --ace ace build/gg.dat
```

## Aufwand im Vergleich zur vorberechneten Liste

Für eine kleine Kontrollmessung wurde jede 26. Form der alphabetischen
Testliste ab der ersten Position in *Das … ist gut.* eingesetzt. ACE
lief mit `-n 1 -R` und dem bisherigen bzw. dem neuen Grammatikabbild.
Die Reihenfolge der vier Läufe war alt, neu, neu, alt. Pro Lauf verarbeitete
derselbe ACE-Prozess 99 Sätze. Alle vier Läufe fanden jeweils 99 Analysen
bei einer Obergrenze von einer Analyse pro Satz.

| Messwert | Vorberechnete Liste | Produktive Regel |
| --- | ---: | ---: |
| Größe des Abbilds in Byte | 871.002.072 | 871.508.232 |
| CPU-Zeit im Benutzermodus je Lauf in Sekunden | 2,378 und 2,354 | 2,410 und 2,361 |
| Median der ACE-Speicherangabe je Satz in KiB | 12.063 | 12.120 |

Damit liegen beide Varianten für diese kurzen Sätze bei rund 24 ms
Benutzer-CPU-Zeit pro Satz. Zwei Durchgänge bei gleichzeitigen weiteren
Tests erlauben keine belastbare Aussage über kleine Zeitunterschiede.
Die Messung umfasst weder den Start der Browser-App noch das Entpacken
aller Lesarten. Die Zahl der Quelltexteinträge allein sagt wenig über
den Platzbedarf im kompilierten Abbild aus.

## Vergleich auf 2.199 Korpuseingaben

Gegenüber der [Messung mit vorberechneter Liste](chart-repairs.tsv)
ändert sich bei identischen Texten und Limits nur ein Trefferstatus.
Mit strikter Großschreibung, strikter Interpunktion, 14 Sekunden und
je 900 MiB für Chart und Entpacken liefert ACE einschließlich Fragmenten
853 statt 854 Treffer. 1.149 Eingaben bleiben ohne Lesart, 142 haben
eine explizite lexikalische Lücke und 55 erreichen ein Ressourcenlimit.
Die Konversion verbessert die Struktur der Analysen, die beobachtete
Trefferquote steigt damit nicht.

Bei `hdt-s5994` ist nun auch die Argumentstruktur von *das Vertrauen
der Bankkunden auf die sichere Abwicklung* möglich. Die erste Lesart
des Gesamtsatzes erfordert laut ACE 1.012.858 KiB. Eine getrennte
Kontrolle mit 1.024 MiB und demselben Zeitlimit gelingt. Diese Kontrolle
zählt nicht zur Hauptmessung. Das Standardlimit bleibt unverändert.

Für den Vergleich wurde `scripts/compare_localization.py` wie bei der
[Chartdiagnose](grammar-localization.md) auf dem ursprünglichen
Diagnoseverzeichnis ausgeführt. Vergleichsschlüssel ist die Eingabe-ID,
verglichen wird jeweils die Spalte `after`. Der Status sagt nichts über
die Qualität jeder einzelnen Lesart aus.
