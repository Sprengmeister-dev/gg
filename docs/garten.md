# Wer spielt im Garten?

Entwicklungsstand nach GG 1322, 15. Dezember 2026. Patch 23 im ACE-Fork.

*Die Kinder spielen im Garten.* hatte vier Ableitungen mit drei verschiedenen semantischen Strukturen (MRS). Die verbleibende Analyse verbindet die Kinder als Subjekt mit dem Spielereignis und lokalisiert dieses Ereignis im Garten. Die beiden Ursachen der Mehrdeutigkeit verlangen verschiedene Lösungen.

## Wo gehört die Ortsangabe hin?

Die reguläre Modifikation über `h-isect` und die Auslagerung über `h-extra-isect` lieferten dieselbe MRS. Die Stellung nach dem finiten Verb allein belegt im Verbzweitsatz noch kein Nachfeld.

[Crysmann zur Relativsatzextraposition](https://www.dfki.de/fileadmin/user_upload/import/3558_bc.pdf) motiviert die Kontrolle konkurrierender Ableitungen in der deutschen HPSG. Die Übertragung auf Präpositionalgruppen ist ein eigener Vorschlag. Die [lokale Bedingung für *nach*](fragen-anbindung.md) sitzt jetzt auf den Kopftypen `adj-or-verb-mod-prep-head` und `comp-prep-head`. Das Ergebnis der lexikalischen Konversion zum Verbmodifikator erbt die Bedingung unmittelbar. An einer unmarkierten Grenze mit lokalem Anschluss blockiert `--PP-EXTRA -` die konkurrierende Auslagerung über `pp-extra-site`.

Die Grenze ist entscheidend. In *Die Kinder spielen, im Garten.* trennt ein Komma den Nachtrag ab. In *Die Kinder haben gespielt im Garten.* steht die PP hinter dem Partizip. Beide erlauben weiterhin eine Auslagerung. Auch die beiden Anbindungen von *mit dem Fernglas* an ein Nomen oder ein Ereignis bleiben verfügbar. Die Regel beseitigt nicht jede Mehrfachableitung im Nachfeld.

## Wann steht ein Relativsatz allein?

Das transitive *spielen* erlaubt die Lesart einer gespielten Rolle. In *Ich kenne die Schauspieler, die Kinder spielen* können die Schauspieler Kinder darstellen. In *Ich kenne die Spiele, die Kinder im Garten spielen* sind die Kinder die Spielenden. Beide Rollenverteilungen sind syntaktisch möglich. Im isolierten Gartensatz musste GG dafür allerdings *die* als Relativpronomen lesen und den gesamten Relativsatz als eigenständige Nominalgruppe ausgeben.

[Fuß und Grewendorf zu freien Relativsätzen mit d-Pronomen](https://staff.germanistik.rub.de/eric-fuss/wp-content/uploads/sites/131/2019/12/GGSFreiburgHANDOUTKurz.pdf) untersuchen die Bedingungen solcher Konstruktionen. Vgl. auch die [Darstellung freier Relativsätze beim IDS](https://grammis.ids-mannheim.de/progr%40mm/6890). Ein generelles Verbot würde auch *Den ich liebe, kenne ich.* treffen.

GG markiert d-Relativpronomen vom Typ `d-relative-np-le` und teilt `RESTR-COLL.EMBEDDED-ONLY` über `rel-clause` und `rel-clause-proj`. Der Marker endet an der Projektion. Einbettung und die Verwendung als Attribut bleiben möglich. Die eigene Wurzel `fragment-d-relative` lizenziert eine Kurzantwort wie *Die ich meine.*

Die folgende Präferenz ist eine Entscheidung für das Parsen ohne Dialogkontext. Der ACE-Fork liefert diese Kurzantworten nur, wenn nach dem Entpacken keine reguläre Analyse erfolgreich ist. Auch eine andere reguläre Fragmentwurzel kann dabei Vorrang haben. Wer gezielt nach einer im Kontext plausiblen Kurzantwort sucht, kann mit `-r fragment-d-relative` beide Gartensatz-Fragmente abrufen. Für alle Alternativen zusammen gilt

```sh
echo 'Die Kinder spielen im Garten.' | ace -g gg.dat -r 'utterance-v-scnd utterance-non-v utterance-turn-seq utterance-coord utterance-int-clause fragment-d-relative'
```

Ältere ACE-Binaries ohne `fallback-parsing-roots` benötigen die explizite Wurzelauswahl für diese Kurzantworten. Im Explorer beschränkt **Nur Sätze** die Wurzeln auf `utterance-v-scnd`, `utterance-turn-seq` und `utterance-coord`. Damit entfallen auch isolierte eingebettete Fragesätze. Die Einstellung prüft die Wurzelkategorie, keine allgemeine kommunikative Vollständigkeit. Die strenge Zeichensetzung bleibt aktiv.

## Prüfung

Die [Messwerte](garten.tsv) enthalten 182 verschiedene Eingaben einschließlich Negativkontrollen. Verglichen wurden GG 1322 und der Entwicklungsstand mit demselben nativen Parser. Die Zahl der Ableitungen sank von 1110 auf 1001, die Summe der MRS-Gruppen pro Eingabe von 768 auf 714. Die Gruppierung berücksichtigt Textspannen und abstrahiert von Variablennamen. Für jede weggefallene Gruppe hatte die untersuchte Ableitung eine selbständige Wurzel `rel-clause-proj`. Keine Eingabe verlor ihre letzte Analyse. Dies ist eine gezielte Stichprobe, keine Garantie für alle deutschen Sätze.

[Die Regressionstests](../tests/attachment_roots.py) prüfen unter anderem die semantischen Argumente des Gartensatzes und die Struktur von Nachträgen und Relativsätzen. Der ACE-Fork prüft zusätzlich die Ausweichwurzel, die Begrenzung auf eine Analyse, Eingabefolgen und die Merkmalsabfrage in beiden Schalterstellungen.
