# Druck, Schlafen und die Valenz von veranlassen

## Welche Kontraste muss die Grammatik erklären?

GG 1331 scheiterte bereits an *Erheblicher Druck ist gefährlich* und
*Das Schlafen ist gesund*. In *Er hat mich zum Kauf veranlasst* war die
PP nur ein Ereignismodifikator. Diese drei Befunde verlangen voneinander
unabhängige Analysen. Keine der Regeln fragt nach dem Beispielsatz.

### Artikellose Abstrakta

Die folgende Beschreibung betrifft GG 1332. [GG 1333 erweitert die Regel auf alle vier Kasus](abstract-case.md).

Die [Grammatik von LEO](https://dict.leo.org/grammatik/deutsch/Wort/Artikel/Gebrauch/Ohne.xml?lang=de)
beschreibt den artikellosen Gebrauch von Abstrakta. Eine Lesart als
Belastung erlaubt *Druck schadet*. Die Zähllesart eines Druckerzeugnisses
hat diese Freiheit im Singular nicht. Die GG trennt beide Prädikate bereits.

Die neue Unterklasse der singulären Nullartikelregel wählt die Belastungslesart
und sieben verwandte Komposita über das Kopfprädikat aus. Sie übernimmt
Quantifikation und Kongruenz von der gemeinsamen Oberklasse. Der Nominativ
begrenzt die Erweiterung auf einen ersten Ausschnitt. Auch prädikativer
Nominativ ist grundsätzlich möglich. Die Beschränkung ist keine Behauptung,
dass etwa *Druck ausüben* ungrammatisch sei. Die [PP-Konstruktionen](pnc.md)
bleiben für ihren eigenen Kasus zuständig. So entsteht bei *unter Druck*
kein zweiter Weg über eine frei determinierte Dativ-NP.

### Infinitivkonversion in GG 1332

Die aktuelle GG verwendet eine [produktive lexikalische Regel](infinitive-conversion.md).
Der folgende Abschnitt dokumentiert das frühere Verfahren.

Die [IDS-Grammatik zur Infinitivkonversion](https://grammis.ids-mannheim.de/systematische-grammatik/1355)
motiviert den Kategorienwechsel. Die Implementierung verwendet eine vor der
Kompilation ausgeführte lexikalische Ableitung. Einfache intransitive
Vollverben einschließlich Bewegungsverben liefern genau einen Eintrag je
bestätigtem Infinitiv. Stamm und Lemma des Prädikats müssen in der Bildung
mit *-en* bzw. *-n* übereinstimmen. Partikeln, Reflexiva und komplexe
Valenzrahmen werden nicht automatisch rekonstruiert. Bereits vorhandene
großgeschriebene Stämme blockieren die Ableitung konservativ. So bleibt
*Lesen* beim kuratierten Eintrag. Homonyme können dadurch auch fehlen.

Der Typ `infinitive-event-le` erbt die Semantik von `deverbal-noun-le`.
Das Neutrum im Singular führt einen nominalen Index ein. Der erste
Parameter von `nominalization_rel` verweist auf das Label der Ereignisrelation.
Die Relation folgt der GG-Konvention für *Lesen*. Sie enthält keinen
expliziten Agens. Die Subjektkontrolle eines finiten Verbs wird also
nicht in jede nominale Verwendung hineingelesen.

Damals erzeugte ein Skript vor der Kompilation 410 Einträge. Der
Satzrahmen *Das … ist gut* diente als syntaktische Probe und erlaubt
keinen Schluss auf die Gebräuchlichkeit der Bildung.

### Drei Valenzrahmen

Der [Wörterbucheintrag](https://de.langenscheidt.com/deutsch-englisch/veranlassen)
unterscheidet das Veranlassen einer Maßnahme vom Bewegen einer Person zu
etwas. Die GG nutzt vorhandene Typen für folgende Alternativen.

| Beispiel | Verknüpfung |
|---|---|
| Er veranlasst den Kauf. | ARG2 ist das Veranlasste. |
| Er veranlasst mich zum Kauf. | ARG2 ist die betroffene Person, ARG3 der Index von Kauf. |
| Er veranlasst mich, zu schlafen. | ARG2 ist zugleich ARG1 von schlafen. ARG3 führt zum Infinitiv über eine Skopusbedingung. |

Die ersten beiden Rahmen verlangen für das Veranlasste die Kompatibilität
mit `--OCCURRENCE +`. Die Ontologie schließt explizit menschliche Referenten
in dieser Rolle aus. Unterspezifizierte Pronomen bleiben offen, etwa
*ihn* mit Bezug auf einen Kauf. Die PP wird über `zu-pform` ausgewählt.
Neben *zum* erhält auch *zur* eine Komplementanalyse mit femininem Dativ
Singular. Beide dreistelligen Varianten verbinden den Akkusativ mit
strukturellem Kasus und erlauben Passiv. Sie liefern keinen selbständigen
Resultatszustand für possessives *haben*.

In *Erheblicher wirtschaftlicher Druck hat mich zum Schlafen veranlasst*
verknüpfen beide Analysen dasselbe Prädikat mit Druck, Sprecher und
nominalisiertem Schlafen. Die zweite Analyse deutet *erheblicher* als
Komparativ zu *erheblich*, der *wirtschaftlich* modifiziert. Diese
pragmatisch schwache Alternative bleibt offen. Die Grammatik bewertet
hier keine Plausibilität. Weitere Grenzen sind nominales *können* wie
in *Er kann Schlafen* und Lesarten mit unterspezifizierten Pronomina.

Die [Regression](../tests/infinitives.py) testet auch fehlerhafte Flexion,
Großschreibung, falsche Kasus und die Konkurrenz mit freier PP-Anbindung.
