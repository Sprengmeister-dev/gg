# Wer oder was ist in welchem Zustand?

Arbeitsstand nach GG 1322, 15. Dezember 2026. Vergleich mit [Patch 23](garten.md), Umsetzung als Patch 24. Die Änderungen betreffen die typisierte Grammatik. ACE gruppiert und sortiert wie bisher. Zeichensetzung, Gross- und Kleinschreibung und die Wurzelauswahl bleiben unverändert.

> Der Mann, der gestern mit seiner Frau in die Stadt gefahren ist, hat mir erzählt, dass er dort einen alten Freund getroffen hat.

In der naheliegenden Lesart ist *gestern* die Zeit der Fahrt, *dort* der Ort des Treffens. Das Pronomen *er* bezeichnet denjenigen, der den Freund trifft. Ob *er* auf den Mann verweist, lässt die Grammatik offen.

## Drei Diagnosen

**Ereignis oder Eigenschaft eines Teilnehmers?** In *Er trinkt den Kaffee kalt* kann der Kaffee kalt sein. In *Er trinkt den Kaffee dort* gibt *dort* den Ort des Trinkens an. Dass *dort* wie *kalt* zusammen mit einer Kopula vorkommt, reicht für eine zusätzliche freie Prädikation nicht aus. [Müller (2008)](https://hpsg.hu-berlin.de/~stefan/Pub/depiktiv-2006.html) analysiert die Beziehung zwischen einem Depiktiv und seinem Bezugsausdruck im Rahmen der HPSG. Der Bezugsausdruck kann je nach Konstruktion Subjekt oder Objekt sein.

Die lexikalische Regel für freie adjektivische Sekundärprädikation fordert einen referenziellen potentiellen Träger. Damit entfällt die expletive Variante aus *Es ist kalt* beim Kaffeetrinken. Der Typ `setting-pred-le` lässt Kopulakomplemente zu und schliesst nur die Umwandlung zum freien Depiktiv aus. Zehn zeitliche und elf örtliche Einträge gehören zu dieser Klasse. Ihre eigenständigen Adverblesarten bleiben erhalten. Für Adjektive mit weiteren Bedeutungsmöglichkeiten wie *gerade* ist die blosse Existenz eines Adverbeintrags kein Ausschlusskriterium.

**Wer trägt den Zustand?** Bei *Er ist verletzt im Garten* ist der Verletzte in der integrierten Lesart das Subjekt. Nominale und präpositionale Kopulasätze teilen in `depictive-copula-lex` den Subjektindex mit dem Träger des zusätzlichen Partizips. Die Forderung gelangt über das vorhandene Merkmal `--SEC-HOST` an die partizipiale Regel. Die Übereinstimmung ist an der Argumentidentität in der MRS überprüfbar. Beim Vollverb *haben* kann dagegen das Objekt den Zustand tragen, etwa das Fenster in *Er hat das Fenster geöffnet*. Siehe auch die [Analyse des Objektzustands](participles.md).

**Liefert das Partizip einen selbständigen Zustand?** Bewegungsart und Zustandswechsel sind zu unterscheiden. Die gemeinsame Klasse `motion-activity-lex` erfasst Bewegungsaktivitäten über fünf Valenztypen hinweg. Ein einfaches Tätigkeitspartizip liefert in dieser Analyse keine weitere Zustandseigenschaft für eine Kopula mit bereits besetzter Prädikatsstelle. So entfällt beispielsweise die Zerlegung in *er ist mit seiner Frau* und zusätzliches *gefahren*. Der Typ beschränkt weder Perfekthilfsverben noch das reguläre Zustandspassiv. `--COP-REQ` und `--COP-OK` prüfen die Verträglichkeit nur an der betreffenden Kopula. Eine frühere Fassung über das Merkmal für Objektzustände hätte die resultative Deutung von *Ich will das Auto in die Garage gefahren haben* verloren. Der Test verlangt nun beide Deutungen.

Für die Klasse `contact-transitive-le` gilt eine zweite, unabhängige Hypothese. Ein sozialer Kontakt allein begründet bei einer Person oder Institution als Gegenüber keinen integrierten Objektzustand beim Vollverb *haben*. Der gemeinsame semantische Obertyp `inst_human_poly` von Personen und Institutionen trägt dazu `--CONTACT-RESULT -`. Ausschlaggebend ist die Kombination aus Verbklasse, semantischer Sorte des Objekts und der vom Hauptverb geforderten Zustandslesart. Bei *Er hat einen Freund getroffen* bleibt das Perfekt. Bei *eine Entscheidung treffen* oder *ein Ziel treffen* bleibt die Möglichkeit eines Resultats offen. Auch *Er hat einen Freund verletzt* hat ein menschliches Objekt, das Partizip bezeichnet aber einen möglichen Zustand dieses Menschen.

Die [Lesarten von *treffen* in E-VALBU](https://grammis.ids-mannheim.de/verbvalenz/400954) zeigen, weshalb die Wortform allein keine geeignete Grundlage ist. [Gehrke zu passivischen Zuständen](https://academic.oup.com/book/12032/chapter-abstract/161336618) behandelt die Abgrenzung von Ereignis und resultierendem Zustand. Die hier eingesetzten Merkmale, die Klassenzuweisungen und ihre Reichweite sind eigene, empirisch überprüfbare Annahmen.

## Was die fünf Gruppen bedeuten

| Rolle des Mannes | Anbindung von *in die Stadt* | Bäume |
| --- | --- | ---: |
| Er fährt selbst | Ziel der Fahrt | 8 |
| Er wird gefahren, Zustandspassiv | Ziel der Fahrt | 4 |
| Er wird gefahren, Zustandspassiv | regierte Zielergänzung | 1 |
| Er fährt selbst | Attribut zu *Frau* | 6 |
| Er wird gefahren, Zustandspassiv | Attribut zu *Frau* | 3 |

Die erste Gruppe trägt die erwarteten Rollen. Die letzten beiden Anbindungen sind im Beispiel semantisch schwach. Das Ziel einer Reise kann aber tatsächlich ein Nomen modifizieren, etwa in *die Fahrt in die Stadt*. Die vorliegende Änderung lässt diese unabhängige Frage offen. Eine Analyse des Passivs erfordert ebenfalls eigene Kriterien.

## Warum scheiterte das Perfekt?

*Er wurde verletzt Weltmeister* und *… dass er verletzt Weltmeister geworden ist* funktionierten bereits. Bei *Er ist verletzt Weltmeister geworden* stand die Nominalgruppe zwischen Depiktiv und Partizip. Derselbe Ausfall betraf *Er hat gestern den Mann gesehen*.

In der GG verbindet `eps-vcomp-0` den Verbalkomplex mit dem vorangestellten finiten Verb. Die alte Bedingung an `_V1-HD.PRD` erkannte diesen Komplex auch dann noch, wenn sich ein Komplement bereits mit der Projektion verbunden hatte. Sie verlangte in beiden Fällen eine tiefere Anbindung. In einem Baum mit zusammenhängenden Konstituenten konnte der Modifikator das dazwischenliegende Komplement nicht überspringen.

Die neue Bedingung `--CLUSTER-ADJ` übernimmt an diesem Übergang das Signal `--VERBAL-PRD`. Damit blockiert sie die doppelte Anbindung unmittelbar am angehobenen Verb. Eine pauschale Sperre an diesem Übergang verlor im Regressionstest unter anderem *Heute ist der Mann extrem müde*. Bei einer angehobenen Adjektivphrase bleibt die Anbindung einer vorangestellten Zeitangabe deshalb offen. Subjektextraktion und weitere Modifikation bewahren den Wert. Die Verbindung mit einem Komplement eröffnet eine neue Position. Die separate Beschränkung an der Adjektivprojektion bleibt bestehen. Das deckt temporale und sekundäre Prädikate unabhängig von der Wortform ab. Die neue Position kann auch zusätzliche Analysen zulassen. Bei *Die Frau hat das Haus in Berlin gekauft* entstehen zwei weitere Strukturen, in denen die Grammatik unter anderem *in* als Adjektiv verwenden kann. Die untersuchte Regel entscheidet nicht über dessen lexikalische Plausibilität.

Die Unterscheidung [*worden* und *geworden* beim IDS](https://grammis.ids-mannheim.de/progr%40mm/5216) folgt der Verbverwendung. Beide Kopulaeinträge von *werden* haben `AUX −`. Damit kann die vorhandene Hilfsverbflexion *worden* weiterhin bei *Er ist verletzt worden* auftreten. *Er ist Lehrer worden* und *Er ist müde worden* scheitern.

### Artikellose Prädikatsnomen

Die erste erfolgreiche Analyse von *Er ist verletzt Weltmeister geworden* hatte *Weltmeister* im Plural. Die Form war mit dem Plural identisch und die GG gestattete bei gewöhnlichen zählbaren Nomen nur im Plural einen leeren Artikel. *Er ist Arzt geworden* scheiterte deshalb vollständig.

Die [Prädikativfunktion](https://grammis.ids-mannheim.de/sgt/2281) wird lexikalisch und syntaktisch eingegrenzt. 48 Einträge zu Berufen, Ämtern, Verwandtschaftsrollen und Titeln erben von `role-noun-le`. Bei einem leeren Singularartikel verlangt dieser Typ den lexikalischen Nominativ des Prädikativkomplements. Die Projektion ist keine unabhängige Fragmentwurzel. Die beiden leeren Artikel liefern bei Rollen ein Numerusmerkmal, das mit der Person-Numerus-Spezifikation des Subjekts vereinbar sein muss. So bleiben erste und zweite Person möglich. Explizite Artikel lösen diese Bedingung nicht aus. Auch *Lehrer schlafen* und *Er hat Lehrer gesehen* behalten ihren normalen Plural.

Die Liste der Rollen ist erweiterbar und unvollständig. Seltene kollektive Titel und metonymische Rollen können andere Numerusverhältnisse haben. Die Implementierung garantiert keine vollständige Analyse der deutschen Kopulakongruenz. Der generische Eigennamenmechanismus kann weiterhin andere, unplausible Lesarten anbieten.

Die [48 zusätzlichen Tests](../tests/predicate_roles.py) verlangen beim Ausgangsbeispiel eine einzige Analyse, Singular und einen gemeinsamen Index von Kopulasubjekt und Verletztem. Sie prüfen auch andere Tempora, Verbletztstellung, Objektstellung, reguläre Plurale und unerlaubte artikellose Argumente.

## Was zeigt der Austausch einzelner Wörter?

Die [175 Regressionseingaben](../tests/secondary.py) kreuzen unter anderem sechs Kontaktverben und fünf Verben mit möglicher Zustandsänderung mit denselben drei Objekten und zwei Verbstellungen. Die 66 Kombinationen prüfen, ob sich mit dem Verb die Zustandslesart ändert. Das Objekt allein entscheidet nicht.

| Kontrast | Erwartung |
| --- | --- |
| *Er hat seinen Freund besucht.* und *Er hat seinen Freund verletzt.* | Beim Besuch genügt das Perfekt. Die Verletzung kann ausserdem als Zustand des Freundes verstanden werden. |
| *Er spielt nebenan.* und *Er ist nebenan.* | Ortsangabe und Kopulaprädikat bleiben verwendbar. |
| *Er ist mit seiner Frau geschlendert.* und *Er ist mit seiner Frau angekommen.* | Das Schlendern beschreibt eine Tätigkeit. Für die Ankunft bleibt die Möglichkeit eines Endzustands offen. |
| *Er hat den Arzt getroffen.* und *Er hat das Ziel getroffen.* | Die GG klassifiziert *Arzt* als Person oder Institution. Ein physisches Ziel hat eine andere Sorte. |

*Ich glaube, dass sie die Frau getroffen hat* erlaubt zudem eine andere Argumentreihenfolge. In der Lesart mit *die Frau* als Subjekt kann *sie* das Objekt sein. Die Prüfung folgt daher dem tatsächlichen Objektindex der jeweiligen Analyse. Bei umgekehrter Zuordnung kann die Sorte des Pronomens offenbleiben.

## Reichweite

Das Lexikon klassifiziert Verbbedeutungen. Die Regeln greifen unabhängig von Wortfolge, konkreten Namen, Satzlänge oder Position eines Knotens im Baum. Neue Einträge erben die Bedingungen über ihren Typ. Die Zuordnung erfolgt redaktionell. So wäre es zu weitgehend, sämtliche Verben der vorhandenen Bewegungssorte zu sperren, darunter Verben mit einem Endzustand.

Die Klasse enthält bislang sechs transitive Einträge für *treffen, besuchen, begleiten, begrüssen, konsultieren* und *bewundern*. Die Klasse der Bewegungsaktivitäten erfasst 13 Einträge. Bei unbekannter semantischer Sorte bleibt die Verträglichkeit offen, zum Beispiel beim Pronomen *ihn*. Die semantische Sorte des Gegenübers unterscheidet eine Begegnung nicht zuverlässig von einem körperlichen oder emotionalen Treffer. Für spezielle Kontexte kann daher eine seltene resultative Deutung fehlen. Das Perfekt sowie *Der Mann ist schwer getroffen* bleiben zugänglich. Bei freien Depiktiven ausserhalb der behandelten Kopulakonstruktionen kann die Bindung weiterhin unterspezifiziert sein, etwa bei *Sie fand ihn verletzt*. Die Tests sichern dort die Konstruktion, ohne einen bestimmten Bezug zu erzwingen.

## Gegenproben und Messverfahren

Beim Testen erwies sich die erste Verankerung an einzelnen Einträgen für *sein* als zu eng. *Er wurde in die Stadt gefahren* liess die gleiche Kombination mit nominalem *werden* zu. Der gemeinsame Typ `depictive-copula-lex` wird deshalb von den Typen für die nominale Kopula und für *sein* mit prädikativer PP geerbt. So gilt die Kontrolle auch für deren Flexionsformen. *Er wurde in die Stadt gefahren* hat jetzt zwei statt sechs Bäume, beide mit Passivhilfsverb. *Er wurde verletzt Weltmeister* behält sein kontrolliertes Partizip. *Das ist in* behält das Adjektiv.

[Die Tabelle](secondary.tsv) enthält die Einzelmessungen. Die ersten 367 Eingaben umfassen gezielte Kontraste, systematische Ersetzungen und die bisherige Stichprobe zur Anbindung von Präpositionalgruppen. Weitere Eingaben prüfen die Übertragung auf andere Kombinationen von Subjekten, Objekten und Verben. Die Stichprobe ist auf schwierige Fälle zugeschnitten. Ihre Summen schätzen keine Häufigkeiten im Deutschen.

Verglichen werden der Stand nach Patch 23 und derselbe Parser mit Patch 24. Der Vergleich zählt für jeden Satz alle Ableitungen und alle kanonisierten MRS mit Textspannen. Die Spalten `mrs_removed` und `mrs_added` zählen die beiden Mengendifferenzen separat. Wenn die neue Analyse einen bisher freien Patienten mit dem Subjekt identifiziert, verschwindet eine Struktur und eine andere kommt hinzu. Eine entfernte Struktur ist somit nicht automatisch eine ungrammatische Lesart. Für die Kontrolle der Rollen siehe [die ausführbaren Tests](../tests/secondary.py).

Die Sätze lassen sich nach dem Kompilieren aus dem GG-Verzeichnis erneut auswerten. Für die Zählung der MRS wird das Modul `mrs_groups` aus dem Explorer benötigt.

```sh
python3 tests/regression.py --ace ../ace-fork/build/ace ../ace-fork/build/gg.dat
```

## Messergebnisse

Beim Eingangssatz sinkt die Zahl der Bäume von 248 auf 22, die der MRS-Gruppen von 112 auf fünf. Die Gruppierung im Explorer blieb unverändert.

| Gezielte Stichprobe mit 507 Eingaben | Patch 23 | Patch 24 |
| --- | ---: | ---: |
| Eingaben mit mindestens einer Analyse | 464 | 489 |
| Bäume | 1.919 | 1.305 |
| MRS-Gruppen, pro Eingabe gezählt und summiert | 1.531 | 1.091 |

29 Eingaben gewinnen erstmals eine Analyse, darunter *Er ist verletzt Weltmeister geworden*. Die vier Ausfälle sind *Er ist Weltmeister / Lehrer / krank / müde worden*. Bei der Kopula verlangt die Grammatik hier *geworden*. Im Kontrollsatz *Der Brief ist von der Frau von Berlin nach Hamburg geschickt worden* entfallen alle 68 Bäume mit einer Kopula für *worden*. Alle 33 Bäume mit dem Passivhilfsverb bleiben erhalten. Insgesamt entfallen 548 MRS, 108 kommen hinzu. Die [Tests für Rollen und Wortstellung](../tests/predicate_roles.py) prüfen unter anderem, dass der Verletzte und der spätere Weltmeister denselben Referenten haben.

Im separaten Abdeckungstest mit 1.599 Eingaben wechselt kein Satz die Ergebnisklasse. 430 erhalten eine Analyse, 800 bleiben ohne Analyse, 369 scheitern bereits im Lexikon. Dieser Test misst nur die Abdeckung. Ob bei einem weiterhin analysierbaren Satz jede legitime Deutung erhalten ist, lässt sich daraus nicht ableiten.

ACE prüft die temporären Merkmale `--ROLE`, `--ROLE-PN` und `--CLUSTER-ADJ` bei der vollständigen Unifikation während des Entpackens. Die Einträge im `parsing-packing-restrictor` ermöglichen es, ansonsten gleiche Kanten im Chart zusammenzufassen und den Speicherbedarf bei langen Eingaben zu begrenzen.
