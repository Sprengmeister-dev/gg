# Wer nicht fragt, bleibt dumm.

Die GG analysiert *wer nicht fragt* als freien Relativsatz. Der Träger von *dumm* ist dieselbe Person wie das Subjekt von *fragen*. Der Eintrag `bleiben-raising` nimmt die Eigenschaft als Komplement. In der MRS verweist sein ARG1 auf das Label von *dumm*.

Die beiden zusätzlichen Bäume nahmen das selbständige *bleiben* aus *Er bleibt* an. Sie deuteten *dumm* als Art und Weise des Verbleibens oder als einen davon unabhängigen Begleitzustand. Für die gewöhnliche Lesart fehlt dafür eine eigenständige Handlung, deren Ausführung sich so beurteilen lässt, beziehungsweise eine vom Fortbestand der Eigenschaft unterscheidbare Situation.

## Reichweite

Die Hypothese betrifft eine kleine lexikalische Klasse von Adjektiven für intellektuelle Fähigkeiten (*dumm, doof, klug, schlau, gescheit, intelligent*). Nur die vorhandenen prädikativen und adverbialen Einträge dieser Klasse verlangen als freie Modifikatoren einen mit `--COGNITIVE-ADJ +` verträglichen Ereignistyp. Nur der intransitive Eintrag `stative-stay-le` setzt den Gegenwert. Andere Verben bleiben unterspezifiziert. Bei *intelligent* gibt es im Kernlexikon nur den prädikativen und den attributiven Eintrag.

Die Regel für freie adjektivische Prädikation übernimmt die Beschränkung auf den möglichen Bezug über `--SEC-HOST`. Bei einer Gradangabe wie *sehr* bewahrt das externe Argument `XARG` die Anforderung des modifizierten Kopfes. Eine allgemeine Weitergabe von `--SEC-HOST` hätte unter anderem die freie Partizipialkonstruktion in *So gesehen hat er ein Problem* ausgeschlossen. Die Auswahl als Kopulakomplement löst diese Prüfung nicht aus.

Die Klassifikation ist eine lexikalische Annahme. Sie kann in besonderen Kontexten zu eng sein, etwa bei einer absichtlichen Umdeutung einer Eigenschaft als vorübergehendes Verhalten. Der Mechanismus unterscheidet keine pragmatischen Kontexte. Andere Klassen wie *ruhig* und *müde* bleiben offen. Auch bei Modalverben kann ein Adverb das Modalverb selbst modifizieren. Die [Tests](../tests/stay.py) prüfen hier den Erhalt der Kopulalesart.

## Anzeige im ACE Explorer

Bei *Wer nicht fragt, bleibt dumm* verweist ARG1 von *bleiben* direkt auf das Label von *dumm*. ARG2 verweist auf einen Handle, den eine Skopusbedingung mit demselben Label verbindet. In einer Beispielanalyse steht bei ARG1 `h14`, bei ARG2 `h15` und in HCONS `h15 qeq h14`. Die Nummern können sich je nach Analyse ändern.

Seit GG 1330 prüft der Regressionstest beide Verweise. Der zugehörige Explorer zeigt die Eigenschaft einmal unter „Was bleibt bestehen?“ und behält die Skopusbedingung in der Detailansicht bei. Die MRS bleibt unverändert.
