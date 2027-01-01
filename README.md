# GG 1341 · German Grammar

GG 1341 · Satzreihung, Flexion und Valenz · [55,36 % Satzabdeckung auf 5.000 Leipziger Entwicklungssätzen](docs/news-syntax.md#stand-qf2-am-1-januar-2027).

GG 1340 · [Satzgrenzen innerhalb direkter Rede](docs/news-syntax.md#satzgrenzen-innerhalb-direkter-rede) · Satzübergreifende Zitate mit strenger Zeichensetzungsprüfung.

GG 1339 · [Verbflexion, Frageartikel und Adverbgruppen](docs/news-syntax.md#stand-z3-am-1-januar-2027) · 50,58 % Satzabdeckung auf 5.000 Leipziger Entwicklungssätzen.

GG 1338 · [Syntax und Lexikon](docs/news-syntax.md) · Koordination, Ellipsen, Zeitangaben, Alltagsverben und Rollenbezeichnungen.

GG 1337 · [Zeitungsdeutsch und Korpusdiagnose](docs/news-coverage.md) · Eigennamen, Nominalgruppen, Verbvalenz, Koordination und Zeitangaben.

GG 1336 · [Produktive Infinitivkonversion](docs/infinitive-conversion.md) · Vom Verb zum Nomen mit Genitiv, Präpositionalergänzung und reflexiven Formen.

[Von der Chartdiagnose zur Grammatik](docs/chart-repairs.md) · Dativ Plural, nominalisierte Infinitive, Präpositionalgruppen und Zeitmaße wie *drei Wochen Arrest*.

[Automatische Fehlerlokalisierung](docs/grammar-localization.md) · Chartanalyse, Gegenproben und interaktiver Korpusbericht für 2.199 Eingaben.

GG 1335 · [Nominalflexion, Valenz und Bindestrichkomposita](docs/nominal-heads.md)

GG 1334 · [Freie artikellose Abstrakta](docs/abstract-nouns.md) · Auswahl, Flexion und Korpustest für weitere 3.083 Lesarten.

GG 1333 · [Kasus und artikellose Abstrakta](docs/abstract-case.md)

GG 1332 · [Infinitivkonversion, artikellose Abstrakta und die Valenz von *veranlassen*](docs/infinitives.md)

GG 1331 · [Tageszeiten und Mengenangaben](docs/day-part.md) · [Artikellose Nominalgruppen in Präpositional- und Verbgefügen](docs/pnc.md)

GG 1330 · [Skopus und Anzeige bei *bleiben*](docs/stay.md#anzeige-im-ace-explorer)

GG 1329 · [Eigennamen und römische Zahlen](docs/proper-names.md) · [Prädikation bei *bleiben*](docs/stay.md)

[Artikelloser Singular](docs/bare-singular.md) · GG 1328 mit Rollenprädikation, Adjektivmodifikation und Korpusvergleich.

[Analyse der 182 lexikalischen Abbrüche](docs/lexical-residual.md) · GG 1327 mit Gegenproben und Kontrollstichprobe.

[Lexikalische Abdeckung und Beurteilerdativ](docs/lexical-coverage.md) · Korpustest und Analyse von „Dem Ingenieur ist nichts zu schwer.“

[Wörterbuchimport](docs/wiktionary.md) · Auswahl, Flexionsklassen, Valenzprüfung und Herkunft der integrierten Lexeme.

[Koordinierte W-Fragen](docs/wh-coordination.md) · Warum „Wann schläft er, und wo?“ und „Wann, wo und warum schläft er?“ verschiedene Strukturen haben.

[Sekundäre Prädikation](docs/secondary.md) · Warum „gestern“ und „dort“ im langen Beispielsatz jeweils nur eine Analyse brauchen.

[GG 1323](docs/garten.md) · Lokale Präpositionalgruppen und freie Relativsätze. Für Kurzantworten wie *Die ich meine.* wird die neue ACE-Option `fallback-parsing-roots` benötigt.

**Deutsche HPSG für ACE.** GG 1341 ist eine unabhängige Weiterentwicklung von GG 1311. Sie erweitert unter anderem die Analyse von Zeichensetzung und Rückfragen und reduziert mehrfache Ableitungen in Verbgruppen. Die strenge Zeichensetzungsprüfung bleibt aktiv.

GG is a broad-coverage German grammar in the Head-driven Phrase Structure Grammar (HPSG) framework. It uses typed feature structures and produces Minimal Recursion Semantics (MRS). This independent source release builds on work at DFKI and the University of Bonn. Version 1341 identifies this fork. See the [upstream README](README), [source provenance](NOTICE.md) and [changelog](CHANGELOG.md).

**License** · Original GG copyright DFKI GmbH and respective contributors. GG and the grammar changes here are licensed under the [Lesser General Public License for Linguistic Resources (LGPLLR)](LICENSE), without warranty. Individual authorship notices are preserved in the source files. The [German Wiktionary data](docs/wiktionary.md) in `wiktionary.tdl`, `wiktionary.tab` and `wiktionary-senses.tsv` are separately attributed to German Wiktionary contributors under [CC BY-SA 4.0](https://creativecommons.org/licenses/by-sa/4.0/). The derived place adjectives in [place-adjectives.tdl](place-adjectives.tdl) include place names selected from [GeoNames](https://www.geonames.org/) and adapted for German morphology under [CC BY 4.0](https://creativecommons.org/licenses/by/4.0/).

[Koordinationsellipsen](docs/coord-ellipsis.md) · Wie ein einziges *getrunken* zwei Ereignisse ausdrücken kann.

[Adjektivellipse und Verbvalenz](docs/nominal-support.md) · Warum *Peter lief schneller* nur eine Analyse erhält.

[Komparative mit *als*](docs/comparatives.md) · Vergleichsgruppen, Kasus und Grenzen der Analyse.

[Kompositamorphologie](docs/compounds.md) · Wortbildung, semantische Struktur und Korpusvergleich für GG 1314.

## Parse a sentence

With ACE 0.9.34 on your path, run these commands from the repository root. Use a UTF-8 locale. Compiled images depend on the ACE build and architecture.

```sh
mkdir -p build
ace -g ace/config.parse.tdl -G build/gg.dat
echo 'Wird der Mann von der Frau mit dem Fernglas gesehen worden sein?' | ace -g build/gg.dat -T
python3 tests/regression.py build/gg.dat
```

On Apple Silicon the [ACE fork and browser-based Explorer](https://github.com/Sprengmeister-dev/ace/tree/codex/ace-0.9.34-apple-silicon) include a native build script. With that checkout in a sibling folder named `ace`, substitute `../ace/build/ace` for the command `ace` above and pass `--ace ../ace/build/ace` to the test. The GG 1341 tag contains all forty-two patches and the dictionary data.

## What changes in a parse?

| Input | What to inspect |
| --- | --- |
| *Peter trinkt Bier, Maria Wein und Karl Tee.* | Three drinking events with distinct participants. Only the first verb is pronounced. |
| *Er hat roten und sie weissen getrunken.* | Two readings. Singular and plural *sie* each give two drinking events with different objects. |
| *Peter lief schneller.* | One reading. Peter runs and the comparative describes how fast he runs. |
| *Er lief schneller als der Mann.* | One tree. The comparison links the manner of running to the man as the standard. |
| *Lest das mal!* | Both readings use the particle *mal*. The imperative has `SF: comm`. |
| *Lest das Mal!* | All five readings use the noun *Mal*. |
| *Nun sieh mal einer an!* | A conventional exclamation with imperative morphology and SF surprise. |
| *Nun sieh mal einer das an!* | A request with *das* as the object. |
| *Heute ist der Mann extrem müde.* | One tree. *Extrem* and *müde* form an adjective phrase. The state holds of the man and *heute* locates it in time. |
| *Heute ist die Sitzung.* | *Heute* itself supplies the predicate. |
| *Der Mann sieht die Frau mit dem Fernglas, nicht wahr?* | The question tag takes scope over the assertion. Both speech acts retain their own force. |
| *Peter schläft – er ist müde.* | One derivation for two coordinated clauses. |
| *Er hat das Fenster geöffnet.* | The perfect and a description of the window's state remain available. |
| *Wird der Mann von der Frau mit dem Fernglas gesehen worden sein?* | Seven attachment readings. The Explorer can show the two with the woman as perceiver first. |

## Research and replication

GG checks [capitalization](docs/capitalization.md) by default alongside `strictpunct`. The checks run inside the grammar. The companion ACE fork can switch them off for a comparison with `--ignore-case` or the **Aa** button in Explorer.

GG 1322 [reduces spurious PP and passive analyses](docs/fragen-anbindung.md).

GG 1321 adds [accusative objects and embedded questions with *fragen*](docs/fragen.md) and [limits free *dass* clauses in pronoun readings](docs/pronouns.md).

GG 1320 adds [valence and attachment constraints](docs/ambiguity.md) for complex coordinations and embedded clauses.

GG 1319 adds [recursive coordination and shared right edges](docs/coord-series.md) with 311 regression inputs.

GG 1318 extends [coordination after Höhle](docs/hoehle.md) with 136 additional regression inputs.

GG 1317 adds [gapping and right-edge sharing](docs/coord-ellipsis.md) with 218 regression inputs.

GG 1316 distinguishes [adjectival ellipsis, comparison and motion arguments](docs/nominal-support.md) with 182 new regression inputs.

GG 1315 adds [nominal comparisons with *als*](docs/comparatives.md) and 400 regression inputs.

GG 1314 adds [imperatives and expressions of surprise](docs/imperatives.md). The same targeted sample now has 360 inputs with at least one analysis.

GG 1313 restores readings lost in the previous version. On 387 targeted inputs the number with at least one parse rose from 335 to 351. The comparison also checks which semantic structures changed. See the [temporal attachment study](docs/temporal.md) for scope and limitations.

- [Punctuation, question tags and coordination](docs/punctuation.md)
- [Perfect auxiliaries and object states](docs/participles.md)
- [PP attachment in auxiliary chains](docs/adjunction.md)
- [Negation and scope in *warum* questions](docs/warum/README.md) · German report with 171 test cases and replication scripts
- [Regression data, expected counts and replication](tests/README.md)

In GG 1312 the PP attachment change reduced 1,183 derivations to 623 on 88 targeted inputs. The per-sentence sets of MRS structures were unchanged. This comparison uses the intermediate grammar after the first five changes as its baseline. The samples do not establish general coverage. Testing focuses on parsing with ACE. Generation, the LKB and PET have not been validated for this fork.

The [GG 1312 release](https://github.com/Sprengmeister-dev/gg/tree/gg-1312), [GG 1311 snapshot](https://github.com/Sprengmeister-dev/gg/tree/gg-1311) and [GG 1313 release](https://github.com/Sprengmeister-dev/gg/tree/gg-1313) are available as separate tags. The [comparison](https://github.com/Sprengmeister-dev/gg/compare/gg-1312...gg-1313) shows each change.
