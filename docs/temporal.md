# Temporal adjuncts and predicate coordination in GG 1313

## Why a positive parse count was misleading

GG 1312 returned four trees for *Heute ist der Mann extrem müde.* All four made *heute* a predicate of *der Mann*. They varied in how *extrem* and *müde* attached. None contained the intended analysis. Simply reopening extraction gave six trees, including the four original errors.

GG 1313 returns one tree. In that tree the rule `isect-h` builds *extrem müde* over tokens [4, 6). In the same MRS, the ARG1 of both *heute* and *extrem* is the state introduced by *müde*. The ARG1 of *müde* is the individual introduced by *Mann*. The [regression checks](../tests/temporal.py) require both the constituent and these links. This matters because attachment higher in the tree can yield the same semantic index.

| Input | GG 1312 trees | GG 1313 trees |
|---|---:|---:|
| Heute ist der Mann extrem müde. | 4 | 1 |
| Heute ist der Mann sehr müde. | 4 | 1 |
| Gestern war Peter krank. | 2 | 1 |
| Momentan ist er krank. | 0 | 1 |
| Heute ist die Sitzung. | 1 | 1 |
| Heute ist der Mann krank oder müde. | 4 | 1 |
| Das Preis - Leistungs - Verhältnis stimmt. | 0 | 8 |

## How the constraints work

1. **Local modification and extraction.** The former restriction on the target of modification also applied to the gap of an extracted adjunct. In `general-h-isect-rule-type`, `--LOCAL-HOST` shares the actual head at the local attachment site. The features `--ADJ-PRD` and `--VERBAL-PRD` share PRD on adjectives and verbs respectively. This allows the SLASH dependency across the raised predicate while keeping a local degree modifier on the adjective. It avoids a duplicate attachment above the projected adjective.
2. **Temporal predication.** *Heute ist die Sitzung* needs the predicative use of *heute*. The lexical type `time-pred-le` marks the predicative senses of *gestern, heute, jetzt, morgen, nachher, neulich, vorgestern, vorhin, übermorgen* and *überübermorgen*. The partial VP rule `pvp-lrule` passes `--TIME-PRED` to `--TIME-FRONT` on the finite head. The head–modifier rule checks `--POST-TIME` on a following modifier. Adjective-derived manner modifiers (via `--POST-CLASS`), degree modifiers and secondary predicates cannot use the fronted temporal predicate as their host. Particles such as *schon* and *wieder* remain possible. This is a first lexical class with limited coverage. Other temporal expressions may need separate analysis.
3. **Coordinated predicates.** A topic restriction on `ev-coord-conj-le` also blocked extraction across coordinated predicates. The affected nonverbal, finite and nonfinite coordination rules now enforce this restriction through `--NONSGF-TPC`. Predicate coordination allows the dependency. In *Heute ist der Mann krank oder müde*, the time expression modifies the coordination and both adjectives share the same subject.
4. **Token mapping.** Independently, a separator could disappear before the next pair of compound stems was considered. The rule `spaced_compound_tmr` keeps `#sep` available for overlapping joins. The later rule `tiger_ndash_tmr` converts free separators to dashes. Its eight trees match the count for the joined compound. The ACE configuration retains `strictpunct` throughout.

## What the comparison establishes

The [comparison](../tests/temporal-comparison.tsv) contains 387 targeted inputs, including synthetic combinations and implausible controls. Of these, 335 had at least one analysis in GG 1312 and 351 in GG 1313. Every previously parsed input retained at least one analysis. This sample does not estimate coverage of German in general.

Comparing canonical MRS sets separately for each input gives 106 removed groups and 94 added groups. All removed groups had an initial time expression whose ARG1 was an individual variable (x). That is a useful diagnostic for the original error. It does not prove that every removed reading was invalid, since genuine temporal predicates can have precisely this link. The tests therefore check positive examples with *Sitzung* as well as adjunct readings. See the [reproduction instructions](../tests/README.md).
