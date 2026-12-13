# Wieso konnte „schneller“ das Subjekt sein?

GG 1316 · 13. Dezember 2026 · Nicolai Kilian

## Zwei verschiedene Wortbildungen

In *Peter lief schneller.* lieferte ACE mit GG 1314 und dem Tag [gg-1315](https://github.com/Sprengmeister-dev/gg/tree/gg-1315) zwei Bäume. Der Unterschied liegt bereits in der Morphologie.

| Schritt | Adverbiale Analyse | Fehlanalyse |
|---|---|---|
| *schneller* | Komparativ des Adverbs *schnell* | starke Adjektivflexion im Positiv wie in *schneller Zug* |
| Projektion | Modifikation des Laufereignisses | stummes Nomen, danach stummer Artikel im Singular |
| *laufen* | intransitiv, Peter als Läufer | transitiv, Peter als vorangestelltes Objekt |
| MRS | *schnell* beschreibt das Ereignis, `comp_rel` modifiziert die Eigenschaft | *schnell* beschreibt einen ungenannten maskulinen Referenten, der Peter „läuft“ |

*Er lief schneller.* hatte nur die erste Analyse. Bei *Ihn lief schneller.* überlebte allein die zweite. *Den Marathon lief schneller.* zeigt, warum eine Einschränkung des Objekts allein zu kurz greift. *Peter liest schneller.* reproduziert die Fehldeutung ausserhalb von Bewegungsverben. Die Vergleichsgruppe mit *als* war an keinem der fraglichen Schritte beteiligt.

## Linguistische Grundlage

[§§ 57 und 58 des amtlichen Regelwerks](https://grammis.ids-mannheim.de/rechtschreibung/6194) unterscheiden nominalisierte Adjektive von kleingeschriebenen Adjektiven mit einem mitverstandenen Bezugsnomen. [IDS grammis zur Flexion](https://grammis.ids-mannheim.de/kontrastive-grammatik/3667) beschreibt den Erhalt der Flexionsmerkmale in der Ellipse. Die [Verteilung der Artikel](https://grammis.ids-mannheim.de/progr%40mm/5229) hängt unter anderem von Numerus und Zählbarkeit ab. *Ein Schneller*, *die schnelleren*, *Neues* und *roten [Wein]* brauchen daher unterschiedliche Möglichkeiten der Lizenzierung.

[Das IDS-Valenzwörterbuch zu *laufen*](https://grammis.ids-mannheim.de/verbs/view/400730/2) führt die Strecke auch als Akkusativgruppe. GG verwendet dafür einen transitiven Rahmen. Die Unterscheidung von Streckenangabe und Resultativ folgt der Analyse der unterschiedlichen Rollen. Vgl. [Müller, Complex Predicates](https://hpsg.hu-berlin.de/~stefan/Pub/complex.html.en) und die [Düsseldorfer Beschreibung der Resultativkonstruktion](https://framenet-constructicon.hhu.de/constructicon/construction?id=4918). Die folgenden Implementierungsentscheidungen sind Hypothesen dieses Forks.

## Grammatische Einschränkungen

1. [Das stumme Nomen](../rule-types.tdl) teilt sein Genus mit `--ADJ-N-GENDER`. Nur [der stumme Singularartikel](../schemata.tdl) überträgt dieses Signal auf `--BARE-SG-GENDER`. Die Variable bleibt bei sichtbarem Nomen, sichtbarem Artikel oder Plural unabhängig vom tatsächlichen Genus. Die Beschränkung erreicht über die Valenz auch vorangestellte Argumente.
2. [Lexikalische Typen](../le-types.tdl) wählen bei bestimmten Handlungs- und Wahrnehmungsrollen für die Kombination aus stummem Kopf und stummem Singularartikel nur die neutrale Form. So bleibt die selbständige Verwendung von *Neues* verfügbar. Bei *helfen* und *schreiben* gilt die Prüfung auch für den Empfänger. Die Hypothese ist enger als eine Regel für alle Subjekte. Ein erster Versuch auf der gesamten Klasse der unergativen Verben verlor *Grüner Tee hilft und schwarzer hilft auch* sowie *Grüner Tee hat Koffein und schwarzer hat Koffein*. Beide sind jetzt positive Tests. Die Typzuweisung erfolgt pro Lesart in [lexicon.tdl](../lexicon.tdl) und [GG.main.skip.tdl](../GG.main.skip.tdl).
3. Der Streckenrahmen von *laufen* verlangt einen möglichen Strecken- oder Leistungsbezug. Die [Ontologie](../ont.tdl) schliesst eindeutige Personen und Tiere aus. Reflexives *sich* bezeichnet ebenfalls keine Strecke. *Ihn* kann auf *den Marathon* verweisen und bleibt offen. Diese negative Auswahl modelliert keine vollständige Weltkenntnis.
4. In *Peter lief den Hund müde* verlangt der neue Eintrag einen Ergebniszustand. Die Objektanhebung teilt den Index des Hundes mit dem Subjekt der Adjektivphrase. Der zweite Parameter des Verbs verweist über eine eigene qeq-Bedingung auf das Prädikat *müde*. Die Eignung als Ergebnis steht auf der [Adjektivrelation](../mrsbasic.tdl). Ein Versuch mit einem gemeinsamen Kopfmerkmal blockierte *müde und hungrig*. Die Koordination ist jetzt in beiden Reihenfolgen abgesichert.
5. Im Korpus wurde *Sturm* in *Die Bauern laufen Sturm* zuvor als Personenname verwendet. Ein eigener Eintrag selektiert nun den getrennt geschriebenen, grossgeschriebenen Bestandteil der Wendung. *Der Sturm kommt* und der Eigenname in *Sturm schläft* bleiben möglich.
6. Der Eintrag für adverbiales *laut* fehlte. Dadurch hatte *Peter las lauter* zuvor nur die fehlerhafte nominale Analyse. Der neue Eintrag verwendet die bestehende Komparativmorphologie.

## Messung

Die [182 Regressionseingaben](../tests/nominal_support.py) enthalten eine systematische Kombination von 16 Verbformen mit sieben Formen auf *-er*. ACE wurde ohne Wortartschätzung mit strenger Orthografie und Interpunktion ausgeführt. Die Matrix prüft Ableitungen und schliesst auch semantisch ungewöhnliche Kombinationen ein.

| 112 Eingaben | GG 1315 | Mit Änderung |
|---|---:|---:|
| Mit mindestens einem Baum | 112 | 112 |
| Mit Komparativrelation | 96 | 112 |
| Bäume mit stummem Nomen | 154 | 0 |
| Bäume insgesamt | 280 | 144 |

Bei den 1 599 [GSD- und HDT-Eingaben](compounds.md) blieben im Direktlauf dieselben 435 Eingaben analysierbar. In beiden Läufen gab es 782 weitere Fehlschläge trotz lexikalischer Abdeckung, 370 lexikalische Lücken und 12 Speicherabbrüche. Das prüft die Abdeckung pro Satz, nicht die Identität aller Lesarten. Die Daten wurden auch zur Entwicklung verwendet.

## Grenzen

Die Auswahl einzelner Verblesarten ist bewusst begrenzt. Genus ist kein allgemeiner Test auf Zählbarkeit. Bei Metonymie und kontextuell erschlossenen Stoffnamen kann die Rollenbeschränkung weiterhin zu streng sein. Andere Verben können vergleichbare Fehlanalysen erlauben. Für Resultative sind zunächst zwölf prädikative Adjektive markiert. Es gibt keine automatische Auflösung über Satzgrenzen. Auch im Explorer wird in *Er trinkt roten und sie trinkt weissen* kein bestimmtes Getränk ergänzt. Die Anzeige verbindet die Adjektive über gemeinsamen Referenten und gemeinsames Label mit dem jeweiligen unbesetzten Nominalkopf.
