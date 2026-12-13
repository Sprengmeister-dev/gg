# Nominale Vergleichsgruppen mit *als*

GG 1315 · 13. Dezember 2026 · Nicolai Kilian

## Ausgangspunkt

*Er lief schneller.* liefert bereits eine Analyse mit einer Steigerungsrelation. Mit *als der Mann* blieb die Analyse aus. In [lex-rules.tdl](../lex-rules.tdl) ist der ältere Entwurf `comp-adj-rule` bereits beim Import von GG 1311 auskommentiert. Die Anmerkung nennt Debugging. Der konkrete historische Fehler ist aus diesem Stand nicht rekonstruierbar. Der Entwurf setzt bei prädikativen Adjektiven an, während *schneller* hier über den adverbialen Eintrag den Laufvorgang modifiziert.

Die [IDS-Beschreibung des Adjunktors](https://grammis.ids-mannheim.de/systematische-grammatik/383) motiviert die Unterscheidung zwischen Vergleich und Rollenangabe sowie die Kasusidentität mit dem Bezugsausdruck. Die [Darstellung der Adjunktorphrase](https://grammis.ids-mannheim.de/systematische-grammatik/1117) erläutert ihren Anschluss an Adjektive und Adverbien. Die Beschränkung auf lokal angeschlossene nominale Vergleichsgrössen im Nominativ ist eine erste Teilanalyse für Subjektvergleiche. Eine vollständige Rekonstruktion von Ellipsen oder des Bezugsarguments findet hier nicht statt.

## Umsetzung

- Der vorhandene morphologische Schritt `adj-comp-lrule` verankert seine Relation `comp_rel` im lokalen Merkmal `--COMPARISON`. Grundstämme haben dort `*undef*`. Die Relation bleibt auch ohne explizite Vergleichsgrösse erhalten.
- [comparative-standard-rule-type](../rule-types.tdl) verbindet einen unflektierten Komparativ mit einer gesättigten Gruppe des vorhandenen Eintrags `als_sprep-kokom`. Die interne PP-Kodierung dient dem Anschluss an GG. Die Konstruktion fordert Nominativ. Für das Wort *als* gibt es keine globale Kasusvorgabe. Numerus und Genus der Vergleichsgrösse sind unabhängig vom Subjekt.
- Die Identität mit der ersten Relation der lexikalischen Tochter prüft, dass der Komparativ wirklich gebildet wurde. Diese Reihenfolge folgt aus der Voranstellung der Relation durch die aktuelle Flexionsregel. Ein freies Merkmal bei einem abgeleiteten Partizip würde sonst eine Vergleichslesart ohne Steigerung zulassen. `LEX +` am Kopf und `LEX -` an der Mutter verhindern erneuten Anschluss an denselben Komparativ. Wie bei Gradmodifikation bleibt `PHRASE` für den Anschluss an die Kopula erhalten.
- Die Form *man* steht [laut IDS](https://grammis.ids-mannheim.de/kontrastive-grammatik/3805) ausschliesslich als Subjekt. Das Merkmal `--SUBJECT-ONLY` verhindert ihren Gebrauch als selbständige nominale Vergleichsgrösse. *Man lief schneller als der Mann* und *Er lief schneller, als man dachte* bleiben möglich. Die zweite Analyse benutzt das bestehende Satzgefüge. Seine genaue Vergleichssemantik bleibt offen.
- *Sehr* kann weiterhin eine Grundform oder ein Verb modifizieren. Der direkte Anschluss an einen synthetischen Komparativ wird durch die Auswahl des lokalen Merkmals eingeschränkt. *Viel schneller* bleibt möglich.

Im Zielsatz ist `ARG1` von *schnell* das Laufereignis. `comp_rel.ARG1` verweist auf die Geschwindigkeit, `comp_rel.ARG2` auf den Mann. Die selektierte Relation für *als* verbindet genau diese Vergleichsrelation mit demselben Mann. Es entsteht kein zweites Laufereignis in der MRS.

## Prüfung und Grenzen

[400 Regressionseingaben](../tests/comparatives.py) prüfen unter anderem Baumzahl, Ableitung, Rollenidentität, Vorfeld, Verbendstellung und Zeichensetzung. Die 356 systematisch erzeugten Gegenproben kombinieren 25 unpassende Formen mit vier Nominativen und 13 Komparative mit sechs obliquen Formen, jeweils mit *lief* und *ist*. In beiden Grammatikständen bleiben alle 356 ohne Baum.

Von den 1 599 Eingaben der [Kompositastudie](compounds.md) enthalten 155 das eigenständige Wort *als* oder *sehr* (ohne Beachtung der Grossschreibung bei der Auswahl). ACE im Direktlauf mit strikter Schreibung und Interpunktion, erster Analyse, vier Sekunden und 900 MB pro Speichergrenze ergab vor der Änderung 36 Treffer und danach 37. Alle 36 bisherigen Treffer blieben erhalten. Der zusätzliche Fall ist GSD dev-s557 mit *wächst weiterhin schneller als die Produktion*. Zwei Fehlanalysen eines Zwischenstands entfielen durch die Prüfung der tatsächlichen Steigerungsrelation (HDT hdt-s9341, Partizip *verkauft*) und die Subjektbeschränkung (GSD dev-s339, *als man erwartet*). Die Stichprobe diente auch der Entwicklung. Sie liefert keine unabhängige Präzisionsschätzung.

Offen sind unter anderem Objektvergleiche, abgetrennte Vergleichsgruppen, Mengenvergleiche und *so … wie*. Eine Rollenangabe mit *als* kann bei Namen neben der Vergleichslesart bestehen. Bei *Er lief sehr schneller als der Mann* lässt die vorhandene Verbmodifikation noch einen Baum zu, in dem *sehr* direkt *lief* modifiziert. Eine lexikalische Untersuchung der graduierbaren Verbbedeutungen wäre dafür nötig. Bei *als die Männer* erlauben andere Valenzrahmen teils auch eine pronominale Analyse von *die* mit separatem Objekt. Ein pauschales Verbot würde echte Pronomen und nachfolgende Objekte treffen.
