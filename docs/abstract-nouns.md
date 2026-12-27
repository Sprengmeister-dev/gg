# Freie artikellose Abstrakta

## Warum zuerst acht?

[GG 1333](abstract-case.md) untersuchte eine eng umrissene Klasse von
Belastungen, von *Druck* bis *Nachfragedruck*. Die acht Einträge teilen
Selektionsbedingungen. Diese Bedingungen auf *Wissen*, *Trauer* oder
*Gerechtigkeit* zu vererben würde etwa die Verbwahl verfälschen.

## Linguistische Entscheidung

Die [IDS-Grammatik zum Nomen](https://grammis.ids-mannheim.de/progr%40mm/5229)
und der [IDS-Eintrag zu Stoffnamen](https://grammis.ids-mannheim.de/terms/view/248)
motivieren die Unterscheidung zwischen abstraktem Bezug und Zählbarkeit.
Für die Analyse nach Lesarten siehe [Möhrs, Kap. 8.2](https://ids-pub.bsz-bw.de/files/5854/Moehrs_Druckversion_Final_Hardcover-2.pdf#page=109).
Die spezifische Umsetzung und die Auswahl der Einträge sind Hypothesen der GG.

*Er besitzt Wissen* bezeichnet keine einzelne Einheit. *Er trifft eine
Entscheidung* bezeichnet im gewöhnlichen Gebrauch einen einzelnen Akt.
Beide Nomina sind abstrakt. Nur das erste erhält hier die freie artikellose
Verwendung. Pluralfähigkeit ist kein Ausschlussgrund. Neben *Rassismus*
ist auch *Rassismen* möglich. Umgekehrt beweist ein fehlender Plural im
Wörterbuch noch keine Artikelfreiheit.

[Präposition-Nomen-Konstruktionen nach Kiss](https://ids-pub.bsz-bw.de/files/8205/Kiss_Bedingungen_fuer_den_Wegfall_eines_Artikels_2011.pdf#page=1)
liefern für sich genommen keine Evidenz für freie Argumente. *Unter Beteiligung
des Bundes* bleibt in der [spezifischen Konstruktion](pnc.md). Eine probeweise
Umklassifizierung blockierte dort die Selektion des Nomens.

## Lexikon und Reproduktion

Das [Inventar](../scripts/abstracts.tsv) enthielt bei Einführung 3.083 zusätzliche Paare aus
Lemma und Prädikat. 773 stammten aus dem GG-Hauptlexikon, drei aus dem
Supplement und 2.307 aus dem [Wiktionary-Bestand](wiktionary.md)
(deutsches Wiktionary über Kaikki). Für die übernommenen Wiktionary-Daten
im Inventar gelten dieselbe [Zuschreibung](wiktionary.md) und
[CC BY-SA 4.0](https://creativecommons.org/licenses/by-sa/4.0/).
Die Liste verknüpft die ausgewählten Lemmata mit ihren GG-Prädikaten.
Die Spalte evidence hält den Auswahlgrund fest.

| Gruppe | Anzahl | Indizien |
| --- | ---: | --- |
| quality-sg | 865 | Singularparadigma und Eigenschaftsbildung wie -heit, -keit, -ität |
| quality-def | 362 | Eigenschaftsbildung und passende Sorte oder Definition |
| quality-gg | 148 | Eigenschaftsbildung und GG-Eigenschaftssorte |
| state-sg | 704 | Singularparadigma und ausgewählte Wortfamilien für Zustände, Gefühle und Strömungen |
| state-def | 110 | Singularparadigma und passende Bedeutungsangabe |
| field-sg | 446 | Fach- und Disziplinbezeichnungen mit Singularparadigma |
| native-sg | 133 | GG-Sorte und Singularparadigma |
| disposition | 135 | Ausgewählte Familien wie -bereitschaft und -fähigkeit |
| review | 180 | Einzeln ergänzte Kandidaten einschließlich Korpusbelegen |

Die Vorauswahl bevorzugt eindeutige Zuordnungen. Konkurrierende Bedeutungen
und zählbare Bildungen wie *Universität*, *Mehrheit* oder *Gelegenheit*
sprechen gegen eine automatische Aufnahme. Die Familien wurden heuristisch
ausgewertet. Es liegt keine Einzelstudie zu jedem Wort vor. Für Erweiterungen
ist das Inventar maßgeblich. Der [Generator](../scripts/wiktionary.py)
prüft Lemma, Prädikat und Ausgangstyp. Kein Suffix schaltet im Parser die
Artikellosigkeit frei. Neue Einträge im Hauptlexikon oder Supplement sind
zusätzlich direkt in der jeweiligen TDL-Datei zu typisieren.

Der [Nachrichtenausbau](news-coverage.md#flexion-von-herz-und-freie-singularlesarten)
erweitert das Inventar auf 3.113 Paare, davon 803 im Hauptlexikon.
Vier zusätzliche Nomen mit freier und zugleich konstruktionsgebundener
Lesart werden separat als `pnc-alternating-noun-le` geprüft.

## HPSG-Analyse

Der Typ `abstract-common-noun-le` erlaubt einen optionalen Spezifikator.
Die vorhandene Regel `empty-det-sg` bindet die nominale Variable über
`udef_q_rel` und dessen Restriktor. Das Nomen behält seine semantische
Sorte und seine Flexionsklasse, soweit diese korrekt spezifiziert waren.
Die acht Belastungslesarten behalten ihre eigene Regel.

Kasus ergibt sich aus Rektion und Kongruenz. Nur beim neuen Typ wird
`--ABSTRACT-MOD` am Spezifikator mit `--GEN-MOD` am morphologischen Kasus
identifiziert. Beim leeren Spezifikator muss die tatsächliche Modifikation
damit vereinbar sein. So gelingt *wegen großen Vertrauens*. Der Ausschluss
von *wegen Vertrauens* ist eine konservative Annäherung an die
[Genitivregel](https://grammis.ids-mannheim.de/korpusgrammatik/5052).
Lexikalisierte Ausnahmen bedürfen eigener Evidenz.
`--DIRECT-PNC -` sperrt eine konkurrierende Direktanbindung an Präpositionen.

Die Flexion wurde bei unvollständigen Paradigmen korrigiert, unter anderem
bei *Wille – Willen* und *Vertrauen*. Bei invarianten Formen markiert
`--BASE-AGR` die zur Grundform passende Kongruenz. Nur explizit als
`nclass-ismus` eingetragene Stämme erhalten den zusätzlichen Plural auf
*-ismen*. Die Regel erzeugt kein allgemeines Pluralparadigma für *-ismus*.

## Evaluation

[Regression](../tests/abstract_nouns.py) prüft die Deckung von Inventar
und TDL. In *X ist wichtig* muss genau eine Analyse das erwartete nominale
Prädikat mit passender Quantifikation enthalten. Homonyme können andere
Analysen liefern. Im vorherigen Image GG 1333 bestanden null der 3.083
Zielprüfungen, obwohl 17 Sätze andere Analysen erhielten. Weitere 54 Fälle
prüfen Vorfeld, Rektion, Argumentbindung, Flexion, Determination und Fehlformen.

Für eine gezielte Diagnose auf den lokal vorhandenen UD-Daten aus
[GSD](https://github.com/UniversalDependencies/UD_German-GSD) und
[HDT](https://github.com/UniversalDependencies/UD_German-HDT) dient folgender Aufruf.

```sh
python3 scripts/abstract_audit.py gsd-train.conllu gsd.conllu hdt.conllu > candidates.txt
ace -g gg.dat -r 'utterance-v-scnd utterance-turn-seq utterance-coord' -T -n 1 \
    --timeout 15 --max-chart-megabytes 1600 --max-unpack-megabytes 2000 < candidates.txt
```

Der Filter sucht kurze finite Sätze bis 15 Tokens mit mutmaßlich artikellosem
Singularargument. Von 25 Treffern hatten zuvor drei und danach 15 eine Analyse.
Alle drei bisherigen Treffer blieben erhalten. In allen zwölf hinzugekommenen
Sätzen enthält die erste Analyse mindestens ein passend quantifiziertes
Inventarprädikat, etwa bei *Rache üben* und *Gültigkeit haben*.
Die Stichprobe umfasst Entwicklungsmaterial und mögliche Annotationsfehler.
Sie misst weder die Abdeckung im Gesamtkorpus noch die Korrektheit des
gesamten Baums. Insbesondere kann ein gemeinsames Lexikonprädikat zählbare
und unzählbare Verwendungen zusammenfassen. Die Tests schließen unplausible
Kombinationen außerhalb der geprüften Kontexte nicht aus.
