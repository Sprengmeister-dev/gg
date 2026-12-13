# Reflexive patients and object states in GG 1314

## Diagnostic

At 5e9469c, *Ich weiss nicht, worüber sie sich unterhalten haben.* had four ACE derivations in three MRS groups. The same held with *weiß*. The disputed tree combines lexical `haben-t` with the reflexive object `sich-pis`. Passive *unterhalten* describes a supposed state of that object. In this tree *haben* is present tense, with no perfect feature on the main event. Its object also fills the patient role of the subordinate entertaining event.

The earlier [patient sharing constraint](participles.md) thus works as intended here. The open question is whether this verb supplies a plausible state. Compare *Sie haben sich gestern unterhalten* with *Sie haben das Fenster seit gestern geöffnet*. For the latter, the window can still be open. The former reports an activity. It supplies no corresponding persistent condition in which the participants have themselves. A past entertaining event alone does not entail such a condition.

## Scope of the hypothesis

[Cysouw, §10.5.22](https://refubium.fu-berlin.de/bitstream/handle/fub188/41154/374-Cysouw-2023.pdf?isAllowed=y&save=y&sequence=1) distinguishes the possessor passive from the perfect. The affected object in the possessor construction can have a possessor expressed separately as a dative, as with hair and its owner. [Gehrke, *Passive states*](https://www.beritgehrke.com/uploads/1/0/6/4/106403025/gehrke_passivestates_oup.pdf) discusses the distinction between events and states in adjectival passives. Neither source proposes this specific lexical restriction. The following is a conservative engineering hypothesis, without a general claim about reflexives or all uses of *haben*.

* Only the transitive sense `unterhalten-v-6898` takes the new subtype `independent-state-transitive-le`. The subtype shares its event's `--STATE-OK` with the patient's private `--INDEPENDENT-PATIENT` feature.
* The existing type `refl_ind` supplies minus. Other individuals leave the value open. A positive demand comes from lexical *haben* through the participial secondary predicate. The clash eliminates that derivation during unification. Auxiliary *haben* supplies no demand. The reflexive topic entry `unterhalten_ueber-var` is unchanged.
* The feature belongs to `individual`. Placing it on `ref-ind` coerced an unbound patient from i to x in an expanded modifier control. The wider introduction type preserves the original MRS. The feature does not encode a general binding theory.

## Tests and limits

The [grammar tests](../tests/swiss.py) require both spellings, the selected topic and both transitive perfect derivations. The accompanying Explorer tests check two groups, past and future perfect, negation, a selected PP, other patients, reflexive controls and ordinary passive morphology. Comparing the 540 previous inputs against 5e9469c yielded identical per-input multisets of MRS strings paired with derivation rule sequences (490 successful inputs, 1,658 trees).

With a separate object (*Sie haben die Kinder gut unterhalten*) or another predicate (*Sie hat sich geschminkt*) the earlier candidates survive. Their preservation is a coverage safeguard, not a judgement that all are equally natural. An expanded adjunct in *Sie haben sich gut unterhalten* can still attach without the direct state link. That analysis needs separate investigation. The rule does not resolve the possible adjunct interpretation of *worüber*, identify all instances of coreference or distinguish every sense of transitive *unterhalten*.
