# Was wird gefragt, wer wird gefragt?

GG 1322 · 15. Dezember 2026. Vergleich mit [GG 1321](fragen.md). Die Änderungen sind als Patch 22 im ACE-Repository verfügbar.

| Eingabe | ACE vorher → nachher | Verschiedene MRS vorher → nachher |
| --- | ---: | ---: |
| Er fragte mich nach dem Weg. | 4 → 2 | 2 → 2 |
| Sie fragte mich nach der Sitzung. | 4 → 2 | 2 → 2 |
| Er fragte mich, nach dem Weg. | 2 → 2 | 2 → 2 |
| Was wurde ich gefragt? | 3 → 1 | 3 → 1 |
| Ich wurde etwas gefragt. | 3 → 1 | 3 → 1 |
| Er wurde verletzt Weltmeister. | 1 → 1 | 1 → 1 |
| Was wurde ich von ihm gefragt? | 8 → 4 | 8 → 4 |

## Warum zwei Analysen für *nach dem Weg* bleiben

Bei *Sie fragte mich nach der Sitzung* kann die Sitzung das Thema der Frage sein. Sie kann auch den Zeitpunkt einordnen. Im ersten Fall würde man *Wonach fragte sie dich?* mit *Nach der Sitzung* beantworten, im zweiten eher *Wann fragte sie dich?* Das IDS behandelt [*fragen nach* als Verb mit Präpositionalobjekt](https://grammis.ids-mannheim.de/verbs/view/400607/2). Das [Wörterbuch der Präpositionen](https://grammis.ids-mannheim.de/praepositionen/299663) dokumentiert daneben den freien Gebrauch von *nach*.

Bei *nach dem Weg* liegt das Thema nahe. Um die andere Anbindung zu verstehen, stelle man sich vor, zwei Menschen hätten eine lange Strecke hinter sich. *Nach dem langen Weg fragte er mich, ob ich eine Pause brauche.* Eine solche zeitliche Einordnung ist im kurzen Ausgangssatz kontextuell weniger wahrscheinlich. Die GG unterscheidet nur Anbindungen. Ihre freie PP legt weder einen zeitlichen Sinn noch den zurückgelegten Weg als Ereignis fest. Die zweite Struktur beschreibt eine Möglichkeit, keine gleich starke Präferenz.

- **Fragethema.** In der MRS teilt das Inhaltsargument von *fragen* den Index von *Weg* mit der selegierten Präposition. Mit ausgedrücktem Adressaten ist das ARG3, sonst ARG2.
- **Freie Angabe.** Die Präposition hat eine eigene Relation. Ihr ARG1 zeigt auf das Frageereignis, ihr ARG2 auf *Weg*. Das Verb bekommt kein zusätzliches Themenargument.

Bisher war jede dieser beiden Verknüpfungen direkt oder über eine Nachfeldregel erreichbar. Bei gleicher Grenze und gleicher MRS liefern die zwei Wege hier keinen zusätzlichen Bedeutungsunterschied.

## Lokale Anbindung und rechte Satzklammer

[Crysmann zur Relativsatzextraposition](https://www.dfki.de/fileadmin/user_upload/import/3558_bc.pdf) diskutiert die Kontrolle mehrfacher Ableitungen in der deutschen HPSG. Die folgende Beschränkung für Präpositionalgruppen ist ein eigener Vorschlag für diese GG.

Die Einträge für selegiertes und modifizierendes *nach* tragen `--PP-EXTRA -`. Der Wechsel zur Verbmodifikation bewahrt das Merkmal. Die Schemata für Subjektanbindung, Subjektextraktion am initialen Verb und rechts angeschlossene nominale Komplemente markieren lokal verfügbare Stellen mit `--PP-SITE`. Nur an einer unmarkierten Grenze identifiziert `pp-contiguous` die beiden Signale. Damit scheitert in genau dieser Konfiguration die konkurrierende Auslagerung. Die direkte Anbindung bleibt unangetastet.

Drei Gegenproben waren entscheidend.

1. In *Er fragte mich, nach dem Weg* trennt das Komma den Nachtrag ab. Die beiden Nachfeldregeln bleiben verfügbar.
2. In *Er hat mich gefragt nach dem Weg* steht die PP hinter dem Partizip. Hier bleibt auch eine doppelte Ableitung der freien Angabe bestehen. Der Versuch beansprucht keine allgemeine Normalform für das gesamte Nachfeld.
3. In *Ich glaube, dass er schlief nach dem Essen* kann die bisherige GG die Angabe auf *schlief* oder *glaube* beziehen. Eine erste Fassung verwendete die Direktheitsmarkierung für Komplementsätze. Sie verlor die hohe Anbindung. Die endgültige Fassung markiert den rechten Rand nach einer NP gesondert und bewahrt beide Bezüge. Die Kontrolle betrifft die Anbindung im bestehenden System, keine allgemeine Akzeptabilitätsaussage über die Wortfolge.

## Passiv und sekundäre Prädikation

[E-VALBU zu *fragen*](https://grammis.ids-mannheim.de/verbs/view/400607/1) beschreibt die Akkusativkomplemente und das *werden*-Passiv. In *Was wurde ich gefragt?* bezeichnet *ich* die befragte Person, *was* den erfragten Inhalt. Das Passiv setzt den Adressaten als Subjekt ein. Die MRS verknüpft ARG2 von *fragen* mit ARG2 von `parg_d_rel`. ARG3 bleibt das Frageargument.

In den zwei übrigen Ableitungen war *wurde* eine Kopula wie in *Ich wurde Lehrer*. *Ich* und *was* wechselten die Rollen von Subjekt und nominalem Prädikativ. Das Partizip *gefragt* hing als zusätzliche Aussage daran. Sein Patient blieb von beiden Nominalgruppen unabhängig. Diese Analysen hatten eigene MRS-Strukturen. Ein Filter für identische MRS hätte sie behalten.

[Müller zur sekundären Prädikation](https://hpsg.hu-berlin.de/~stefan/PS/fg2001.pdf) motiviert eine Kontrollanalyse und zeigt, dass unterschiedliche Argumente als Bezugspunkte möglich sind. Die Umsetzung hier betrifft allein die nominale Veränderungskopula *werden*. Sie greift auf die [bestehende Zustandsselektion](participles.md) zurück. Das Subjekt stellt den Träger eines direkt integrierten partizipialen Zustands. Der einfache Fragevorgang liefert laut Lexikoneintrag keinen solchen Zustand. Bei *Er wurde verletzt Weltmeister* dagegen teilen *er*, die veränderte Person und der Verletzte nun einen Index. Die zusätzliche Aussage bleibt erhalten. Ebenso bestehen *Er ist sehr gefragt*, *Der gefragte Mann antwortete* und *Was wurde ich?* fort.

**Grenze der Analyse.** Ein ausgebauter Partizipialausdruck kann eine eigene Angabe bilden. Das Durchreichen der Zustandsforderung durch jede *von*-Gruppe beseitigte auch *Von allen geliebt wurde er Lehrer* und *Er wurde von allen geliebt Lehrer*. Diese Variante wurde verworfen. Bei *Was wurde ich von ihm gefragt?* bleiben zwei Passivanalysen und zwei schwache Kopula-Analysen. Im Explorer hat das Doppelakkusativpassiv mit ausgewiesener Person und Inhalt Vorrang vor der sekundären Prädikation am selben Verb. Entscheidend sind Verbspanne, Passivmarkierung, Argumentverknüpfung und die Anbindung an *werden*. Die ursprünglichen ACE-Ränge bleiben erhalten.

## Auswertung

Die [Tabelle mit 359 verschiedenen Eingaben](fragen-anbindung.tsv) enthält Kontraste, systematische Substitutionen und bewusst abweichende Kontrollsätze. Das ist keine repräsentative Stichprobe. Verglichen wurden zwei Grammatikstände mit demselben nativen ACE. Die MRS wurden mit dem Strukturvergleich des Explorers einschliesslich der Textspannen kanonisiert. Die Tabelle zählt Bäume und verschiedene MRS je Eingabe. Die Summen sanken von 1’129 auf 790 Bäume und von 803 auf 680 MRS. Eine veränderte Indexbindung zählt als Wegfall der alten und Hinzukommen der neuen Struktur.

Alle Unterschiede in den MRS-Mengen betrafen Ableitungen mit nominalem *werden* und zusätzlichem Partizip. Vier zuvor analysierte künstliche Kontrollen verloren alle Ableitungen, nämlich *Was wurde ich gesehen?*, *Er wurde Lehrer gefragt*, *Er wurde Lehrer gesehen* und *Er wurde gefragt Lehrer*. Bei diesen vier blieben zuvor ausschliesslich Kopulaanalysen mit freiem Partizip. Der Befund erlaubt keine Garantie für alle denkbaren Kontexte.

Beim [Abdeckungstest](ambiguity.md) behielten alle 1’599 Eingaben ihren Status. 430 erhielten eine vollständige Analyse, 800 keine vollständige Analyse, 369 scheiterten lexikalisch. Mit allen neuen Merkmalen im gepackten Chart scheiterten zwei bisher analysierte Sätze am Speicherlimit. Die vier temporären Merkmale sind deshalb im ACE-Packungsfilter eingetragen. Die volle Prüfung erfolgt beim Entpacken. Das bisherige Limit von 900 MiB blieb bestehen.

Die [56 Regressionseingaben](../tests/asking_attachment.py) laufen mit dem [Standardtest](../tests/README.md). Sie prüfen auch Argumentidentität, beide Anbindungshöhen, echte Nachträge, Kommas, Kasus und Konkurrenz zu Kopulasätzen. Die Bewertung seltener sekundärer Prädikationen und die Präferenz für das Passiv sind Hypothesen dieser Implementierung.
