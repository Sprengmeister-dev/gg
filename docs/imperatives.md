# Imperatives and expressions of surprise in GG 1314

## A minimal contrast

| Input | GG 1313 | GG 1314 | Interpretation |
|---|---:|---:|---|
| Nun sieh mal einer an! | 0 | 1 | The speaker is surprised. |
| Nun sieh mal einer das an! | 0 | 1 | Someone should look at this. |
| Sieh ihn an! | 0 | 1 | The addressee should look at him. |
| Hilf mir mal einer! | 0 | 1 | Someone in the group should help the speaker. |
| Steht alle auf! | 0 | 1 | The whole group should stand up. |
| Kommt ihr und geht ihr? | 8 | 1 | The question no longer contains imperative conjuncts. |

All counts are raw ACE trees. The surprise example also failed on GG 1311 and 1312. Removing the exclamation mark did not restore a reading. The simple forms *Sieh!* and *Sieh mal!* were already possible.

## Motivation

[Crysmann (2003), On the efficient implementation of German verb placement in HPSG](https://acl-bg.org/proceedings/2003/RANLP%202003.pdf#page=124) motivates using different branching directions depending on the verb's position. The changes here retain GG's two paths, including the right bracket built over a separated particle. The analysis below is an independent experiment in this fork.

The [IDS description of address in imperatives](https://grammis.ids-mannheim.de/systematische-grammatik/290) distinguishes selecting one member of a group from addressing the whole group. [Lohnstein's discussion of sentence mood](https://www.lohnstein.de/publications/Lohnstein%2C%20Horst%20%282025b%29%20Satzmodus.pdf#page=6) includes imperatives with an occupied prefield. [Duden](https://www.duden.de/rechtschreibung/ansehen) records the idiom with optional *mal* and *einer*. Related evidence includes [Günthner on guck mal](https://verlag-gespraechsforschung.de/2017/pdf/diskursmarker.pdf#page=105) and a [dialogue example with schau](https://upload.wikimedia.org/wikipedia/commons/8/8d/Geschichte_der_ladinischen_Literatur_III.pdf#page=292).

## The grammar experiment

1. **Separate form from referent.** Ordinary finite inflection identifies agreement on the logical subject with the verb's person, number and gender features. Imperative inflection keeps person and number on the verb and defers the identification to subject insertion. The ordinary path still requires agreement for *du* and *ihr*. A single additional lexical rule, `imp-addr-silr`, selects a nominative quantifier NP. Its lexical `--ADDRESS` map licenses the pairing.

   | Lexical class | Verb form | NP index |
   |---|---|---|
   | `imp-one` | 2sg | 3sg masculine or feminine, *einer* or *eine* |
   | `imp-someone` | 2sg | 3sg, *jemand* or *irgendjemand* |
   | `imp-all` | 2pl | 3pl, *alle* |

   The same NP fills the verb's argument slot. There is no second, silent subject in *Hilf mir mal einer!* The ordinary subject rules still require assertion or question force. Their imperative counterparts require imperative morphology and imperative force in either branching direction. The addressee stays local. The imperative form excludes question punctuation even inside a coordinated question.

2. **Particle and prefield.** The ordinary particle projection used to require `present+past`. The shared type `syn_tense` also admits `no_tense`, the tense value of the imperative. The existing verb and particle still have to select each other. The separate extraction rules for particles retain their original restrictions. Ten short forms, including *geh* and *ruf*, were missing from the irregular paradigm.

   The prefield uses GG's existing SLASH dependency. An intersective modifier must target the command event. This prevents a lower modifier from turning *Heute scheint er müde zu sein* into an imperative. The object path requires a referential NP, an oblique case and an actual complement gap. The silent subject can close after that specific extraction step. *Das lies mal!* and *Das sieh dir mal an!* exercise the two paths through the verb bracket.

3. **Conventional exclamation.** The three senses of *ansehen*, *anschauen* and *angucken* inherit `surprise-particle-verb-le`. This type requires a singular imperative and selects an implicit addressee or overt *einer*. The particle remains a separate daughter. *Nun* and *mal* attach independently. The special sense has no accusative slot. The ordinary transitive and reflexive senses retain their object requirements. Additional valence corrections cover intransitive *aufgeben*, intransitive and dative *zusehen* and dative *zuhören*.

   For the first example, *einer* supplies the index of ARG1 of `_an+sehen_v_surprise_rel`. The ARG1 values of *nun*, *mal* and the particle point to its event. Adding *das* selects an ordinary predicate with an ARG2 linked to *das*. Internally `surprise` specializes `comm` to reuse imperative syntax. The ACE variable property mapping exports the more specific value first. **SF surprise is a local extension.** MRS consumers with a closed inventory can map it back to `comm` and inspect the lexical predicate. The Explorer labels the reading in German and English while retaining the original MRS.

## Evidence and limits

The [387-input comparison](../tests/imperative-comparison.tsv) reuses the previous study's inputs. The number parsed increased from 351 to 360. No previously parsed input lost all analyses. Nine MRS groups disappeared across three coordinated sentences. The removed readings included a silent topic in *Komm und sieh!* and commands embedded in a polar question. Twenty groups were added. These counts describe a targeted sample and do not estimate German coverage.

The [65 focused cases](../tests/imperative-cases.tsv) include 21 negative controls. All 44 positive or retention cases parse. One previously accepted negative, *Er sieht den Mann zu*, is now rejected. *Er sieht dem Mann zu* is retained as a positive control for dative case. The [tests](../tests/imperatives.py) check argument identity and force within the same reading. See [reproduction instructions](../tests/README.md).

The prefield experiment covers a subset of possible constituents. In particular, a plural imperative with a fronted object currently needs exclamatory punctuation. In an unrestricted trial, *Peter kommt.* and *Maria ruft an.* gained command readings because of the overlap between 2pl imperative and 3sg indicative. The current restriction trades recall for precision in written input. *Das lest mal!* works, *Das lest mal.* is a known miss. This is a modeling choice, not a German punctuation rule. Imperative quotes, question tags, other idioms, coordinated mixed speech acts and address outside the lexical classes above require further investigation. The parser can retain alternative readings where forms coincide, for example the indicative analysis of *Seht ihn an!* through topic drop. The configuration keeps strict punctuation enabled. Generation has not been evaluated.
