# GG 1328 · Artikelloser Singular im Deutschen

## Befund und Grenzen der Diagnose

In [den drei Stichproben zu GG 1327](lexical-residual.md) blieben 1.310
von 2.199 Eingaben ohne Analyse, obwohl ACE keine lexikalische Lücke oder
Ressourcengrenze meldete. Davon stammen 999 aus der Entwicklung, 167 aus
der ersten Kontrolle und 144 aus der zweiten Kontrolle. Die Texte stammen
aus UD German GSD und HDT. Die beiden Kontrollmengen sind nach dieser
Fehleranalyse keine unabhängigen Testdaten für zukünftige Arbeiten.

Eine isolierte Versuchsgrammatik ersetzte in `empty-det-sg` die Bedingung
`DROP-DET +` durch `*top*`. Bei gleicher Eingabe lieferten 102, 19 und 19
Sätze erstmals eine Analyse (ACE, eine Lesart, 6 s, 750 MiB je Grenze).
96 dieser 140 Texte haben laut UD ein finites Verb oder einen Imperativ
und enden auf Punkt, Frage- oder Ausrufezeichen. Das ist keine Prüfung
der Satzvollständigkeit. Dieselbe Freigabe akzeptierte auch „Mann schläft“,
„Ich sehe Hund“ und „Kind liest Buch“. Die 140 sind daher ein diagnostisches
Signal und keine Prognose für den erreichbaren Zugewinn.

Weitere explorative Eingriffe in die Texte mit der unveränderten GG
(5 s, 650 MiB) ergaben folgende Treffer. Es wurden jeweils alle
passenden, im Ausgangstext lokalisierbaren Token einer Kategorie
zusammen verändert. Diese Sondierungen verändern zum Teil Valenz,
Kongruenz, Bedeutung oder Orthografie. Die Mengen überlappen sich.

| Probe | Varianten | mit Analyse |
|---|---:|---:|
| Eigennamen durch Peter oder Peters ersetzen | 655 | 66 |
| Gemeinnamen durch Mann, Frau oder Kind mit Flexion ersetzen | 1.244 | 53 |
| Bestimmten Artikel vor ausgewählten bloßen Singularen ergänzen | 327 | 57 |
| Vollverben je nach Objekt durch sehen oder schlafen ersetzen | 1.022 | 24 |
| Anführungszeichen und runde Klammern entfernen | 206 | 17 |
| Schlusspunkt einsetzen oder Schlusszeichen ersetzen | 156 | 12 |
| Leerraum vor Interpunktion entfernen | 610 | 0 |

Diese Proben belegen keine Rangfolge unabhängiger Fehlerursachen.
Eigennamen und die jeweils erforderliche Lesart bekannter Nomen sind
die nächsten Kandidaten für isolierte Untersuchungen.

## Grammatische Analyse

**Nicht individuierende Lesarten.** Bei „Sie braucht Klarheit“ bezeichnet
das Objekt eine Eigenschaft, bei „Er machte mir Hoffnung“ einen Zustand.
Mit einem Artikel oder im Plural kann dasselbe Lemma individuierend
gebraucht werden. Die Verwendungen von *Hoffnung* sind etwa bei
[Christine Möhrs, Kapitel 8.2](https://ids-pub.bsz-bw.de/files/5854/Moehrs_Druckversion_Final_Hardcover-2.pdf#page=109)
dokumentiert. Für 29 einzeln ausgewählte Einträge, darunter auch das
Kollektiv *Kundschaft* und die Ereignisbezeichnung *Hochwasser*, setzt
die GG das schon vorhandene nominale Merkmal `--SUBJOPT +`. Es lizenziert
über `SPR.FIRST.LOC.CAT.DROP-DET` den leeren Determinierer. Der Kopf
behält seine Flexion und sein Prädikat. Der Quantor `udef_q_rel` bindet
denselben Index. Die Auswahl ist eine lexikografische Hypothese. Die
GG trennt hier nicht alle begrifflichen Varianten durch verschiedene
MRS-Prädikate. Weder das semantische Merkmal „abstrakt“ allein noch
eine Wortendung genügt als Kriterium.

**Rollenprädikation.** Für Kunde, Kundin, Gast, Mitglied und Ausgangspunkt
verwenden wir die bestehende Beschränkung auf prädikativen Nominativ.
Die Übertragung auf den relationalen *Ausgangspunkt* ist eine eigene
Analyse. „Er ist Kunde“ erlaubt keine entsprechende artikellose
Objekt-NP in „Er sieht Kunde“. Mit Artikel ist „Er sieht den Kunden“
weiter möglich. Das entspricht der Unterscheidung von Rollenprädikation
und Klassifikation bei [Ljudmila Geist, Modifying role nouns, Beispiele
1–4](https://frames.phil.uni-duesseldorf.de/wp-content/uploads/2019/04/mocp-geist.pdf).

Bei schwacher Flexion unterscheiden sich *Kunde* (Nominativ Singular)
und *Kunden* (übrige Singularformen, alle Pluralformen). Die Auswahl
erfolgt am Flexionsparadigma über die bereits vorhandenen Typen
`n-s-m` und `gda-n-m+c-p-m`. Nur das erste Teilparadigma erhält die
neue Lizenz. Der zweite Stamm behält die Beschränkungen des bisherigen
Zählnomens. Damit erreicht die Grammatik auch bei Komposita wie
*Bankkunden* die Fallunterscheidung schon vor dem Aufbau der NP.
Im Versuch mit einer Freigabe des ganzen Paradigmas überschritt
hdt-s5994 das Speicherlimit. Nach der Aufteilung ist der Satz unter
denselben Bedingungen wieder analysierbar. Die ältere Mehrdeutigkeit
im Plural, einschließlich der Lesart *Kunde* im Sinn von Nachricht,
bleibt bestehen. Auch „Er ist Kunden“ wird bereits von GG 1327
akzeptiert. Die weitergehende Kongruenz von Identitätssätzen bleibt offen.

**Adjektivische Modifikation.** Geist unterscheidet unter anderem
Dauerangaben von Bewertungen. Die GG markiert neun evaluative
Attributlexeme (u. a. *gut*, *schlecht*, *hervorragend*) als
`evaluative-att-le`. Deren MOD-Ziel verlangt `--ROLE-MOD −`.
Nur Rollenlexeme identifizieren dieses Merkmal mit `--ROLE-BARE`,
und nur der leere Singularartikel verlangt dort +. Darum vertragen
sich *langjähriger Lehrer*, *ein guter Lehrer*, *gute Lehrer* und
*gute Beratung* mit der Analyse. Das Urteil zu *guter Lehrer* ohne
Artikel gilt für die neutrale prädikative Verwendung. Register und
kontrastive Kontexte werden nicht modelliert. Ein formal gleiches
Adverb kann weiterhin den Satz modifizieren. Beispielsweise bleibt
bei *schlechter* eine Komparativanalyse als Adverb verfügbar.
Die explizite irreguläre Form *besser* in der ACE-Tabelle blockiert
die reguläre Komparativbildung *guter*. Die positive Adjektivflexion
bleibt erhalten.

**Präposition und Nomen.** [Tibor Kiss (2011)](https://doi.org/10.1515/9783110262339.251)
untersucht die Bedingungen des Artikelwegfalls besonders für *ohne*
und *unter*. Wir übernehmen den Grundgedanken, die Kombination zu
lizenzieren. Die Analyse von *vor Gericht* und *über Funk* ist eine
eigene, engere Implementierungsentscheidung. Beide werden als
Mehrwortlexeme mit einem Ereignismodifikator analysiert. Für die
prädikative Verwendung von *vor Gericht* gibt es zusätzlich den
bereits für Ortsprädikate verwendeten Typ `setting-pred-le`.
Die institutionelle und die mediale Bedeutung erhalten eigene
Prädikate. Das reguläre *vor dem Gericht* bleibt kompositionell.
Eine produktive Theorie aller Präposition-Nomen-Kombinationen oder
interner Erweiterungen ist damit noch nicht implementiert.

## Reproduktion

Die [Regressionstests](../tests/bare_singular.py) laufen über
`python3 tests/regression.py --ace /pfad/zu/ace /pfad/zu/gg.dat`.
Sie prüfen die Bindung der nominalen Indizes, Argumentrollen,
Lesartenzahlen bei ausgewählten Minimalpaaren, determinierten
Singular, Plural, schwache Flexion, Komposita und Negativkontrollen.
Für die Korpusmessung gelten die Optionen und Stichproben aus
[GG 1327](lexical-residual.md). Die Diagnosegrammatik wird dabei
nicht verwendet.

## Ergebnis im Vergleich zu GG 1327

| Stichprobe | Umfang | GG 1327 | GG 1328 | davon neu nach vorheriger Nullanalyse |
|---|---:|---:|---:|---:|
| Entwicklung | 1.599 | 538 | 550 | 11 |
| Erste Kontrolle | 300 | 72 | 74 | 2 |
| Zweite Kontrolle einschließlich zweier Wiederholungen | 300 | 98 | 101 | 3 |
| Insgesamt | 2.199 | 708 | 725 | 16 |

Die [17 Statuswechsel](bare-singular.tsv) enthalten 16 bisherige
Nullanalysen und einen Ressourcenfall (dev-s198). Dieser war mit
mehr Speicher bereits zuvor analysierbar. Kein bisher analysierter
Text verliert sämtliche Analysen. 14 der 16 neuen Treffer gelingen
auch mit den Startsymbolen des Explorers für ganze Sätze
(`utterance-v-scnd utterance-turn-seq utterance-coord`). Die beiden
übrigen sind eine Aufzählung und eine Überschrift. Die Messung
erfasst die Existenz einer Analyse. Sie prüft weder die Korrektheit
jeder einzelnen Lesart noch die Erhaltung aller alten Lesarten.
