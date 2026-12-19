# GG 1335 · Nominalflexion, Valenz und Bindestrichkomposita

## Diagnose

Ein gelungener lexikalischer Zugriff kann eine Lücke verdecken. Bei *Service*
lieferte GG 1334 unter anderem einen Namen. *Der Service ist wunderbar*
scheiterte. Entscheidend ist, ob eine Lesart mit dem passenden Prädikat,
Genus, Numerus, Kasus und den richtigen Ergänzungen verfügbar ist.

Für 268 kurze finite Eingaben mit Satzschluss und höchstens 14 UD-Tokens
ohne regulären Treffer in beiden untersuchten Ausgangsständen ergab die
Ersetzung eines einzelnen Nomens in 26 Fällen eine Satzanalyse. Der
Austausch ändert auch die Semantik. Er lokalisiert mögliche Fehlerquellen,
ohne die Ursache zu beweisen. Deshalb verwenden die Tests zusätzlich
Minimalpaare und prüfen die Prädikate im Originalwort.

## Flexionsklassen

In der GG tragen Lexem und Flexionsregel beide zur Kongruenz bei. Die
Nullendung von Klasse 10 setzt Femininum voraus. Ein maskulines Lexem
wie *Kundenservice* konnte damit keinen regulären Singular bilden.
Die 17 geprüften Konflikte wurden an den Lexemen korrigiert. Die
Flexionsregeln für Feminina bleiben erhalten. Die Dienstleistungslesart
von *Service* und *Kundenservice* folgt zusätzlich der
[Analyse für artikellose Abstrakta](abstract-nouns.md). Damit kommen
*ein guter Service* und *guter Service* mit demselben Nomen aus.

Bei der Rückprüfung war zunächst *des Service* entfallen. Die
[belegten Genitive von Service](https://de.wiktionary.org/wiki/Service)
umfassen *des Service* und *des Services*. Eine gemeinsame Klasse für
19 maskuline Einträge erlaubt beide Formen, den Plural weiterhin mit s.
Die Variante ohne Genitivendung gilt nur innerhalb dieser Klasse.

Die Klasse für *Labor*, *Fotolabor* und *Forschungslabor* teilt die
Singularflexion und den e-Plural mit bestehenden Regeln. Eine zusätzliche
s-Pluralregel setzt die neue Klasse voraus. Der Genitiv Singular bleibt
von beiden Pluralen getrennt. Bei *PC* bleibt die Großschreibung auch
vor dem Plural-s erhalten. Der Filter verlangt den konkreten Schlüssel des
Nomens, weil ein unterspezifizierter Schlüssel auch bei Namen vorkommt.

## Nominale Valenz

Die Unterscheidung zwischen syntaktischer Realisierung und semantischer
Stelligkeit orientiert sich am [Valenzbegriff des IDS](https://grammis.ids-mannheim.de/sgt/2271).
Die konkrete lexikalische Analyse ist eine Hypothese der GG. Das
[Vorgängerlexikon](https://github.com/Sprengmeister-dev/gg/tree/gg-1334)
enthält etwa *Vorbehalt* mit einem Komplementsatz auf SUBCAT.
*Der Vorbehalt, dass er kommt, ist wichtig* behält diesen Eintrag.
*Er arbeitet ohne Vorbehalte* benötigt keine propositionale Ergänzung.

32 ausgewählte Lemmata erhalten eine selbstständige Verwendung über
`count-noun-le`. Die Einträge übernehmen nominale Prädikate und Sorten,
soweit diese passen. Ein eingebetteter Satz bleibt auf die valenztragende
Lesart angewiesen. Es gibt keine allgemeine Tilgungsregel für Komplemente
und keine neue Möglichkeit, bei beliebigen Zählnomina den Artikel
wegzulassen. *Unter Vorbehalt* und *unter Eigentumsvorbehalt* nutzen die
bestehende [Präposition-Nomen-Konstruktion](pnc.md). Die Verwendung des
alten Eintrags *Tip* wurde in diesem Schritt nicht erweitert.

## Wortstruktur

Das [amtliche Regelwerk zur Bindestrichschreibung](https://grammis.ids-mannheim.de/rechtschreibung/6158)
motiviert die Abgrenzung von Abkürzungen, Wortgruppen und Komposita.
Die [Analyse der Komposition in der GG](compounds.md) liefert die
Kopfvererbung und die Verknüpfung durch `compound_rel`. Die Auswahl der
produktiven Erstglieder und die Präferenz für gespeicherte Köpfe sind
grammatikspezifische Entscheidungen.

*Peer-to-Peer* bezeichnet ein Konzept. In *Peer-to-Peer-Netzwerke*
bestimmt *Netzwerk* die Flexion. Für dieselbe Kongruenz und dasselbe
äußere Erstglied hat der gespeicherte Kopf Vorrang vor einer zusätzlichen
Zerlegung als *Netz + Werk*. Fehlt ein solcher Kopf, kann rekursive
Komposition wie in *Online-Mailarchive* erfolgen. Ein Bindestrich allein
lizenziert kein neues Erstglied. Die bereits in GG 1334 vorhandenen
syntaktischen Analysen mit Namen bleiben grundsätzlich verfügbar.

Die [Liste](../scripts/hyphen-prefixes.txt) steuert die Tokenisierung.
Bei Änderungen an der Liste oder am Lexikon aktualisiert
`python3 scripts/hyphen_heads.py` den Ausdruck in `tmr/split.tdl`.
Gespeicherte Mehrtokenlexeme und die spezialisierten Zeitnomina behalten
ihren bisherigen Tokenisierungspfad. Jeder neue Eintrag benötigt auch eine
Regel in `compound-inflr.tdl` mit dem semantischen Prädikat.
Die Tests prüfen jede Kombination mit einem zurückgehaltenen Kopf und
kontrollieren die Richtung der semantischen Argumente und die Bindung
des Erstgliedes. Die GG verwendet weiterhin eine einzige Grammatik.

### Klassifikation und Eigennamen

Bei *der Online-Dienst AOL* klassifiziert der linke Ausdruck den Namen.
Ein gemeinsamer Obertyp für Zählnomina und Komposita erlaubt diese enge
Apposition bei lexikalischen, nicht-massiven Köpfen mit leerer SUBCAT-Liste.
Die Regel muss dafür keine einzelne Prädikation auf der linken Seite
erzwingen. Die bestehenden Bedingungen an Kasus, Zeichensetzung und
Namenslesart rechts gelten weiterhin.

## Regression und Korpus

Die [Regression](../tests/nominal_heads.py) enthält 256 Eingaben. Zu den
Negativkontrollen gehören 102 unpassende Artikel- und Numeruskombinationen
für die 34 Erstglieder. Bei scheinbaren Fehlformen mit möglicher
Namenslesart prüfen wir das konkrete Nomenprädikat. *Peter* und *Maria*
sichern die Verfügbarkeit echter Namen. Die Konstruktion mit *Franc*
ist weiterhin ein Währungsmaß. Die Probe *Der Franc ist wichtig* erfordert
eine zusätzliche Lesart für die Währung als eigenständigen Referenten.

Die [Korpusübersicht](nominal-heads.tsv) verwendet dieselben 2.199 IDs wie
[GG 1331](pnc.tsv) aus [UD German GSD](https://github.com/UniversalDependencies/UD_German-GSD)
und [UD German HDT](https://github.com/UniversalDependencies/UD_German-HDT).
Diese Daten dienten auch der Fehleranalyse. Es handelt sich um einen
Entwicklungsvergleich. Ein Treffer bedeutet mindestens eine Analyse mit
regulären Startsymbolen einschließlich Fragmenten. Das ist kein Urteil
über die Richtigkeit aller Lesarten. Vier Prozesse liefen mit 14 Sekunden
und je 900 MiB als Obergrenzen für Chart und Entpacken. Die reguläre
Interpunktionsprüfung blieb aktiv.

Für die getrennte Formenprobe setzt [nominal_probes.py](../scripts/nominal_probes.py)
Nomen aus den regulär abgeschlossenen GG-1334-Eingaben anhand ihrer
UD-Kongruenzmerkmale in vier definite Satzrahmen ein. Beispiel für die
Reproduktion mit den lokal verwendeten Dateinamen und einem kompilierten
Grammatikabbild.

```sh
python3 scripts/nominal_probes.py gg.dat gsd.conllu gsd-train.conllu hdt.conllu
```

Solche Sätze sind syntaktische Diagnoseinstrumente. Auch fehlerhafte
UD-Merkmale und Nomina mit spezieller Valenz können zum Scheitern führen.

| Formenprobe | GG 1334 | GG 1335 |
| --- | ---: | ---: |
| Kontrollsätze mit Analyse | 4.064 | 4.106 |
| Kontrollsätze ohne Analyse | 229 | 187 |
| Auffällige Nomenvorkommen in den 1.207 ursprünglichen Nulltreffern | 243 | 188 |
| Davon mit Bindestrich | 61 | 43 |
| Ursprüngliche Nulltreffer mit mindestens einer auffälligen Form | 216 | 167 |

42 Kontrollsätze erhielten erstmals eine Analyse, keiner verlor die
Abdeckung. Die 1.207 Ausgangssätze bleiben für beide Spalten konstant.
Ein behobenes Flexionsproblem kann mit einem weiteren Hindernis im
selben Satz zusammentreffen.

| Korpusstatus | GG 1334 | GG 1335 |
| --- | ---: | ---: |
| Mindestens eine Analyse | 798 | 826 |
| Regulär ohne Analyse | 1.207 | 1.176 |
| Lexikalische Lücke | 142 | 142 |
| Ressourcenlimit | 52 | 55 |

Die Abdeckung steigt von 36,29 auf 37,56 Prozent. Von 29 neuen Treffern
haben 28 auch mit den Startsymbolen `utterance-v-scnd utterance-turn-seq
utterance-coord` eine Analyse. *DVD-Audio :* ist ein Fragment.
Die drei zusätzlichen Limitfälle hdt-s109187, hdt-s5287 und hdt-s108943
lieferten im seriellen Nachlauf mit 1.800 MiB und 22 Sekunden jeweils
regulär null Analysen. In der Tabelle bleiben die originalen Messwerte.

Ein bisheriger Treffer entfällt (hdt-s1410). In der ersten bisherigen
Lesart von *Microsoft ziehe es vor, den Online-Dienst MSN … auszubauen*
war *es* der Handelnde beider Verben. *Microsoft* blieb ohne diese Rolle.
Die Konstruktion *den Online-Dienst MSN* funktioniert als Objekt etwa in
*Microsoft will den Online-Dienst MSN weiter ausbauen*. Auch *Microsoft
ziehe vor, den Online-Dienst MSN weiter auszubauen* gelingt. Die Analyse
mit Korrelat *es* bleibt offen. Diese Lücke erfordert eine separate
Untersuchung der Verbvalenz. Die nominale Analyse rekonstruiert den
früheren Namenseintrag für das Erstglied *Online-* nicht.
