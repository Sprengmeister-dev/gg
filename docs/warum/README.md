# Warum hast du es mir nicht gesagt?

**Untersuchung zur deutschen GG 1314 mit ACE 0.9.34 · 13. Dezember 2026**

Die GG berechnet vier Bäume und zwei verschiedene semantische Strukturen. Drei Bäume sind unter dem Strukturvergleich des Explorers gleich. Die vierte Analyse unterscheidet sich in der Reichweite der Negation. **Beide Strukturen sollten erhalten bleiben.** Im gewöhnlichen Gespräch erklärt Gruppe 2 am besten, wonach gefragt wird. Für Gruppe 1 gibt es eine plausible kontrastive Deutung. Wie gut der unveränderte deutsche Fragesatz diese Deutung trägt, ist offen.

## Was wäre eine passende Antwort?

| | Gruppe 2 · A · Grund ausserhalb der Negation | Gruppe 1 · I · Grund innerhalb der Negation |
|---|---|---|
| Kontext | Ich habe es erst von jemand anderem erfahren. | Du hast es mir erzählt. Von drei möglichen Motiven trafen zwei zu. Wir suchen das dritte. |
| Gleiche Frage | Warum hast du es mir nicht gesagt? | Warum hast du es mir **nicht** gesagt? |
| Gemeinte Frage | Was war der Grund dafür, dass du es mir nicht gesagt hast? | Welches der Motive spielte bei deiner Mitteilung keine Rolle? |
| Mögliche Antwort | «Weil ich dich schonen wollte.» | «Jedenfalls nicht aus Mitleid. Aus Pflichtgefühl und aus Angst.» |

Der zweite Dialog ist ein bewusst konstruierter Grenzfall. Die Hervorhebung bezeichnet eine mögliche Betonung. Auch hier kann die Frage widersprüchlich klingen. Wer spontan «Aber ich habe es dir doch gesagt!» antwortet, hat die erste Deutung beibehalten. Die Kontrollfrage «Welches der drei Motive kannst du ausschliessen?» macht die Auswahl eindeutig, verändert aber den Wortlaut.

Ein entscheidender Unterschied liegt im Vorwissen. Für die Motivsuche muss bereits feststehen, dass die Mitteilung stattfand. Aus der Verneinung von «Du hast es mir aus Grund r gesagt» folgt für sich genommen keineswegs, dass du es mir gesagt hast. Andernfalls könnte man aus einem unzulässigen Schluss eine vermeintliche zweite Lesart gewinnen.

Die Antwort «Um dich zu schützen» kann einfach den Zweck des Schweigens nennen und passt dann zu A. Auch ein Vorwurf gegenüber einer sachlichen Nachfrage oder der Gegensatz zwischen «mir» und «jemand anderem» belegt noch keinen Wechsel zwischen A und I.

## Was die Grammatik tatsächlich darstellt

Die [beiden Rohanalysen](Zielsatz.txt) enthalten denselben Eintrag für *sagen*, dieselben Rollen für *du*, *es* und *mir* sowie dasselbe Hilfsverb. Beide zeigen Perfekt und Fragesatz. In beiden führt `warum-whq` eine Grundvariable `x5` ein, die auch `wh_q_rel` bindet. Die Relation `_cause_a_rel` bezieht sich über `ARG1` in beiden Fällen auf das Ereignis `e2` von *sagen*. Über `ARG2` ist sie mit dem gesuchten Grund verbunden.

In Minimal Recursion Semantics (MRS) stehen Prädikate mit demselben Label auf derselben lokalen Bedeutungsebene. Die Skopusbeschränkung `qeq` legt einen Zielbereich fest und lässt dazwischentretende Quantoren zu. Grundlegend dazu [Copestake, Flickinger, Pollard & Sag 2005, Abschnitte 6.1.2 und 6.3](https://www.cl.cam.ac.uk/~aac10/papers/mrs.pdf).

| ACE-Bäume | Gruppe | Label von *nicht* | Skopus von *nicht* | Label von *sagen* | Label der Grundrelation |
|---|---|---|---|---|---|
| 1, 2, 3 | 1 · I | h1 | h26 qeq h8 | h8 | **h8** |
| 4 | 2 · A | h1 | h25 qeq h27 | h27 | **h1** |

Die Kennungen gelten jeweils nur innerhalb einer MRS. In I stehen *sagen* und die Grundrelation gemeinsam unter *nicht*. In A teilt die Grundrelation das Label der Negation und liegt damit ausserhalb ihres Arguments. Die Negation erfasst in keiner der beiden Analysen die Frage als Sprechakt.

**Grenze der Interpretation.** Die GG modelliert die Grundrelation hier als Modifikator eines Ereignisses. Sie hat kein eigenes Skopusargument für den ganzen verneinten Sachverhalt. Die beiden deutschen Umschreibungen sind daher Interpretationsvorschläge. Man kann aus den Graphen weder zwei vollständig ausbuchstabierte logische Formeln noch die Akzeptabilität einer bestimmten Antwort ablesen. Auch `focus_d_rel` unterscheidet die Gruppen nicht. Der Parser kennt die gesprochene Betonung nicht.

**Kontrollierter Vergleich.** In einer Kopie jeder MRS aus Gruppe 1 erhielt ausschliesslich das Label von `_cause_a_rel` den Wert des Negationslabels. Danach waren alle drei Graphen nach dem [kanonischen Vergleich des Explorers](https://github.com/Sprengmeister-dev/ace/blob/9367fbcee1081ce78177910292e78a041b3bf7b6/explorer/mrs_groups.py) identisch mit Gruppe 2. Die Prüfung behält u. a. Rollen, Variableneigenschaften, Fokus und Skopusbeschränkungen bei. Sie ignoriert Bezeichnerwahl, Reihenfolge und Zeichenpositionen. Es wurde kein Parserergebnis für den Einsatz in der App umgeschrieben.

## Was die Literatur stützt

- [Kawamura 2007, *Some Interactions of Focus and Focus Sensitive Elements*, S. 187](https://dspace.sunyconnect.suny.edu/server/api/core/bitstreams/8ee3214a-3e14-4c4a-bdca-4c36117edd84/content#page=199) diskutiert auf einen Hinweis von Richard K. Larson genau den entscheidenden Kontrast für eine englische Frage nach Marys Weggehen. Einmal blieb Mary und der Grund ist gesucht. Einmal ging sie und ein Grund dafür soll ausgeschlossen werden. Die Autorin berichtet schwankende Urteile und lässt die Frage offen. Das liefert eine unabhängige Motivation für die zweite Hypothese. Die Übertragung aufs Deutsche bleibt zu prüfen.
- [Catasso 2021, *Is German warum so special after all?*, S. 136–137](https://doi.org/10.1515/9783110675160-005) setzt deutsches *warum* in seiner syntaktischen Analyse oberhalb der Negation an. Er kontrastiert die gewöhnliche Stellung einer Begründung vor *nicht* mit der markierten Folge *nicht wegen einer Erkältung*. Das spricht für Vorsicht bei der inneren Lesart. Die explizite Präpositionalphrase liefert keinen direkten Nachweis für vorangestelltes *warum*.
- [Beltrame, Krieger, Chesi & Kaiser 2025, *Focus and negation in Italian and German why-questions*, Beispiele 25–26 und 35, Tabelle 3](https://doi.org/10.16995/glossa.11125) untersuchen experimentell, welche Alternativen zu einer Frage passen. Enger Fokus verändert diese Alternativen auch bei Negation. Bei breitem Fokus und Negation kommen unter anderem Kontraste zum ganzen Satz und zum Subjekt vor. Die Untersuchung trennt die beiden hier vorgeschlagenen Motivdeutungen nicht direkt.
- [Crysmann 2004, *Underspecification of Intersective Modifier Attachment*, Abschnitte 2 und 4.1](https://doi.org/10.21248/hpsg.2004.21) motiviert die Unterscheidung zwischen variierender syntaktischer Anbindung und semantisch wirksamen Skopusunterschieden. Im vorliegenden Fall rechtfertigt der Graphvergleich die Bündelung der ersten drei Bäume. Das zusätzliche Zusammenlegen beider Gruppen würde eine in der GG kodierte Unterscheidung verbergen.

## Kontrollserie

Der [Versuchsplan](studie.py) kombiniert acht Verb- und Ergänzungsmuster, vier Tempora, direkte und eingebettete Fragen sowie positive und verneinte Formen. Das ergibt 128 Tests. Dazu kommen [43 weitere Kontrollen](Kontraste.tsv). Die letzten beiden Kontrollen stammen aus [Beltrame et al., Beispiel 25a](https://doi.org/10.16995/glossa.11125) und [Jędrzejowski, Beispiel mit dem Reifenwechsel](https://www.lukasz-jedrzejowski.eu/wp-content/uploads/2018/04/why_prefinal.pdf#page=10).

GG 1314 lieferte für 152 von 171 Eingaben eine Analyse, insgesamt 558 Bäume und 272 satzweise gezählte MRS-Gruppen. Im Kern wurden 112 von 128 Sätzen analysiert. Alle 16 Ausfälle betreffen das Muster *sie fragt ihn* mit und ohne Negation. Auch zwei weitere Kontrollen mit *fragen* und «Warum nicht?» blieben ohne Analyse. Daraus folgt kein Urteil über ihre Grammatikalität.

### Verneinte Kernfälle

Jede Zeile umfasst 16 Eingaben, davon 14 mit Analyse. Die Auswertung dieser Tabelle lässt unabhängige Vollverblesarten von *haben* beiseite. Die Gesamtzahlen oben schliessen sie ein.

| Form | Tempora | nur A | nur I | A und I | ohne Analyse |
|---|---|---:|---:|---:|---:|
| Direkte Frage | Präsens, Präteritum | 14 | 0 | 0 | 2 |
| Eingebettete Frage | Präsens, Präteritum | 0 | 14 | 0 | 2 |
| Direkte Frage | Perfekt, Plusquamperfekt | 0 | 0 | 14 | 2 |
| Eingebettete Frage | Perfekt, Plusquamperfekt | 0 | 0 | 14 | 2 |

In allen 28 analysierbaren verneinten Kernfällen der beiden zusammengesetzten Tempora fand sich mindestens ein Paar, das sich nur im Label der Grundrelation unterscheidet. Bereits GG 1311 zeigt dieselbe Verteilung der vier Zeilen. Beim Zielsatz kommt dort eine eigenständige Vollverbanalyse von *haben* hinzu. [Einzelvergleich aller 64 Eingaben](Vergleich.tsv)

Die stärkste Gegenprobe ist «Ich frage mich, warum du es mir nicht sagst.» Hier liefert GG 1314 nur I. Im direkten «Warum sagst du es mir nicht?» liefert sie nur A. Für einen entsprechenden Wechsel der gemeinten Frage gibt es bei neutralem Kontext keinen ersichtlichen Grund. Die Verteilung hängt offensichtlich von der Konstruktion ab. Sie belegt für sich allein keine kontextabhängige Wahl zwischen Motiven. Eine globale Löschung von I würde 14 von 56 bisher analysierbaren verneinten Kernfällen vollständig verlieren. Diese Quote gilt nur für den Versuchsplan.

### Weitere Kontrollen

| Eingabe | Bäume / Gruppen | Befund |
|---|---:|---|
| Warum hast du es mir gesagt? | 2 / 1 | Ohne Negation fällt der Kontrast weg. |
| Wieso / weshalb / weswegen hast du es mir nicht gesagt? | je 4 / 2 | Das Muster ist nicht auf *warum* beschränkt. |
| Warum wirst du es mir nicht sagen? | 4 / 2 | A und I auch im Futur |
| Warum wurde es mir nicht gesagt? | 4 / 2 | A und I auch im Passiv |
| Warum rufst du mich nicht an? | 1 / 1 | Nur I trotz direkter Präsensfrage mit Verbpartikel |
| Warum hast du es nicht mir gesagt? | 4 / 2 | I und eine Variante mit eigener Konstituentennegation |
| Warum musst du es mir nicht sagen? | 4 / 4 | Zusätzliche Skopusebenen verhindern den einfachen Paarvergleich. |

In den [Rohdaten](GG1314.tsv) steht A für die äussere und I für die innere Position relativ zu genau einer Satznegation. P bezeichnet eine Grundrelation ohne die beiden geprüften Negationsprädikate, K eine mit `_neg_x_rel` und ohne `_neg_a_rel`. X erfasst alles, was der einfache Test nicht eindeutig zuordnet. Die Spalte *nicht* gibt an, ob das Wort irgendwo in der Eingabe vorkommt. Die Klassifikation ist kein allgemeiner Skopusauflöser.

## Warum gerade diese vier Bäume?

Die einschlägigen Einträge stehen in [lexicon.tdl](../../lexicon.tdl) bei `warum-whq` und `nicht-ptkneg`. Die Regeln finden sich in [schemata.tdl](../../schemata.tdl) und [rule-types.tdl](../../rule-types.tdl). Für das Verständnis genügen drei Schritte, von der verbalen Basis zur vollständigen Phrase gelesen.

- **W** · `isect-slash-intro-vfin` führt die offene Abhängigkeit für den vorangestellten Modifikator ein. Es geht um die Stelle seiner Interpretation, nicht um seine sichtbare Position am Satzanfang.
- **N** · `scop-h` verbindet den verbalen Ausdruck mit *nicht*.
- **E** · `eps-vcomp-0` bildet eine weitere Projektion für die Verbindung mit dem vorangestellten Hilfsverb.

| Baum | Abfolge von unten nach oben | Ergebnis |
|---|---|---|
| 1 | E → W → N | I |
| 2 | W → E → N | I |
| 3 | W → N → E | I |
| 4 | N → E → W | A |

Die Regel `adj-slash-intro-rule-final` verlangt einen noch unmodifizierten Eingang. Nach N ist diese Bedingung zunächst verletzt. Bei E wird der Modifikationsstatus der Tochter nicht zwingend an die Mutter weitergereicht. Dadurch kann W oberhalb von E wieder ansetzen. Im einfachen eingebetteten Satz fehlt dieser Zwischenschritt. Bei finitem Vollverb in der linken Satzklammer ohne rechte Klammer greifen andere Regeln, darunter `isect-slash-intro-vini`, `v-scop` und `v1-term-scop`. Die genaue Reihenfolge sämtlicher Schritte für den Zielsatz steht in [Zielsatz.jsonl](Zielsatz.jsonl).

### Zwei Gegenversuche an separaten Testgrammatiken

| Variante | Zielsatz, Bäume / Gruppen | Zielsatz, Position | Alle Tests, Bäume / Gruppen | Analysierte Eingaben |
|---|---:|---|---:|---:|
| GG 1314 | 4 / 2 | I und A | 558 / 272 | 152 |
| [F](intervention.py#L17-L23) · Lockerung bei W | 6 / 2 | I und A | 767 / 301 | 152 |
| [E](intervention.py#L24-L29) · Status bei E durchreichen | 3 / 1 | nur I | 507 / 229 | 152 |

In **F** wird allein `unmodified` durch `modifiable` für den Eingang der finalen Extraktionsregel ersetzt. Wie vorhergesagt erhält auch «Ich frage mich, warum du es mir nicht sagst.» die äussere Variante. Im Gesamttest entstehen 29 zusätzliche Gruppen. In **E** müssen Mutter und Tochter bei `eps-vcomp-0` denselben Wert für `ADJUNCTION` tragen. Das entfernt beim Zielsatz genau den vierten Baum und damit die naheliegende Analyse. Insgesamt gehen 43 Gruppen verloren. Gleiche Satzabdeckung kann also einen erheblichen Verlust an Interpretationen verdecken.

Diese Versuche belegen einen Mechanismus in der GG. Sie entscheiden nicht, ob Sprecher die markierte Deutung akzeptieren. Keine der beiden Änderungen ist für die produktive Grammatik empfohlen.

## Wie liesse sich die Deutung empirisch entscheiden?

Eine Suche in 33 046 lokal vorliegenden Sätzen aus [UD German GSD](https://universaldependencies.org/treebanks/de_gsd/index.html) und [UD German HDT](https://universaldependencies.org/treebanks/de_hdt/index.html) ergab 44 Sätze mit einem der vier Fragewörter. 14 enthielten auch *nicht*. In sechs davon hatten beide Ausdrücke denselben unmittelbaren syntaktischen Kopf. Das ist ein Suchkriterium, keine Skopusannotation. Diese Daten ergeben keine belastbare Häufigkeit für die beiden Deutungen. [Treffer mit Satz-IDs](Korpus.tsv) · [Teilmengen und Prüfsummen](Korpus.txt)

Bei der Durchsicht dieser sechs Belege fand ich keinen eindeutigen Fall, in dem ein Motiv für eine feststehende Handlung ausgeschlossen werden soll. Zwei Belege enthalten rhetorische Fragen mit *sollen* (train-s1869, hdt-s108231). Ein weiterer fragt, weshalb eine Möglichkeit ungenutzt blieb (hdt-s102648). Diese kleine und heterogene Auswahl kann die kontrastive Deutung weder bestätigen noch ausschliessen.

**Prüfbare Vorhersage.** Bleibt die Mitteilung aus, sind ohnehin alle Kandidaten als Motive einer tatsächlich erfolgten Mitteilung ausgeschlossen. Erst bei gesicherter Mitteilung und einer begrenzten Menge strittiger Motive liefert die Suche nach dem ausgeschlossenen Grund eine informative Antwort. Das macht den zweiten Kontext zum trennschärferen Test.

Ein noch ausstehender Hörversuch könnte denselben Satz mit zwei Kontexten (Mitteilung geschehen oder ausgeblieben) und zwei Betonungen (neutral oder Kontrastakzent auf *nicht*) kombinieren. Die Versuchspersonen hören pro Item nur eine der vier Bedingungen. Reihenfolge und Zuordnung werden über Personen und verschiedene Verben hinweg ausbalanciert. Zuerst beurteilen sie die Natürlichkeit und geben eine freie Antwort. Erst danach wählen sie zwischen einer Erklärung für das Ausbleiben, dem Ausschluss eines Motivs und «Frage passt nicht». Eine ausdrücklich formulierte Motivfrage dient als positive Kontrolle. Eine Antwort wie «Aber du weisst doch, dass ich es dir gesagt habe!» zählt als Zurückweisung der Voraussetzung.

Für I spräche, wenn verschiedene Sprecher im Mitteilungskontext den unveränderten Satz natürlich finden und spontan ein Motiv ausschliessen. Wird nur die explizite Kontrollfrage akzeptiert, spricht das für eine erzwungene Umdeutung des Originals. **Es wurden keine Versuchspersonen befragt.**

## Empfehlung für GG und Explorer

1. Die beiden MRS-Gruppen getrennt behalten. Die drei Varianten der ersten Gruppe können wie bisher gebündelt werden.
2. Bei neutralen Fragen dieser Art die äussere Variante zuerst anzeigen, sofern ein ansonsten identisches Paar vorliegt. Dafür muss der unten beschriebene Vergleich nach Änderung eines einzigen Labels erfolgreich sein. Eine solche Präferenz sollte umkehrbar bleiben. Sie ist hier nicht implementiert.
3. Als nächsten grammatischen Forschungsgegenstand die fehlende äussere Analyse im einfachen eingebetteten Satz untersuchen. Dabei auch prüfen, wie sich der Grund für einen **negativen Sachverhalt** expliziter repräsentieren lässt. Die beiden pauschalen Regeländerungen scheiden als unmittelbare Lösung aus.

## Reproduktion

Getestet mit ACE 0.9.34 aus dem [ACE-Fork bei `9367fbc`](https://github.com/Sprengmeister-dev/ace/tree/9367fbcee1081ce78177910292e78a041b3bf7b6), GG 1314 bei `b3a7cdd` und GG 1311 bei `6e0d2e4`. Die genauen GG-Revisionen sind in [intervention.py](intervention.py) festgelegt. ACE erhält pro Eingabe ein Limit von 501 Bäumen und 15 Sekunden. In den ausgewerteten Durchläufen wurde kein entsprechender Abbruch gemeldet. Die beiden Basistabellen liessen sich aus den Git-Archiven erneut reproduzieren.

Voraussetzungen sind Python 3, Git mit beiden GG-Revisionen im lokalen Verlauf und der oben verlinkte ACE-Fork mit dem kompilierten Parser unter `build/ace`. Die Befehle im Hauptverzeichnis der GG ausführen. Falls der ACE-Fork in einem anderen Verzeichnis liegt, den Pfad in der ersten Zeile anpassen.

```sh
export ACE_REPO="$PWD/../ace"
python3 docs/warum/intervention.py
python3 docs/warum/auswertung.py > build/warum/Auswertung.txt
diff -u docs/warum/Vergleich.tsv build/warum/Vergleich.tsv
```

Der erste Python-Aufruf kompiliert vier temporäre Grammatiken aus Git-Archiven. Unter `build/warum/` entstehen die Tabellen, die vollständigen Parserbelege und beide experimentellen Änderungen als Diff. Der zweite Aufruf wertet die Belege aus. Die Ergebnisse im vorliegenden Ordner bleiben dabei unverändert.

Die separate Korpusprüfung benötigt drei CoNLL-U-Dateien in `$ACE_REPO/build/coverage/`. Für German GSD sind dies die Trainingsdaten als `gsd-train.conllu` und die Entwicklungsdaten als `gsd.conllu`. Für German HDT sind es die Entwicklungsdaten als `hdt.conllu`. Die [Prüfsummen](Korpus.txt) identifizieren die verwendeten Dateistände. Die Korpusdateien selbst sind nicht Teil dieses Berichts.

```sh
python3 docs/warum/korpus.py > build/warum/Korpus.txt
diff -u docs/warum/Korpus.txt build/warum/Korpus.txt
```

[Auswertung mit Prüfungen](auswertung.py) · [Ergebnisprotokoll](Auswertung.txt) · [Korpussuche](korpus.py) · [Rohdaten GG 1311](GG1311.tsv) · [Test F](F.tsv) · [Test E](E.tsv)

Der Paarvergleich in `auswertung.py` ändert probeweise genau ein Relationslabel in einer Kopie. Eine Paarung gilt nur dann als belegt, wenn der kanonische Graph anschliessend vollständig mit einem tatsächlich geparsten Gegenstück desselben Satzes übereinstimmt.
