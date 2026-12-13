# Koordination und Subjektlücken nach Höhle

GG 1318, 13. Dezember 2026. Die Nummern beziehen sich auf Tilman N. Höhles Manuskript [Subjektlücken in Koordinationen (1983)](https://www.ling.uni-potsdam.de/~thiersch/Hoehle83.pdf#page=3). Die Urteile im Manuskript motivieren die Kontraste. Die konkreten TDL-Typen und die MRS-Repräsentation sind Vorschläge dieses Forks.

## Woran erkennt man die Lücke?

Im Beispiel (2b) *Ich glaube, daß Karl den Kater füttert und Heinz den Hund.* stehen rechts zwei ausgedrückte Satzglieder. Das fehlende Verb lässt sich aus dem ersten Teil erschliessen. Das ist Gapping. In *Heute liest er das Buch und schläft* stehen dagegen beide Verben im Satz. Das zweite braucht das Subjekt des ersten. Diesen Unterschied bewahrt die Grammatik auch dann, wenn die Oberfläche beide Beziehungen gestrichelt oder farbig hervorhebt.

Die Unterstriche in der Literatur zeigen die Position der Lücke. In den Parser gibt man nur die ausgesprochenen Wörter ein. Die Voreinstellungen verlangen einen grossen Satzanfang und einen Satzabschluss. Die bestehende Orthographieregel erkennt auch die ältere Schreibung *daß*.

## Realisierung in GG

Die [Typen](../coord-ellipsis-types.tdl) erweitern die [Analyse der Version 1317](coord-ellipsis.md). Die [Regelinstanzen](../coord-ellipsis.tdl) bauen binär und lokal Merkmalsstrukturen auf. Die Valenz kommt vom flektierten Lexem. Es gibt keinen frei einsetzbaren leeren Verbeintrag.

| Kontrast bei Höhle | Umsetzung und prüfbare Vorhersage |
| --- | --- |
| (2) Gapping und (3) gemeinsame rechte Peripherie | Bei Verbendstellung unterscheiden sich `gapping-final` und `sharing-final` durch die Position der einzigen Verbform. Nur beim gemeinsamen Schlussverb fordert die Regel Personen- und Numerusverträglichkeit mit beiden Subjekten. |
| Objekt im Vorfeld | `coord-fronted-gap` lizenziert die parallele Folge Objekt–Verb–Subjekt und Objekt–Subjekt. Ein Formhinweis auf den Kasus schränkt die inverse Lesart ein. |
| (7) Ein gemeinsames Thema und Schlussverb | `coord-shared-theme` teilt ARG2. Die Subjekte und Empfänger gehören zu verschiedenen Ereignissen. |
| (8) Ein Subjekt und zwei Objektpaare | `gapping-three-final` teilt ARG1. Jedes Paar hat ein eigenes Thema und einen eigenen Empfänger. Für V2 mit zwei verschiedenen Subjekten gibt es zusätzlich `gapping-transfer`. |
| (9a–c) Gespaltene Konjunkte | Die getrennten Subjekte teilen den Objektindex, die getrennten Objekte den Subjektindex. Ein dazwischenstehendes Partizip grenzt den zweiten Typ von gewöhnlicher NP-Koordination ab. Bei zwei getrennten Verbgruppen bleiben beide Partizipien eigenständige Prädikate. |
| [Doppelkonjunktionen (13–15)](https://www.ling.uni-potsdam.de/~thiersch/Hoehle83.pdf#page=6) | `--PAIRING` verknüpft die beiden Teile von *weder … noch* oder *sowohl … als auch*. Der rechte Teil dieser Regel enthält nur ein Subjekt. Ein zusätzliches Objekt würde das von Höhle ausgeschlossene Gapping erzeugen. |

Bei (2b) trägt die Konjunktion die beiden Ereignisindizes und die zugehörigen Handles. Der eingebettete Inhalt ist das Ganze. Die beiden Prädikate haben dieselbe lexikalische Relation und eigene Argumente. Der zweite Anker ist `<-1:-1>`. Die grafische VP mit ∅ ist eine Lesehilfe. Der vollständige Baum und die Merkmalsansicht bleiben an die ACE-Ableitung gebunden.

## Subjektlücken

[Höhle, Abschnitt 3](https://www.ling.uni-potsdam.de/~thiersch/Hoehle83.pdf#page=12) untersucht Fälle, in denen das Subjekt im ersten Teil hinter dem finiten Verb steht. [Crysmann (2022)](https://hpsg-proceedings.org/index.php/hpsg/article/view/381) diskutiert die Selektion durch die Konjunktion und die Asymmetrie der Konjunkte. Die vorliegende Implementierung behält die LOR/LEE-Architektur der GG bei. Sie übernimmt damit nur einen Teil der Motivation des neueren lexikalischen Vorschlags.

* `sgf-common` identifiziert den linken Subjektindex mit der einen offenen Subjektabhängigkeit rechts. Kongruenz, Satzmodus und lokale Reflexivbindung begrenzen die Kombination. So unterscheiden sich *Heute sehe ich ihn und liebe mich* und die Variante mit *sich*.
* In der [Variante mit Stellungswechsel](../sgf-schemata.tdl) steht das erste Verb am Ende, das zweite am Anfang. Die Regel beschränkt sich auf *wenn* und *als*, auf *und* und auf belegtes Material nach dem zweiten Verb. Die letzte Bedingung vermeidet eine zusätzliche Analyse bei einer Folge wie *wenn er lacht und weint*. Vgl. [Crysmanns Beispiel (4)](https://hpsg2022.github.io/abstracts/Crysmann.pdf#page=1).
* Die Korrektur mit *sondern* setzt in dieser Konstruktion Komma und vorausgehende Negation voraus. Die Regeln unterscheiden auch die Stellung von *aber* vor einer Gapping-Gruppe und nach dem zweiten finiten Verb bei Subjektlücke.
* Das Partikelverb *anzeigen* hat den Stamm *zeig* und die getrennt selektierte Partikel *an*. Das erlaubt (40a) mit beiden Verben und der Partikel am Satzende.

## Prüfumfang und Grenzen

Die [136 Eingaben](../tests/hoehle.py) enthalten 14 Verben in je zwei Positionen und 56 Gegenproben mit vertauschtem Kasus. Der Test prüft unter anderem die beiden Subjekt-Objekt-Zuordnungen in (2b), die Ereignisverknüpfung, die Stellung der sichtbaren Prädikate und die geteilten Argumente. Für das Beispiel mit *glaube* unterscheiden sich die zwei Ableitungen in der Anbindung des Komplements über `h-comp` bzw. `h-comp-extraposed`. Die MRS bleibt gleich.

In GG 1318 erfassen die Regeln binäre Muster. Die [Folgeuntersuchung](coord-series.md) dokumentiert die Erweiterungen für Reihen, (3a,b) und das gemeinsame Subjekt von *kommt* und *hat*. In dieser Version fehlen längere Ellipsenreihen, freie Kombinationen von Teilung innerhalb einer NP mit einer abgetrennten Partikel wie in (3a), weitere Stellungsvarianten und die vollständige Skopusanalyse. Bei W-Objekten schliesst die aktuelle Beschränkung eine ganz leere Fortsetzung nach dem rechten Verb aus. Sie kann den passenden anaphorischen Bezug eines ausgedrückten Pronomens noch nicht erzwingen. Die Kasushinweise sind konservativ und können bei formgleichen Kasus zulässige Umstellungen verfehlen. Unabhängige GG-Regeln können weiterhin andere Ableitungen liefern. So wird bei *weil* die neue Mischregel ausgeschlossen, eine eigenständige Koordination auf höherer Ebene kann aber möglich bleiben. Auch die gewöhnliche Koordination *Er kommt und hat Zeit.* bleibt ein offener Befund.
