# Was die Pronomen mit den 85 Ableitungen zu tun haben

Folgeversuch zu [GG 1320](ambiguity.md), 14. Dezember 2026.

> Ich glaube, dass Karl für die große und sie glaubt, dass er für die kleine Lösung eintritt.

In der parallelen Lesart glaubt die erste Person etwas über Karl. Die mit *sie* bezeichnete Person glaubt etwas über den mit *er* bezeichneten Beteiligten. *Karl* und *er* sind die beiden Subjekte von *eintreten*. Die GG ergänzt beim ersten Teilsatz das gemeinsame Nomen und das Verb. Sie unterscheidet die beiden Lösungen und die beiden Ereignisse.

## Der Befund

| Rolle von *sie* in der Ableitung | GG 1320 | Nach der Änderung |
| --- | ---: | ---: |
| Subjekt von *glaubt* mit gemeinsamem rechten Rand | 1 | 1 |
| Teil einer *für*-Gruppe am Verb | 6 | 6 |
| Teil einer *für*-Gruppe am Namen *Karl* | 6 | 6 |
| Teil des geglaubten Inhalts im Akkusativ mit zusätzlichem freiem *dass* | 72 | 0 |
| **Insgesamt** | **85** | **13** |

In der letzten Zeile vor der Summe las ACE *die* als selbständiges Demonstrativpronomen und *große und sie* als Objekt von *glaubt*. Das Verb hatte damit seinen Inhalt schon bekommen. Die alte Grammatik konnte nun den zweiten *dass*-Satz als weitere Angabe hinzufügen. In einem Teil der Bäume genügte dafür die *für*-Gruppe. In anderen blieb nach der Verbindung von Verb und Argumenten offen, ob überhaupt eine geeignete Angabe vorlag.

Die zwölf Alternativen zur parallelen Struktur verbinden *die große und sie* unter *für*. Zwei mögliche Anbindungen der Präpositionalgruppe, zwei Numeri für *sie* im Akkusativ und drei Verwendungen von *eintreten* ergeben 2 × 2 × 3. Dabei kann *er* auch auf etwas wie *der Fall* zurückverweisen. Manche Kombinationen sind im Beispielsatz schwer vorstellbar. Die Anzahl der Ableitungen ist kein Urteil darüber, wie viele Bedeutungen Menschen hier tatsächlich unterscheiden. Der Explorer bevorzugt die parallele Struktur und hält die übrigen Analysen zugänglich.

## Grammatische Hypothese

Ein ausgewählter Inhaltssatz wie in *Er glaubt ihr nicht, dass sie kommt* folgt aus dem Valenzrahmen. Für einen zusätzlichen Folgesatz wie in *Er glaubt ihr so sehr, dass er ihr alles gibt* gibt es im übergeordneten Satz einen Hinweis auf den Grad. Vgl. [IDS zur Valenz von glauben](https://grammis.ids-mannheim.de/verbs/view/400667/2) und [IDS zu Konsekutivsätzen](https://grammis.ids-mannheim.de/systematische-grammatik/2103). Die [finale Verwendung](https://grammis.ids-mannheim.de/systematische-grammatik/2111) muss von der konsekutiven unterschieden werden. Die GG verwendet hier weiterhin den gemeinsamen Lexikoneintrag `dass-mod`.

Die Bedingung ist eine eigene, lokal begrenzte Hypothese für die markierten Lesarten von *glauben*. Die Literatur liefert die Unterscheidung der Konstruktionen. Die genaue Auswahl der zulässigen Modifikatoren ist eine Implementierungsentscheidung.

1. Die verbale Projektion beginnt bei den betroffenen finiten Formen und beim Partizip mit `--DASS-CUE −`. Subjekt, Komplemente, Umstellung und Skopusoperationen erhalten den bisherigen Wert.
2. Bei der Verbindung mit einem intersektiven Modifikator übernimmt die Mutter dessen Wert. Neutrale Modifikatoren teilen ihn über `MOD` mit ihrem Bezugswort. Deshalb können etwa eine Ortsangabe, ein Zeitadverb oder blosses *sehr* einen vorhandenen Hinweis weitertragen, aber keinen erzeugen. Bei *so* oder *dermaßen* bleibt die Lizenzierung möglich.
3. Der freie Anschluss prüft am semantischen Ereignis die Bedingungen für eine vollständige, modifizierte Projektion mit möglichem Auslöser. Der nur bei Bedarf verwendete Typ `free-dass-host` bündelt `--DASS-ADJ` und `--DASS-REQ`. Ausgewählte Inhaltssätze sowie *sodass* und *so dass* haben eigene Einträge.

Die Grammatik lässt die Referenz der Pronomen offen. *Ich glaube sie* kann sich auf eine Geschichte beziehen, *Ich glaube ihr* auf die Quelle. Auch *Er tritt ein* behält die räumliche und die Ereignislesart. Keine Regel erkennt bestimmte Namen, Wortfolgen oder ACE-Ränge.

## Kontrollen und Grenzen

Die [Tests](../tests/ambiguity.py) prüfen nun 94 Eingaben. Bei der geteilten Konstruktion prüfen sie zusätzlich anhand der Wortpositionen, ob die Pronomen die richtigen semantischen Argumente belegen. Eigennamen statt beider Pronomen ergeben weiter sieben Ableitungen. Mit *Partei* statt *Lösung* sinkt die Zahl ebenfalls von 85 auf 13. Mit angehängtem *weil er sie liebt* sinkt sie von 672 auf 96. Für diese Messung lief der native Parser direkt mit Obergrenze 3’500, oberhalb des Anzeigelimits der App.

Die Regel prüft eine strukturelle Voraussetzung. Ein offener Merkmalswert belegt noch keine tatsächliche Grad- oder Folgebeziehung. Seltene freie Anschlüsse an *glauben* ohne erkennbaren Auslöser können entfallen. Der Ansatz löst weder allgemeine Pronomenreferenz noch die Anbindung eines Inhaltssatzes an ein Nomen wie *Geschichte*. Die übrigen Verben behalten ihre bisherigen Möglichkeiten für freie *dass*-Sätze.

## Abdeckung und Darstellung

Beim erneuten Durchlauf der 1’599 Texte aus dem [Abdeckungstest](ambiguity.md) erhielten genau dieselben 430 Sätze wie bei GG 1320 mindestens eine Analyse. Der Durchlauf forderte eine Ableitung pro Text an und begrenzte Chart und Entpacken jeweils auf 900 MB. Im Zwischenversuch überschritt GSD `dev-s797` beim Entpacken diese Grenze knapp. Das bedarfsgesteuerte Merkmalsbündel hält den Satz im Budget. Die Abdeckungsprobe erkennt keine Verluste einzelner Lesarten innerhalb eines weiterhin analysierbaren Satzes.

Im kompakten und didaktischen Baum ersetzt der Explorer bei geteilter rechter Peripherie die technischen Zwischenknoten durch Gruppen mit ihrer Satzfunktion. *S · V ∅* bezeichnet den Teil mit Subjekt und Ergänzung, dessen Verb gemeinsam am rechten Rand steht. Der Knoten *V* ist nur einmal sichtbar. Die Merkmalsansicht greift auf die tatsächliche ACE-Kante für dieselbe Wortspanne zu. Die vollständige Regelansicht und der Vergleich zeigen die ursprüngliche Struktur.
