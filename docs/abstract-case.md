# Kasus und artikellose Abstrakta in GG 1333

## Was scheiterte in GG 1332?

*Erheblichen Druck spürte er* und *Er spürte erheblichen Druck* hatten keine
Analyse. Mit *einen* lieferten beide Wortstellungen je zwei Analysen. Das
Verb und die Vorfeldbesetzung waren damit als alleinige Ursache ausgeschlossen.
Die [Regel in GG 1332](infinitives.md) legte am Eingang der Nullartikelregel
Nominativ Singular fest. Die neue Analyse trennt die Entscheidung über die
Determination von der Kasusforderung des Regens.

## Was lizenziert die freie Nominalphrase?

Die [IDS-Grammatik zu Stoffnamen](https://grammis.ids-mannheim.de/terms/view/248)
beschreibt die Möglichkeit eines artikellosen Singulars. Für die Unterscheidung
von Zählbarkeit nach Lesart siehe auch [Möhrs, Kapitel 8.2](https://ids-pub.bsz-bw.de/files/5854/Moehrs_Druckversion_Final_Hardcover-2.pdf#page=109).
Die Übertragung auf abstrakte Belastungen ist eine Hypothese dieser GG.
Ein einzelner Kunstdruck ist zählbar. Eine nicht portionierte Belastung kann
als *Druck* auftreten. Das Merkmal *abstrakt* allein wäre zu weit, wie
die Artikelpflicht bei vielen zählbaren Abstrakta zeigt.

Die Typen bilden folgende Vererbungskette.

1. `singular-determination-rule` führt einen Quantor mit gebundener
   nominaler Variable ein und erhält die Kongruenz der Projektion.
2. `bare-abstract-rule` erlaubt den Abschluss einer Projektion mit offener
   Determiniererstelle. `DROP-DET -` hält die Regel disjunkt zur normalen
   Nullartikelregel. Sie legt keinen bestimmten Kasus fest.
3. `bare-load-rule` markiert die resultierende Interpretation am Index.
   Die Instanzen wählen das Kopfprädikat, einschließlich unter Modifikation.
   Freigeschaltet sind die Belastungslesart von *Druck* sowie *Zeitdruck*,
   *Kostendruck*, *Leistungsdruck*, *Konkurrenzdruck*, *Leidensdruck*,
   *Wettbewerbsdruck* und *Nachfragedruck*. Die Schreibweise eines
   Kompositums allein berechtigt nicht zur Ableitung.

| Beispiel | Kasusquelle | Geprüfte Verknüpfung |
|---|---|---|
| Erheblicher Druck überrascht mich. | Subjekt, Nominativ | ARG1 von überraschen |
| Erheblichen Druck spürte er. | strukturelles Objekt, Akkusativ | ARG2 von spüren |
| Er widersteht erheblichem Druck. | lexikalischer Dativ | ARG2 von widerstehen |
| Wegen erheblichen Drucks arbeitet er. | Präposition, Genitiv | ARG2 von wegen |

Die [starke Adjektivflexion](https://grammis.ids-mannheim.de/progr%40mm/4067)
bleibt Aufgabe der regulären Morphologie. Bei *erheblichen Drucks* trägt
das Nomen die Genitivendung. Für diese Klasse verlangt die Regel beim
morphologischen Genitiv eine modifizierte Projektion. Dazu teilt sie den
Wert von `ADJUNCTION` mit `--GEN-MOD` am morphologischen Kasus. Nur
`gen-val` verlangt hier `modified`. Lexikalische Köpfe der Klasse beginnen
als `unmodified`. Das ist eine lokale Annäherung an die
[Genitivregel](https://grammis.ids-mannheim.de/korpusgrammatik/5052).
Sie prüft die Erweiterung der Nominalgruppe, nicht jede mögliche Art eines
flektierten Begleiters. Andere Nullartikelregeln konsultieren das Merkmal
nicht. Für [trotz](https://grammis.ids-mannheim.de/praepositionen/299304)
erlaubt der Präpositionseintrag jetzt neben dem Dativ auch den Genitiv.
Das Verb *trotzen* verlangt weiterhin Dativ. Die Verteilung auf Register und regionale Varianten wird nicht gewichtet.

## Welche Konkurrenz muss die Grammatik auflösen?

[Kiss (2011)](https://ids-pub.bsz-bw.de/files/8205/Kiss_Bedingungen_fuer_den_Wegfall_eines_Artikels_2011.pdf)
untersucht die lexikalischen und strukturellen Bedingungen bei
Präposition-Nomen-Kombinationen. Hier bleibt die [eigene Analyse](pnc.md)
für *unter Druck* erhalten. Folgende Beschränkungen sind Entscheidungen
dieser Implementierung.

- Die freien NPs tragen `--BARE-LOAD +`. Ausgewählte Verben des Handels und
  Vermietens schließen diese Interpretation als Handelsgegenstand aus,
  ebenso die Empfängerrolle und bestimmte räumliche Lesarten von *unter*
  und *vor*. Der explizit determinierte Druck bleibt möglich. Diese
  semantischen Präferenzen werden im Fragment als harte Grenzen behandelt.
  Metaphern oder ungewöhnliche Kontexte können dadurch verloren gehen.
- Bei *mit* und *ohne* war neben der regulären NP eine direkte Kombination
  mit einer offenen Nominalprojektion möglich. `--DIRECT-PNC` sperrt diesen
  zweiten Weg bei den acht Lesarten und beim Druckerzeugnis. Die
  spezialisierten Zustands- und Übergangskonstruktionen mit *unter*
  behalten ihre eigene Selektion. Der Skopusmodifikator *unter* wie in
  *unter zehn* kann über `--LOAD-EDGE` nicht unmittelbar vor eine solche
  freie NP treten. Damit entfällt die falsche Gleichsetzung in *Er ist
  unter Druck*.
- *Er leidet unter Druck* erlaubt sowohl die ausgewählte Ergänzung zu
  *leiden unter* als auch den Zustand, in dem er leidet. Beide bleiben
  erhalten. *Spüren* und *verspüren* führen als Wahrnehmungsverben keinen
  eigenständigen Resultatszustand ihres Objekts ein. Der vorhandene Typ
  `nonresult-transitive-le` erhält das Perfekt und das Passiv.

## Evidenz und Grenzen

Die [248 Fälle](../tests/abstract_case.py) kombinieren die acht Lesarten
mit 16 positiven und elf negativen Satzmustern sowie 32 Einzelkontrollen.
Die positiven Rasterfälle verlangen genau eine Analyse und prüfen in der
MRS das nominale Prädikat, die Argumentrolle, die Bindung des Quantors
und gegebenenfalls den Bezug des Adjektivs. Das Raster ist ein gezielter
Grammatiktest, keine Messung der Korpusabdeckung.

Die Formen *erheblicher* und *erheblichen* sind nicht immer attributiv
zu lesen. In *Er spürt erheblicher Druck* lässt GG einen adverbialen
Komparativ mit Bezug auf *spüren* zu. Diese pragmatisch schwache Analyse
enthält keine nominativische Objekt-NP. Eine allgemeine Sperre für
Komparative vor artikellosen Objekten würde auch reguläre Lesarten wie
*Er spürt stärker Druck* gefährden. Die Erkennung weiterer abstrakter
Lesarten und eine Bewertung der Plausibilität bleiben offen.
