# Warum aus zwei parallelen Teilsätzen 969 Analysen wurden

GG 1320, 14. Dezember 2026. Vergleich mit GG 1319. Die Zahlen beziehen sich auf ACE mit strikter Interpunktion und Grossschreibung.

> Ich glaube, dass Karl für die große und Maria glaubt, dass Heinz für die kleine Lösung eintritt.

Die [Analyse des gemeinsamen rechten Randes](coord-series.md) liefert genau einmal die erwartete Struktur. Ich glaube, dass Karl für die grosse Lösung eintritt. Maria glaubt, dass Heinz für die kleine Lösung eintritt. Beide Teilsätze nutzen das ausgesprochene *Lösung eintritt*. Sie beziehen sich auf zwei Lösungen und zwei Ereignisse.

Der [Folgeversuch mit Pronomen](pronouns.md) untersucht die verbleibenden freien *dass*-Sätze.

## Wo die Mehrdeutigkeit entsteht

In 924 der 969 alten Ableitungen hatte das zweite *glaubt* ein nominales Akkusativobjekt. Der Parser konnte *Maria* mit einer anderen Gruppe koordinieren und als Teil des geglaubten Inhalts ausgeben. Der folgende *dass*-Satz wurde frei angeschlossen. In 528 Ableitungen trat zusätzlich oder unabhängig ein unbegründeter Genitiv auf, etwa *[Heinz für die] kleine Lösung*. Diese Mengen überschneiden sich.

| Stand im Versuch | Ableitungen | MRS-Gruppen |
| --- | ---: | ---: |
| GG 1319 | 969 | 419 |
| Inhalt von *glauben* eingeschränkt und Possessivmarkierung erhalten | 21 | 11 |
| Lokale Komplementsätze direkt angebunden | 11 | 11 |
| Ereignislesart von *eintreten* eingeschränkt, neuer Gesamtstand | 7 | 7 |

Die Zahlen messen Ableitungen und Gruppen strukturell gleicher semantischer Repräsentationen. Auch zwei verschiedene Repräsentationen können unplausibel sein. Insbesondere ergeben die sechs übrigen Analysen alternative Zuordnungen der *für*-Gruppen, etwa *Karl [für die große und Maria] glaubt …*. Der Explorer bevorzugt die parallele Struktur, wenn die Ableitung eine kombinierte Teilung ausweist und die MRS die zugehörigen Prädikate verknüpft. Die ursprünglichen ACE-Ränge bleiben abrufbar. Beim Beispielsatz wandert die Zielanalyse von ACE-Rang 45 auf 3 und in der Standardansicht auf Platz 1.

## Was die Grammatik unterscheidet

**Quelle, Inhalt und Prädikation.** In *Ich glaube dem Mann die Geschichte* bezeichnet der Dativ die Quelle, der Akkusativ den Inhalt. Auch ein Satz kann diesen Inhalt liefern, etwa in *Ich glaube ihm, dass er kommt*. Grundlage sind [E-VALBU, glauben 2](https://grammis.ids-mannheim.de/verbs/view/400667/2) und [glauben 1, insbesondere die Beispiele 10–14](https://grammis.ids-mannheim.de/verbs/view/400667/1).

*Ich glaubte den Mann tot* hat eine andere Struktur. Wer tot sein soll, ist der Mann. Geglaubt wird der ganze Sachverhalt. Die GG modelliert diese verkürzte Prädikation als Objektanhebung. Das Adjektiv teilt sein erstes Argument mit dem Index der Akkusativ-NP. Das Inhaltsargument von *glauben* steht über eine qeq-Bedingung im Skopusbezug zum Prädikat. Das gilt analog für *Ich glaubte den Mann in Berlin*. Die lokale PP beschreibt den Aufenthaltsort des Mannes. Der neue PP-Rahmen umfasst zunächst *an, auf, bei, in, neben, vor* mit Dativ.

**Selektionsbedingungen.** Die Merkmale `--CLAIM` und `--OCCURRENCE` an der semantischen Sorte markieren Verträglichkeit mit einem geglaubten Inhalt bzw. einem eintretenden Ereignis. Die Sorte `human` schliesst beides aus. Nur die Bedeutung *geschehen* verlangt Letzteres. *Heinz tritt ein* und *Heinz tritt für die Lösung ein* bleiben möglich, ebenso *Der Fall tritt ein*. Zur Lesartentrennung siehe [Duden, eintreten](https://www.duden.de/rechtschreibung/eintreten). Die Verbote bei eindeutiger Personensorte sind eigene Modellannahmen für wörtliche Lesarten. Metonymische Verwendungen sind eine Grenze dieser Analyse.

Die nominale Koordination teilt nur die beiden Verträglichkeitswerte mit ihren Konjunkten. Deren Referenten und übrige Sorten bleiben unabhängig. Bei Ellipsen wird die Selektion des geglaubten Inhalts auch am zweiten und an weiteren Objekten geprüft. Unterspezifizierte Pronomen bleiben offen. *Sie* kann sich etwa auf eine Geschichte beziehen.

**Genitiv.** Ein nachgestellter Modifikator erhält in `h-isect` den Wert von `POSS-AFF` des Kopfes. Er kann einem Namen keine fehlende Genitivmarkierung verschaffen. *Peters Buch* und *Peter aus Berlin kommt* bleiben möglich. Zur besonderen Schreibung bei Namen auf s-Laut siehe das [amtliche Regelwerk](https://grammis.ids-mannheim.de/rechtschreibung/6212).

**Komplementsatz und Nachfeld.** Bei einem lokal verfügbaren verbinitialen Kopf nach Subjektanbindung, Subjektextraktion oder Komplementanbindung schliesst `--DIRECT-CP` die konkurrierende Extraposition eines direkt anschliessbaren ausgewählten *dass*- oder *ob*-Satzes aus. Die Markierung läuft weder über die rechte Verbklammer noch beliebig durch weitere Anbindungen. *Ich habe geglaubt, dass er kommt* behält die Extraposition. Die Normalform ist ein eigener Vorschlag. Zum Problem mehrfacher Ableitungen bei Extraposition in der GG vgl. [Crysmann, Relative Clause Extraposition in German](https://www.dfki.de/fileadmin/user_upload/import/3558_bc.pdf).

Für freies *dass* verlangt die Grammatik eine abgearbeitete Komplementliste und bei den markierten Valenzrahmen von *glauben* zusätzlich eine Modifikation des Bezugsausdrucks. Das erhält beispielsweise *Er glaubt ihr so sehr, dass er ihr alles gibt*. Die Modifikation ist ein struktureller Anhaltspunkt. Sie garantiert keine passende Folgebeziehung.

## Kontrollen und offene Fälle

| Beispiel | ACE vorher → nachher | MRS-Gruppen vorher → nachher |
| --- | ---: | ---: |
| Ausgangssatz mit *sie* und *er* anstelle von *Maria* und *Heinz* | 529 → 85 | 229 → 85 |
| Ich glaube, dass Karl den Kater füttert und Heinz den Hund. | 2 → 1 | 1 → 1 |
| Ich glaube, dass er morgen kommt. | 4 → 2 | 2 → 2 |
| Ich glaube, dass der Mann von der Frau mit dem Fernglas gesehen worden ist. | 24 → 12 | 7 → 7 |
| Die Tür wird von Peter mit dem Schlüssel geöffnet worden sein. | 10 → 8 | 8 → 6 |

Beim letzten Satz unterstellten beide ausgeschiedenen Ableitungen einen Genitiv *[Peter mit dem] Schlüssel*. Beim Pronomenbeispiel kombinieren 72 der 85 Ableitungen ein nominales Inhaltsobjekt mit freiem *dass*. Eine pauschale Sperre für Pronomen würde legitime Referenzen treffen. Der Inhaltssatz zu einem Nomen in *Ich glaube die Geschichte, dass er kommt* bleibt eine Lücke. Die frühere freie Anbindung entfällt. Auch *Sie glaubte sich in Sicherheit* bleibt ohne Analyse.

**Messverfahren.** Die beiden Grammatikstände wurden mit demselben nativen ACE ausgewertet. Für die Beispiele wurden bis zu 3’500 vollständige Ableitungen mit 12 Sekunden Zeitlimit und je 900 MB für Chart und Entpacken angefordert. Der Explorer gruppierte die MRS. Die [63 neuen Tests](../tests/ambiguity.py) prüfen unter anderem die Rollen der beiden Ereignisse, die Adjektivzuordnung, den Skopus und unzulässige Kasusrahmen. Ausführen mit [tests/regression.py](../tests/README.md).

Im Abdeckungstest mit 799 Sätzen aus UD German GSD und 800 aus HDT (Zufallsstartwert 1311, Originaltext) genügte eine vollständige Ableitung. Zeitüberschreitungen und Unterschiede wurden mit 15 Sekunden erneut geprüft. Von 1’599 Sätzen hatten vorher 431 und danach 430 mindestens eine Analyse. Einziger Verlust war HDT `hdt-s103740`. Alle vier alten Bäume interpretierten *Intel mit seiner* als Genitiv vor *Internet Exchange Architecture*. Eine korrekte Analyse des Firmennamens und der folgenden Wortgruppe fehlt weiterhin. Der Test misst Abdeckung, er bewertet die übrigen Bäume nicht einzeln.
