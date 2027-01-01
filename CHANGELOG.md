# Changelog

## GG 1341 · 2027-01-01

Allow independent verb complexes in clauses joined by a comma or
semicolon. Expand adjective comparison, verb frames, nominal
inflection, compounds, names and measures. The [QF2 development
build](docs/news-syntax.md#stand-qf2-am-1-januar-2027) covered
2,768 of 5,000 Leipzig development sentences (55.36%).
Independent changes by Nicolai Kilian.

## GG 1340 · 2027-01-01

Allow a complete sentence to begin or end a longer quotation. Keep
internal delimiters paired, retain the punctuation of the quoted
clause and link the message to its reporting predicate. See the
[analysis and targeted corpus checks](docs/news-syntax.md#satzgrenzen-innerhalb-direkter-rede).
The targeted checks found 101 additional parses and retained all
188 previously covered sentences with double quotation marks.
No new full coverage or held-out measurement was made.
Independent changes by Nicolai Kilian.

## GG 1339 · 2027-01-01

Correct 35 verb paradigms, nominal gender and inflection. Extend
verb valence, hyphenated compounds, adverb groups and German
*was für* questions. The grammar in commit 8c98471 passed 666
focused regression inputs and parsed 2,529 of 5,000 Leipzig
development sentences (50.58 %). The [measurement report](docs/news-syntax.md#stand-z3-am-1-januar-2027)
records resource limits and ambiguous cases. No held-out evaluation
was performed. Independent changes by Nicolai Kilian.

## GG 1338 · 2027-01-01

Extend [German news syntax](docs/news-syntax.md), including coordination
and ellipsis, nominal projections, time and measure expressions,
regional names, compounds and inflection. Add reviewed activity verbs,
role nouns, PP selection and regression cases. Preserve the strict
punctuation and sentence-only coverage protocol. The focused regression
run passed 6,709 inputs across 17 suites. Corpus figures describe
development snapshots. No full release or held-out measurement was made.
Independent changes by Nicolai Kilian.

## GG 1337 · 2026-12-27

Extend lexical coverage, verb frames, nominal and prepositional phrases,
coordination, measures and calendar expressions. Add regression cases,
lexical diagnostics and [news corpus measurements](docs/news-coverage.md).
The reported measurements cover development snapshots. The final source
revision has not undergone a full regression run or held-out evaluation.
See [source notices](NOTICE.md) for the additional lexical resources.
Independent changes by Nicolai Kilian.

## GG 1336 · 2026-12-19

Derive [nominalized infinitives](docs/infinitive-conversion.md) from verbal
entries and preserve participant roles across genitives, reflexives and
selected prepositions. Keep 2,569 forms as regression data. Add
[chart-based error localization](docs/grammar-localization.md) and
[repairs for nominal and prepositional constructions](docs/chart-repairs.md).
Constrain punctuation inside quantity and time expressions.
Independent changes by Nicolai Kilian.

## GG 1335 · 2026-12-19

Repair [noun paradigms and independent nominal senses](docs/nominal-heads.md).
Extend right-headed composition to 34 licensed hyphenated modifiers and retain
close apposition with names. Include 256 regression cases and UD diagnostics.
Independent changes by Nicolai Kilian.

## GG 1334 · 2026-12-19

License [3,083 additional bare abstract noun senses](docs/abstract-nouns.md) and refine singular and plural inflection. Include a sense inventory, corpus extraction script, quantified subject probes and 54 contrasts. Independent changes by Nicolai Kilian.

## GG 1333 · 2026-12-19

Allow [bare load readings in all four cases](docs/abstract-case.md), including fronted objects. Distinguish spatial, scalar and state readings, license genitive *trotz* alongside the dative and distinguish perception from result states. Add 248 regression cases. Independent changes by Nicolai Kilian.

## GG 1332 · 2026-12-19

Add [infinitive conversion, bare pressure readings and the valence of *veranlassen*](docs/infinitives.md). Include 410 derived nominal entries, selected *zur*, accusative control and regression tests. Independent changes by Nicolai Kilian.

## GG 1331 · 2026-12-19

Combine relative days with parts of the day and attach degree modifiers to quantity determiners. Update the mass readings of *Rotkraut* and *Blaukraut* in the dictionary and importer. Extend bare singular licensing in prepositional and support verb constructions. See [day parts and quantities](docs/day-part.md) and [bare nominal groups](docs/pnc.md).

## GG 1330 · 2026-12-19

Verify both scope references for [predicative *bleiben*](docs/stay.md#anzeige-im-ace-explorer). The companion ACE Explorer displays the property once. Grammar rules, lexicon and MRS output are unchanged from GG 1329.

## GG 1329 · 2026-12-19

Independent changes by Nicolai Kilian. Support [initialisms, compound surnames, postnominal name genitives and contextual Roman numerals](docs/proper-names.md). Distinguish [predicative and adjunct uses with bleiben](docs/stay.md). Add grammar and MRS regression tests.

## GG 1328 · 2026-12-19

Independent changes by Nicolai Kilian. License selected bare singular nouns, constrain evaluative modification of role predicates and distinguish the weak masculine forms of *Kunde*. Add *vor Gericht* and *über Funk*, register the irregular comparative *besser* and include 88 regression cases. See the [analysis and corpus results](docs/bare-singular.md).

## GG 1327 · 2026-12-19

Independent changes by Nicolai Kilian. Extend the lexicon, inflection, numeric compounds and title handling. Preserve argument roles across both object orders with separated verb particles. Add 94 regression cases and a [corpus study with held-out data](docs/lexical-residual.md).

## GG 1326 · 2026-12-15

Independent changes by Nicolai Kilian. Extend the dictionary import to inflected hyphenated nouns, more predicate frames and adjective uses. Support technical identifiers, clock readings and additional inflection patterns. License an overt dative judge on predicative degree phrases and link the judge to the degree in MRS. See the [study, limitations and regression tests](docs/lexical-coverage.md). Dictionary derivatives remain under CC BY-SA 4.0.

## GG 1325 · 2026-12-15

Independent changes by Nicolai Kilian. The [German Wiktionary import](docs/wiktionary.md) adds 122,599 lexical entries, including 57 verbal idioms, to the grammar. It supplies inflection data and sense glosses for the Explorer. The derived dictionary files use CC BY-SA 4.0. The linked report describes selection criteria, attribution, regression tests and remaining coverage gaps.

## GG 1324 · 2026-12-15

Independent changes by Nicolai Kilian on 2026-12-15.

- [Interrogative follow-ups and wh lists](docs/wh-coordination.md). Add 127 cases for event sharing, modifier coordination and punctuation.

## GG 1323 · 2026-12-15

Independent changes by Nicolai Kilian on 2026-12-15.

- [License bare predicate roles and intervening complements](docs/secondary.md). Distinguish copular *geworden* and passive *worden*. Add 48 tests.

- [Constrain secondary predication](docs/secondary.md). Add 175 regression inputs covering settings, control, object states and expletives.

- [Local PP attachment and D-relative short answers](docs/garten.md). Add 13 regression cases.

## GG 1322 · 2026-12-15

Independent changes by Nicolai Kilian on 2026-12-15.

- [Prefer local attachment of *nach* and constrain participial predicates of nominal *werden*](docs/fragen-anbindung.md). Preserve PP roles, punctuated supplements and high attachment after embedded clauses. Add 56 regression inputs.

## GG 1321 · 2026-12-14

Independent changes by Nicolai Kilian on 2026-12-14.

- [Extend *fragen*](docs/fragen.md) to one and two accusatives and to an addressee with an embedded question. Add 119 regression cases covering argument roles, case, extraction, coordination, passive and punctuation.
- [Constrain free *dass* clauses](docs/pronouns.md) with belief predicates while preserving pronoun reference, selected content and degree correlates. Add 31 regression cases.

## GG 1320 · 2026-12-14

Independent changes by Nicolai Kilian on 2026-12-14.

- [Reduce ambiguity in embedded clauses and coordination](docs/ambiguity.md). Distinguish the source and content of a belief, allow predicative complements and constrain the occurrence sense of *eintreten*.
- Preserve possessive marking across postmodification and prefer direct attachment of locally selected *dass* and *ob* clauses. Add 63 regression inputs.

## GG 1319 · 2026-12-13

Independent changes by Nicolai Kilian.

- Add [recursive coordination](docs/coord-series.md), auxiliary gaps with distinct participles, nominative sharing across lexical functions and combined nominal and verbal sharing. Add 311 regression inputs.

## GG 1318 · 2026-12-13

Independent changes by Nicolai Kilian.

- Extend [coordination after Höhle](docs/hoehle.md) to embedded gapping, shared final verbs, split conjuncts and subject gaps. Add 136 regression inputs.

## GG 1317 · 2026-12-13

Independent changes by Nicolai Kilian.

- Add [gapping and right-edge sharing](docs/coord-ellipsis.md) for pairs of subject-initial V2 clauses, including both processes in a single coordination. Add 218 regression inputs.

## GG 1316 · 2026-12-13

Independent changes by Nicolai Kilian.

- Constrain [bare adjective readings and motion arguments](docs/nominal-support.md). Distinguish a course from a result, add *Sturm laufen*, restore the adverbial reading of *lauter* and add 182 regression inputs.

## GG 1315 · 2026-12-13

Independent changes by Nicolai Kilian.

- Support [local nominal comparisons](docs/comparatives.md) with *als* in adverbial and predicative uses. Add 400 regression inputs.

## GG 1314 · 2026-12-13 · development

Independent changes by Nicolai Kilian. See the [research note](docs/imperatives.md) for evidence and limits.

- Add [right-headed nominal stem compounding](docs/compounds.md), 455 licensed combining forms, MRS links, lexical and spelling constraints, and regression tests. Increase the ACE freezer limit to 390 MiB.
- Reuse the existing particle and prefield analyses for imperatives. Specify agreement for overt addressees including *einer*, *jemand* and *alle*.
- Add conventional surprise senses for *ansehen*, *anschauen* and *angucken*, with a local SF value in the MRS output.
- Extend short imperative forms and correct valence for *zusehen*, *zuhören* and *aufgeben*.
- Add 65 regression cases and repeat the previous 387-input comparison.
- Check capitalization during parsing. The [capitalization study](docs/capitalization.md) includes 60 regression cases and a comparison of 540 inputs before and after this change.
- Support [Swiss spelling and irregular participles](docs/swiss.md), correct auxiliary selection and add 61 regression inputs.
- Restrict the [reflexive object-state reading](docs/reflexive-state.md) of transitive *unterhalten* while retaining both perfect readings.
- Consolidate overlapping PP frames and distinguish [speech topics and direct wh questions](docs/topics.md). Add a lexicon audit and 53 regression inputs.

## GG 1313 · 2026-12-13

Independent changes by Nicolai Kilian, described in the [research note](docs/temporal.md).

- Restore temporal adjunct extraction over predicative adjectives. Preserve *Die Sitzung ist heute* and the low attachment of *extrem* in *Heute ist der Mann extrem müde*.
- Distinguish a fronted temporal predicate from a time adjunct. Limit spurious postposed modifiers while retaining particles such as *schon*.
- Allow fronting with coordinated predicates, including *Heute ist der Mann krank oder müde*.
- Retain the separator between compound stems until token mapping has considered overlapping joins. This repairs *Preis - Leistungs - Verhältnis* in pretokenized text.
- Extend the suite from 100 to 128 cases with tests for shared semantic arguments and the two-word adjective phrase. Add a separate [387-input comparison](tests/temporal-comparison.tsv).

## GG 1312 · 2026-12-13

Independent adaptation by Nicolai Kilian. Each step below is a separate commit. The supplied ACE configuration continues to use `strictpunct`.

1. [Tree labels](https://github.com/Sprengmeister-dev/gg/commit/2eba7e9a6d3a6b001cf4715934c99f5b00ba3833) · Use GG's `SYNSEM LOC` path for the category of an extracted constituent.
2. [Question tags](https://github.com/Sprengmeister-dev/gg/commit/a512c384e213e3efe617f165f1d90c1a8b084d89) · Reconnect the tag and host through MRS scope. Constrain punctuation, host types and case.
3. [Punctuation](https://github.com/Sprengmeister-dev/gg/commit/013dde5b7a3b868e676e038b1a40bbf9d451872d) · Add matching quotation marks, reporting clauses, parentheticals, dashes and ellipses.
4. [Disambiguation](https://github.com/Sprengmeister-dev/gg/commit/cbdd80b5e5deb648d89f352a077810517cdfde48) · Constrain clause coordination, nominalized adjectives, degree modifiers and competing proper-name readings.
5. [Participles](https://github.com/Sprengmeister-dev/gg/commit/9a48513f7c83705175e740f16018c4a0406749b4) · Link an object state to its holder and distinguish it from an auxiliary perfect.
6. [PP attachment](https://github.com/Sprengmeister-dev/gg/commit/8589afa62a305a10a083615579a31a59fb403f14) · Limit equivalent sites in transparent auxiliary chains. Retain fronted phrases and finite verb-final combinations.

The Explorer's optional passive ranking is a separate software change. It leaves ACE ranks and all grammar readings accessible.

## GG 1311 · upstream snapshot

[Imported from DELPH-IN SVN r28904](https://github.com/Sprengmeister-dev/gg/commit/6e0d2e426e3720483bccfb25d72f116634d6e887). The grammar files in this tag are unmodified. See [NOTICE.md](NOTICE.md) for scope and licensing.
