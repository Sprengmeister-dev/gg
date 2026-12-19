# Ich esse heute Abend sehr viel Rotkraut.

## Wann esse ich?

*Heute Abend* bildet eine Zeitangabe. Sie kann zusammen vor dem finiten Verb stehen, etwa in *Heute Abend esse ich sehr viel Rotkraut*. Die Regel `deictic-day-part-rule` verbindet ein Tagesadverb mit einem Tageszeitnomen im Singular. Der Eintrag des Nomens liefert die Klasse `day-part-rel`. Ein beliebiges Zeitnomen wie *Woche* reicht dafür nicht aus. Für die Tagesadverbien *vorgestern, gestern, heute, morgen, übermorgen* gibt es je eine Regelinstanz.

Die GG verwendet wie bei *Montag Vormittag* die Relation `unspec_mod_rel`. Ihr erstes Argument ist das Essensereignis, ihr zweites der Abend. Das Argument von *heute* ist derselbe Abend. Der unbestimmte Quantor bindet diesen Zeitabschnitt. Die Relation selbst lässt die Art des Bezugs offen. Die zeitliche Interpretation ergibt sich aus den beteiligten Prädikaten.

## Wie viel esse ich?

In *sehr viel Rotkraut* bezeichnet *viel* die Menge des Rotkrauts. *Sehr* verstärkt diese Mengenangabe. Der Test prüft deshalb, ob ARG1 von *sehr* mit ARG0 von *viel* übereinstimmt und ARG1 von *viel* dasselbe Objekt bezeichnet wie ARG2 von *essen*. Die Regel für die Kombination aus Gradpartikel und Determinierer gilt auch für *sehr wenig*. Das vorangestellte Objekt in *Sehr viel Rotkraut esse ich* prüft, dass die Gruppe eine Konstituente ist.

Die transitiven Einträge für *essen*, *fressen* und *trinken* lassen keine unmittelbare Intensivierung durch *sehr* zu. In *Er isst sehr gern Rotkraut* kann *sehr* weiterhin *gern* modifizieren. Ein unmittelbar an einen artikellosen Stoffnamen im Singular angrenzendes *viel* oder *wenig* wird bei der Verbindung mit dem Komplement als Determinierer analysiert. Die Beschränkung prüft den Rand der beiden Phrasen und die Sorte `food_subst_poly`. Sie trifft keine allgemeine Entscheidung über die Frequenzlesart bei getrennten Ausdrücken oder über Pluralformen. *Wenig* bleibt als Prädikativ in *Das ist wenig* verfügbar.

Die beiden aus dem deutschen Wiktionary importierten Bedeutungen von *Rotkraut* und *Blaukraut* als zubereitetes Gemüsegericht erhalten die Sorte `food` und die Stofflesart. Die abweichende Bedeutung von *Blaukraut* als Bezeichnung für Rotkohl bleibt unverändert. Der Importer und das erzeugte Lexikon enthalten dieselbe Änderung.

## Wo darf ein Komma stehen?

Die Regel `contiguous-mw-rule` verlangt, dass der erste Bestandteil ohne Satzzeichen endet. Das gilt für *heute Abend*, *sehr viel*, *sehr wenig*, *Anfang nächster Woche* und die Verbindung von Zahl und Einheit wie in *zehn Euro*. Der zusammengesetzte Determinierer darf auch selbst nicht mit einem Komma enden. Damit scheiden sowohl *sehr, viel Rotkraut* als auch *sehr viel, Rotkraut* aus.

Eine vollständige Zeitangabe darf dagegen vor einem Komma stehen, etwa in *Er kommt heute Abend, obwohl es regnet.* Bei *zehn, Euro* schließt die Beschränkung die Analyse als Mengenangabe aus. Die Grammatik kann *Euro* weiterhin als lockere Apposition analysieren.

[Regressionstests für Zeichensetzung, Rollen und Skopus](../tests/day_part.py)
