# Wen fragt der Mann, und was fragt er?

GG 1321 · 14. Dezember 2026

[GG 1322 mit dem Folgeversuch zu *nach* und zum Passiv](fragen-anbindung.md) untersucht die beiden unten dokumentierten Mehrdeutigkeiten.

> Der Mann, der mich fragte, sah mich.

Die frühere Grammatik scheiterte schon an *Der Mann fragte mich.* Für *fragen* gab es unter anderem den Gebrauch ohne Objekt, die Verbindung mit *nach* und die Kombination eines Akkusativs mit einem *ob*-Satz. Es fehlte der einfache Akkusativ ohne weitere Ergänzung. Entsprechend konnte *der mich fragte* im Relativsatz keine vollständige Verbalprojektion bilden. Die Kommas und die Relativsatzregel bleiben unverändert.

In der neuen Analyse nennt *der* das Subjekt von *fragte*. Sein Index ist mit dem von *Mann* und damit dem Subjekt von *sah* identisch. Beide Vorkommen von *mich* sind Akkusativobjekte, jeweils beim eigenen Verb. Die Grammatik muss die beiden Pronomen dafür nicht syntaktisch miteinander verbinden.

## Valenz und Rollen

Das IDS beschreibt in [E-VALBU, fragen 1](https://grammis.ids-mannheim.de/verbs/view/400607/1) sowohl den Adressaten als auch den erfragten Inhalt, darunter indirekte Fragen und den Gebrauch im Passiv. Die Konstruktion mit *nach* wird [gesondert beschrieben](https://grammis.ids-mannheim.de/verbs/view/400607/2). Die folgende Modellierung ist eine Entscheidung für diese GG.

| Beispiel | Lexikoneintrag | ARG2 | ARG3 |
| --- | --- | --- | --- |
| Er fragte mich. / Er fragte das. | `fragen-np` | einziges Objekt | – |
| Er fragte mich etwas. | `fragen-double` | befragte Person | Frageinhalt |
| Er fragte mich, wo ich wohne. | `fragen-np-int` | befragte Person | oberstes Label der eingebetteten Frage |

Der einstellige Objektanschluss lässt die Rolle des Akkusativs offen. So braucht *Er fragte mich* keine zweite Ableitung mit einem unsichtbaren Frageinhalt. Der vorhandene Gebrauch ohne Objekt bleibt eigenständig. Die Einträge nutzen die vorhandenen Typen für Subjekt, Kasus, Flexion und Extraktion in [le-types.tdl](../le-types.tdl) und [lexicon.tdl](../lexicon.tdl).

Bei zwei Akkusativen ist der Adressat strukturell markiert, der Inhalt behält lexikalischen Akkusativ. Das zeigt sich bei *Was wurde ich gefragt?* In der regulären Passivableitung ist *ich* Subjekt und *was* weiterhin der erfragte Inhalt. Die Wortstellung allein genügt auch im Aktiv nicht zur Rollenzuweisung. In *Was hast du mich gefragt?* wird ARG3 erfragt, in *Wen hast du das gefragt?* ARG2.

Die Ergänzung mit Fragesatz verwendet denselben Typ für *ob* und W-Fragen. Der Satz schliesst über sein oberstes Label an ARG3 an. Für unmittelbar angeschlossene W-Fragen gilt wie bei *ob* die bestehende Beschränkung der konkurrierenden Extraposition. Diese Änderung an `int-clause` wirkt verbübergreifend.

## Schutz gegen zusätzliche Ableitungen

- Im Doppelakkusativ muss der Adressat als handlungsfähige Entität analysierbar sein. Die Merkmale unter `--ASK` schliessen etwa *etwas* als Adressaten und gewöhnliche Personenbezeichnungen als Frageinhalt aus. Die Selektion wird auch an die Glieder einer Nominalkoordination weitergegeben. Seltene metonymische Verwendungen können dadurch fehlen.
- Bei *Er fragt mich etwas* dient *etwas* als Frageinhalt. Der Gradmodifikator *etwas* kann kein Frageereignis modifizieren. Die Beschränkung gilt am modifizierten Kopf.
- Eine implizite Aufzählung mit freiem Relativsatz hinter dem Komma konkurriert sonst mit *Er fragt mich, was ich will*. Der einfache Objektanschluss blockiert diese Kombination. Ausdrückliche Koordination wie *Ich frage ihn und sie* bleibt möglich.
- Ein freier *dass*-Satz braucht weiterhin eine Lizenz. Bei *Was hast du mich gefragt?* entfällt ausserdem die konkurrierende Zustandsprädikation mit Vollverb *haben*.

## Messung und Grenzen

[119 Testfälle](../tests/asking.py) prüfen die geforderten Lexikoneinträge, ausgewählte Rollenzuweisungen, Eindeutigkeit und Ablehnungen. Die Prüfung läuft mit dem [Standardtest](../tests/README.md).

| Satz | GG 1320 | GG 1321 |
| --- | ---: | ---: |
| Der Mann, der mich fragte, sah mich. | 0 | 1 |
| Er fragt mich etwas. | 0 | 1 |
| Was hast du mich gefragt? | 0 | 1 |
| Er fragt mich, was ich will. | 0 | 1 |
| Er fragte mich, ob ich komme. | 1 | 1 |
| Er fragte mich nach dem Weg. | 2 | 4 |

Die letzte Zeile zeigt einen Preis der erweiterten Abdeckung. Neben der ausgewählten *nach*-Ergänzung lässt der neue transitive Eintrag eine freie Präpositionalgruppe zu. Eine pauschale Sperre würde auch zeitliche Angaben wie *nach dem Essen* treffen. Bei *Was wurde ich gefragt?* gibt es neben der geprüften Passivstruktur zwei Ableitungen mit kopularem *werden* und partizipialer Prädikation. Die Tests verlangen dort die richtige Struktur und schreiben die zusätzlichen Ableitungen nicht fest.

*Er fragt mir*, *Er fragt mich den Tisch* und *Er fragte mich ob ich komme* erhalten keine Analyse. Im [Abdeckungstest](ambiguity.md) mit 1’599 Eingaben blieb der Status jeder Eingabe gegenüber GG 1320 gleich. 430 erhielten eine Analyse, 800 blieben ohne vollständige Analyse und 369 scheiterten lexikalisch. Dieser Vergleich misst die Abdeckung, nicht die Qualität jeder Ableitung.
