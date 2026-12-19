# Regression tests

[nominal_heads.py](nominal_heads.py) checks 256 [nominal head cases](../docs/nominal-heads.md), including 34 productive modifiers with three negative contrasts each.

[abstract_nouns.py](abstract_nouns.py) checks [3,085 abstract noun senses](../docs/abstract-nouns.md) and 54 case, argument and inflection controls.

[abstract_case.py](abstract_case.py) checks 248 inputs for [case, determiner omission and selection](../docs/abstract-case.md).

[conversion.py](conversion.py) checks 64 contrasts involving [productive infinitive conversion](../docs/infinitive-conversion.md), argument sharing, reflexives, compounds and lexical readings.

[infinitives.py](infinitives.py) checks 2,613 inputs for [infinitive conversion, pressure readings and verb valence](../docs/infinitives.md).

[pnc.py](pnc.py) checks 216 inputs covering selection of bare nominal projections, support verbs, overt determiners, modifier agreement and semantic argument sharing. See the [analysis and corpus audit](../docs/pnc.md).

[proper_names.py](proper_names.py) checks 134 inputs covering contextual Roman numerals, name inflection, agreement, lexical priority, titles, double surnames and MRS arguments. See the [analysis and corpus comparison](../docs/proper-names.md).

[predicate_roles.py](predicate_roles.py) adds 48 cases for bare roles, control, the position of modifiers and the distinction between *geworden* and *worden*.

[secondary.py](secondary.py) checks 175 inputs, including participant links, true depictives, predicative settings and lexical *haben*. See [the analysis](../docs/secondary.md).

[attachment_roots.py](attachment_roots.py) checks 13 cases covering local PP roles, extraposition and embedded relatives. The ACE suite tests root selection for independent answers.

[asking_attachment.py](asking_attachment.py) adds 56 PP and passive cases. It verifies selected topics and event modifiers, both attachment heights after an embedded clause, overt punctuation, the patient in double-object passives and the controller of a true depictive. See [the follow-up](../docs/fragen-anbindung.md).

[asking.py](asking.py) checks 119 cases for *fragen*. It inspects lexical entries and argument links in the relative clause, active and passive questions and an embedded wh clause. See [the analysis](../docs/fragen.md).

Compile the image following the [build instructions](../README.md#parse-a-sentence) and run

```sh
python3 tests/regression.py --ace /path/to/ace build/gg.dat
```

[Ambiguity and valence](ambiguity.py) checks 94 inputs, including shared material, roles in secondary predication, complement attachment and negative controls. See the [initial measurements](../docs/ambiguity.md) and [pronoun follow-up](../docs/pronouns.md).

[Coordination series](coord_series.py) adds 311 inputs. Six configurations across 14 verb frames yield 84 positive cases and 168 case mismatches. The remaining 59 cover longer chains, argument links, shared material and controls. See the [research note](../docs/coord-series.md).

[Coordination after Höhle](hoehle.py) adds 136 inputs for embedded gaps, shared arguments, split conjuncts and finite clauses with subject gaps. See the [research note](../docs/hoehle.md).

[Coordination ellipsis](coord_ellipsis.py) adds 218 inputs. These include 56 verb and construction combinations, 112 case controls and checks for shared objects, event identity and argument links. See the [research note](../docs/coord-ellipsis.md).

[Nominal support and motion](nominal_support.py) adds 182 inputs, including a 112-item grid, licensing controls and checks for the object of a resultative. See the [research note](../docs/nominal-support.md).

[Comparatives](comparatives.py) adds 400 inputs covering nominal standards, case, punctuation, morphology, and MRS argument sharing. See the [research note](../docs/comparatives.md).

[Nominal compounds](compounds.py) adds 92 targeted sentences, 271 [linking element probes](compound_joins.py) and a novel combination for every licensed left form. It checks the ACE derivation, linked MRS arguments and quantifier restrictions, inflection, agreement, lexical priority and name contexts. The [research note](../docs/compounds.md) explains the additional corpus measurements.

The runner uses only the Python standard library. It checks 88 attachment examples, 17 controls and 23 semantic checks, including punctuation errors, a river name, tags, clause coordination and selected MRS predicates. The parser runs with the native grammar, without lexical retry or display preferences. A resource limit or an incomplete run fails the test.

The [Swiss spelling and inflection checks](swiss.py) add 61 inputs, including paired MRS comparisons and a derivation check for the reflexive reading of *sich über etwas unterhalten*.

The [53 PP and question cases](questions.py) check role sharing and lexical selection. Run `python3 tests/pp_valence.py` separately to list lexical candidates for [manual review](../docs/topics.md). Pass a source directory to audit a different GG revision.

For every grammar change, run the full suite and add a focused regression case with a positive or negative control. Where roles or attachments matter, check the required links in the same reading. The [temporal tests](temporal.py) also require a constituent covering *extrem müde* in the two word orders. This detects regressions even when other analyses survive. Derivation checks use ACE's standard output with trees enabled.

In [attachment.tsv](attachment.tsv), *before* means the grammar after the [participles change](https://github.com/Sprengmeister-dev/gg/commit/9a48513f7c83705175e740f16018c4a0406749b4) and *after* means GG 1312. Both count raw trees. The *groups* column records the shared number of distinct canonical MRS structures. Two inputs failed to parse with both grammars and remain in this suite as observations. They are not negative grammaticality judgments.

## Capitalization

The standard runner also checks [60 spelling cases](capitalization.py). It keeps the historical PP table intact. The two sentences with *gefahren* now require 31 trees each and reject every noun reading of *gefahren*.

To compare the 387 temporal inputs, 88 attachment inputs and 65 imperative inputs, run from the companion ACE fork with the complete GG checkout beside it. The comparison checks [all changed rows](capitalization-changes.tsv), rejecting any unexpected change in tree counts, coverage or canonical MRS sets for the other inputs.

```sh
mkdir -p build/gg-before-case
git -C ../gg archive 5d30a83 | tar -x -C build/gg-before-case
build/ace -g build/gg-before-case/ace/config.parse.tdl -G build/gg-before-case.dat
mkdir -p build/gg-after-case
git -C ../gg archive d578f3d | tar -x -C build/gg-after-case
build/ace -g build/gg-after-case/ace/config.parse.tdl -G build/gg-after-case.dat
python3 apple-silicon/check_capitalization.py build/gg-before-case.dat build/gg-after-case.dat --tests ../gg/tests
```

## Compare GG 1312 and GG 1313

The [comparison table](temporal-comparison.tsv) records raw tree counts, group counts and both set differences per sentence. To repeat it, use a full Git checkout of GG at tag `gg-1313` and run from the sibling ACE fork.

```sh
mkdir -p build/gg-1312
git -C ../gg archive gg-1312 | tar -x -C build/gg-1312
build/ace -g build/gg-1312/ace/config.parse.tdl -G build/gg-1312.dat
build/ace -g ../gg/ace/config.parse.tdl -G build/gg.dat
python3 apple-silicon/check_temporal.py build/gg-1312.dat build/gg.dat --table ../gg/tests/temporal-comparison.tsv
```

See the [analysis](../docs/temporal.md) for how to interpret the removed groups.

## Check full semantic equivalence in the PP study

The standalone test checks raw counts and selected semantic facts. For full per-sentence equality use the [ACE comparison script](https://github.com/Sprengmeister-dev/ace/blob/codex/ace-0.9.34-apple-silicon/apple-silicon/check_adjunction.py). With this Git checkout in a directory named `gg` beside the built ACE fork, run from the ACE repository root. The source checkout needs the intermediate commits.

```sh
mkdir -p build/gg-before
git -C ../gg archive 9a48513 | tar -x -C build/gg-before
build/ace -g build/gg-before/ace/config.parse.tdl -G build/before.dat
build/ace -g ../gg/ace/config.parse.tdl -G build/gg.dat
python3 apple-silicon/check_adjunction.py build/before.dat build/gg.dat
```

The comparison retains predicates, argument links, variable properties and scope constraints while ignoring variable names, character offsets and relation order. The intended result is 86 of 88 inputs parsed, 1,183 trees reduced to 623 and all 450 groups retained.

## GG 1314 imperatives

The standard runner includes [65 imperative and control cases](imperatives.py). It checks sentence force and linked MRS variables for literal commands and conventional exclamations, including the effect of inserting a single object. Negative cases include number, case and punctuation mismatches.

To reproduce the [fixed sample](imperative-comparison.tsv) and [focused comparison](imperative-cases.tsv), use a full GG checkout at `../gg` beside the matching ACE fork. Run from the ACE directory.

```sh
mkdir -p build/gg-1313
git -C ../gg archive gg-1313 | tar -x -C build/gg-1313
build/ace -g build/gg-1313/ace/config.parse.tdl -G build/gg-1313.dat
mkdir -p build/gg-imperatives
git -C ../gg archive 5d30a83 | tar -x -C build/gg-imperatives
build/ace -g build/gg-imperatives/ace/config.parse.tdl -G build/gg-imperatives.dat
python3 apple-silicon/check_imperatives.py build/gg-1313.dat build/gg-imperatives.dat --tests ../gg/tests
```

The last two columns count removed and added canonical MRS groups per input. The [research note](../docs/imperatives.md) explains which declines are intentional and where the grammar is still conservative.

[Wh coordination](wh_coordination.py) tests 127 inputs, including 48 permutations, with separate checks for punctuation, independent unknowns and a shared event index. See [the analysis](../docs/wh-coordination.md).

## GG 1325 dictionary

Run `python3 tests/wiktionary.py --forms --ace PATH_TO_ACE IMAGE` from the grammar directory to check the generated tables, sample 2,500 forms and test sentences and idioms. See [the import notes](../docs/wiktionary.md).

## GG 1326

The main regression command also checks degree–judge links, clock readings, lexical identities, irregular forms and negative controls. The [coverage study](../docs/lexical-coverage.md) explains the separate UD benchmark.

## GG 1327

[Coverage follow-up](lexical_residual.py) adds 94 checks to the main suite.
These test MRS roles across particle-verb orders, ordinary adjective
agreement on digit compounds, name vs. numeral readings, terminal punctuation
and rejection of malformed forms. Run the separate dictionary test with
`python3 tests/wiktionary.py --forms --ace /path/to/ace /path/to/gg.dat`.
See [the study](../docs/lexical-residual.md) for the second corpus sample.

## GG 1328 · Artikelloser Singular

[Minimalpaare und MRS-Prüfungen](bare_singular.py) sind in die Hauptsuite
eingebunden. [Analyse, Quellen und Grenzen](../docs/bare-singular.md).
