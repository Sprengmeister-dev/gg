# Artikellose Nominalgruppen in Präpositional- und Verbgefügen

## Welche Information erlaubt den Wegfall des Artikels?

„Unter erheblichem wirtschaftlichem Druck“ und „unter einem erheblichen
wirtschaftlichen Druck“ unterscheiden sich in der Determination und in der
Adjektivflexion. „Unter großem Tisch“ ist im gewöhnlichen Satz keine
vergleichbare Alternative zu „unter einem großen Tisch“. Die GG lokalisiert
die Lizenz im Lexem, in der Präposition oder im Valenzrahmen des Verbs.

[Tibor Kiss (2011, S. 251–283)](https://ids-pub.bsz-bw.de/files/8205/Kiss_Bedingungen_fuer_den_Wegfall_eines_Artikels_2011.pdf)
untersucht die Verteilung artikelloser Nominalprojektionen unter anderem
bei *unter* und *ohne*. Seine Korpusarbeit motiviert die Unterscheidung
nach Präposition, nominaler Interpretation und interner Struktur. Die
hier gewählten diskreten Beschränkungen sind Hypothesen für diese GG.
Sie bilden kein statistisches Modell der Verteilung ab.

### 1. Präposition und Nominalprojektion

Die vorhandene Analyse mit `indef-preposition-synsem` erlaubt einer
Präposition, eine Nominalprojektion mit offener Spezifikatorstelle
auszuwählen. Die neue Familie `pnc-le` erbt diese Möglichkeit. Ihre
Einträge beschränken den nominalen Kopf über `--COMPKEY`, seine Flexion
über `--COMPAGR` und die Spezifikatorstelle über `DROP-DET -`. Die letzte
Bedingung verhindert einen zweiten Weg für ohnehin frei artikellose
Nomina. Für die gewöhnliche NP mit Artikel bleiben die alten
Präpositionseinträge zuständig.

| Familie | Beispiel | Beschränkung |
|---|---|---|
| Zustand | unter Druck, unter Aufsicht | Dativ Singular, ausgewählte Lesart |
| Verfahren | unter Umgehung der Regeln, unter Berufung auf das Gesetz | Dativ Singular, erweiterte Nominalprojektion |
| Art und Weise | in Kopie, in guter Gesellschaft, in traditionellem Stil | Dativ Singular, bei Stil Erweiterung |
| Anlass | auf ausdrücklichen Wunsch, auf Befehl | Akkusativ Singular |
| Grundlage | auf Basis der Daten, auf neuer Grundlage | Dativ Singular, Erweiterung |
| Bedingung und Herkunft | bei Bedarf, aus nachhaltigem Anbau | jeweils Dativ Singular |

Für mehrere Zustandsbezeichnungen gibt es daneben einen prädikativen
Eintrag. In „Er steht unter Druck“ modifiziert die PP das Stehen,
in „Er ist unter Druck“ ist sie selbst Prädikat des Subjekts.
In der MRS ist ARG1 von `_unter_p_state_rel` im ersten Fall das Ereignis,
im zweiten die Person. ARG2 ist jeweils der Index der Belastung.

### 2. Lesarten des Nomens

Die Trennung von Zähl- und Stofflesarten ist lexikalisch. Zum Vergleich
siehe die [frühere Untersuchung der GG](bare-singular.md) und die
[Untersuchung von Möhrs zur Zählbarkeit, Kap. 8.2](https://ids-pub.bsz-bw.de/files/5854/Moehrs_Druckversion_Final_Hardcover-2.pdf#page=109).
Bei *Druck* unterscheiden sich bereits die Prädikate für Belastung und
Druckerzeugnis. Nur das erste passt in die neue Konstruktion. Bei *Anbau*
kommt zur räumlichen Lesart eine Tätigkeit im Singular hinzu. Die
Herkunftsangabe „aus nachhaltigem Anbau“ selektiert die Tätigkeit.

Bei *Erfolg, Einfluss, Stabilität, Propaganda, Wachstum, Wertschöpfung*
und *Verantwortung* aktiviert die GG die vorhandene Option für den
Nullartikel im Singular. Die bestimmten, unbestimmten und pluralischen
Formen bleiben erhalten. Hier tragen Quantor und Numerus zur Interpretation
bei. Die GG führt dafür keine sieben zusätzlichen homonymen Prädikate
ein. Eine probeweise Freigabe von *Vertrauen* entfiel wieder. Bei
hdt-s5994 stieg der Speicherbedarf im Versuch von 915.558 auf 1.026.422
KiB und fiel nach der Eingrenzung im abschließenden Einzelversuch auf
917.116 KiB. Die produktiven Möglichkeiten von *Vertrauen* bleiben eine
Aufgabe für eine gesonderte Analyse.

### 3. Funktionsverbgefüge und andere Kollokationen

Das [IDS](https://grammis.ids-mannheim.de/terminologie/679) beschreibt
den Beitrag des Verbs zur Prozesshaftigkeit von Funktionsverbgefügen.
[Cook (2014)](https://hpsg-proceedings.org/index.php/hpsg/article/view/257)
untersucht in der HPSG die gemeinsame Lizenzierung von Kollokationen und
Modifikatoren im Vorfeld. Wir fassen die Kombinationen hier bewusst
weiter als die enge Klasse stark fixierter Funktionsverbgefüge. Die
Implementierung behandelt auch idiomatische Wendungen und Nominalobjekte
mit eigener interner Syntax. Sie implementiert keine allgemeine Lösung
für mehrfache Vorfeldbesetzung.

* **Ausgewählte PP.** Spezialisierte PFORM-Werte verbinden *an Bedeutung,
  an Gewicht, an Wert* mit *gewinnen* und *verlieren*, *unter Druck* mit
  *geraten* und *setzen*, *zu Boden* mit *gehen* und *fallen*. Die
  Kasusopposition wird bei „unter großem Druck stehen“ gegenüber „jemanden
  unter großen Druck setzen“ sichtbar. Die analytisch getrennten Zustands-
  und Veränderungslesarten können bei synkretischen Formen konkurrieren.
  Ein Dativ bei *setzen* kann auch einen Begleitumstand ausdrücken.
* **Fester Teil.** *Auf freien Fuß kommen/setzen* enthält ein festes
  *auf freien*. Die Präposition verlangt das unmodifizierte Nomen *Fuß*.
  Das Verbprädikat kodiert die Freilassung. Für *frei* wird hier kein
  eigenständiges Adjektivprädikat eingeführt.
* **Nominales Objekt.** *Wert auf etwas legen, Bezug auf etwas nehmen*
  und *Abstand von etwas nehmen* teilen `support-object-le`. Die alte
  Partikelanalyse von kleingeschriebenem *wert* entfällt. Das Objekt
  kann eigene Adjektive tragen und im Vorfeld stehen. Die drei
  lexikalisch verankerten Varianten von `support-object-rule` erben die
  Semantik der Nullartikelregel. Die morphologische Realisierung bleibt
  Akkusativ. Der interne Zuweisungstyp `support-sm` kennzeichnet die
  Bindung an den passenden Verbrahmen. Die gewöhnliche Präposition mit
  vollständiger NP und die Determiniererregel verlangen den Obertyp
  `ordinary-case-sm` der bisherigen lexikalischen und strukturellen
  Zuweisungen. Damit kann etwa „Er schläft auf Wert“ diese Lizenz
  nicht übernehmen. Ein eigener morphologischer Kasus wird nicht postuliert.

### 4. Modifikation und Semantik

Bei „unter erheblichem wirtschaftlichem Druck“ erhalten beide Adjektive
über die reguläre Flexion die starke Dativform. Beide ARG1-Werte sind
identisch mit ARG0 von `_druck_n_pressure_rel`. Die Präposition führt
einen einzigen `udef_q_rel` ein. Dessen RSTR ist über qeq mit dem
nominalen Label verbunden. In „Er legt großen Wert auf die Qualität“
ist *Wert* ARG2 des Verbs. *Groß* bezieht sich auf diesen Index und
*Qualität* ist ARG3. In „unter Berufung auf das Gesetz“ soll das Gesetz
die Berufung spezifizieren. Das Erfordernis einer Erweiterung beseitigt
hier die beiden früheren konkurrierenden Anschlüsse am Verb.

**Grenzen.** Das Merkmal ADJUNCTION sichert in den betreffenden Einträgen
eine Erweiterung. Es garantiert nicht für jedes relationale Nomen die
semantisch richtige Art der Ergänzung. Auch bei abstrakten Nomen sind
pragmatisch unplausible Kombinationen möglich. Die neuen Valenzrahmen
decken weder sämtliche Ellipsen der PP noch alle Passivvarianten ab.
Die Liste der belegten nominalen Köpfe lässt sich über die Typen in
[le-types.tdl](../le-types.tdl) und Einträge in
[supplement.tdl](../supplement.tdl) erweitern. Weder ein vollständiger
Testsatz noch eine Korpus-ID wird als Erkennungsbedingung verwendet.

## Regression und Messverfahren

[tests/pnc.py](../tests/pnc.py) enthält 216 verschiedene Eingaben. Für
89 produktive Beispiele muss mindestens eine Lesart den gewünschten
nominalen Index mit genau einem passenden Quantor und der korrekten
qeq-Bindung enthalten. Bei ausgewähltem Kopf wird dessen Argument geprüft.
82 Negativbeispiele dürfen keine Analyse liefern. 40 Kontrollen sichern
gewöhnliche, unter anderem determinierte Verwendungen. Fünf weitere
Kontrollen erlauben den Familiennamen *Baum*, schließen aber die neue
artikellose Lesart als gewöhnliches Zählnomen aus. Enthalten ist ein
Kreuzvergleich von fünf Präpositionen, sechs Zählnomen und zwei
Determinationsbedingungen.

Reproduktion der Tests mit einem neu kompilierten Bild aus dem
Grammatikverzeichnis, jeweils mit demselben ACE-Binary.

```sh
ace -g ace/config.parse.tdl -G build/gg.dat
python3 tests/regression.py --ace ace build/gg.dat
```

Die [Tabelle](pnc.tsv) verwendet die IDs der 2.199 Eingaben aus UD German
GSD und HDT, wie im [vorherigen Namensvergleich](proper-names.md).
Vorher und nachher sind lokale Arbeitsstände auf Basis von GG 1330.
Beide enthalten die parallelen Änderungen zu Tageszeiten und Mengen.
Daher unterscheidet sich der Ausgangswert vom älteren Vergleich. Gemessen
wurde mit vier Prozessen, unveränderter Interpunktion und den regulären
Startsymbolen einschließlich Fragmenten. ACE-Optionen waren
`-n 1 -R --timeout 14 --max-chart-megabytes 900 --max-unpack-megabytes 900`.
Ein Treffer bezeichnet mindestens eine Analyse. Die Messung ist keine
Bewertung aller syntaktischen und semantischen Lesarten.

Die Spalte bare_probe markiert die 124 vorher identifizierten Kandidaten,
bei denen eine pauschale Lockerung geholfen hatte. Von den 124 ergaben
89 in einer gesonderten Versuchsgrammatik eine Analyse mit Satzwurzel.
Diese Probe erlaubte auch „Mann schläft“ und „Ich sehe Hund“. Sie wurde
nicht übernommen. Die Kandidaten sind zur Entwicklung herangezogen worden.
Auch die früheren Kontrollmengen sind keine ungesehenen Testdaten mehr.

### Ergebnis auf dem gemeinsamen Arbeitsstand

| Stichprobe | Eingaben | Vorher | Nachher | Neu | Verloren |
|---|---:|---:|---:|---:|---:|
| Entwicklung | 1.599 | 587 | 602 | 15 | 0 |
| Erste Kontrolle | 300 | 81 | 85 | 4 | 0 |
| Zweite Kontrolle inklusive Wiederholungen | 300 | 106 | 106 | 0 | 0 |
| Gesamt | 2.199 | 774 | 793 | 19 | 0 |

Alle 19 neuen Treffer gehören zu den 124 Diagnosefällen und haben auch
mit den drei Satzwurzeln des Explorers mindestens eine Analyse. In der
ersten Ableitung jedes Treffers wurde die einschlägige Konstruktion
überprüft. Zehn Fälle betreffen Präpositionalgruppen, fünf die frei
artikellosen Lesarten und vier einen ausgewählten Verbrahmen. Die beiden
neuen Treffer *aus nachhaltigem Anbau* und *unter Berufung auf Quellen*
illustrieren unterschiedliche Beiträge des Lexikons und der Syntax.
Eine vollständig richtige Analyse des restlichen Satzes folgt daraus
nicht. Die zweite Kontrolle zeigt keinen messbaren Zugewinn.

Die Anzahl der Ressourcengrenzen steigt von 42 auf 43. dev-s482 wechselt
von limit zu zero, dev-s669 und train-s11515 von zero zu limit. Bei
beiden letzteren erreicht ACE auch im Einzelversuch das Speicherlimit.
Eine Kontrollmessung mit 1.250 MiB liefert für train-s11515 weiterhin
keine Analyse und für dev-s669 einen Abbruch beim Auspacken. Die
reguläre Messgrenze bleibt bei 900 MiB. Der bereits im Ausgangsstand
betroffene Grenzfall dev-s198 bleibt am Limit.
