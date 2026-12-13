# Speech topics and direct wh questions in GG 1314

Baseline fd87588, December 2026. All changes operate in the grammar. The app groups ACE output as before.

## Competing PP frames

In *Ich weiss nicht, wovon sie geredet haben.* two adjunct extraction sites produced one meaning. Two further analyses selected *von*. The broader lexical entry named the predicate after *über* even when selecting *von*. It also paired *über* with dative in the topic sense. The revised grammar keeps separate **von + dative** and **über + accusative** frames. In *Sie haben über dem Buch geredet* the dative remains available as a location.

Run `python3 tests/pp_valence.py` with an optional path to a grammar checkout. This source audit compares explicit COMPFORM and OCOMPFORM declarations by stem, lexical type, particle and argument slot. It intersects the declared PFORM descendant sets. It does not infer every inherited constraint, detect all semantic duplicates or decide whether distinct senses are justified.

The baseline has 893 declarations and seven candidate pairs. The following five deletions leave 888 declarations and no pairs under this criterion.

* For *reden* and *stimmen*, keep each specific preposition and remove the overlapping combined entry. *Für* and *gegen* still differ.
* For *teilnehmen*, keep the more general entry. It already covers *an* and also allows *bei*. The narrower entry contributed the same predicate with a meeting-specific sort.
* For *abkommen von* and *abweichen von*, keep the general situation entry. The other entry had the same predicate and particle with a subsumed event sort. This retains spatial as well as abstract uses.

## How the topic competes with a free modifier

This is a lexical hypothesis, not a general ban on adjuncts. On bare *reden* and its *mit* frame, a competing modifier must be compatible with an independent circumstance. The two topic frames themselves remain available. The host's `--TOPIC-FRAME` unifies with the modifier's `--FRAME-OK` on local attachment or introduction of an adjunct gap. Checking the complete modifier preserves *von der Frau aus* and coordinated phrases. An earlier test on each modifier's semantic argument lost *davon und darüber*.

The free versions of *wovon, worüber, davon, darüber* lack independent evidence for a source or path here. For free verbal *von*, contracted *vom* and directional *über*, the nominal ground supplies the value. Human, information and field sorts count as topics in this competition. Other sorts remain open. This preserves readings with *vom Balkon*, *über das Telefon*, *über den Zaun* and *über eine Stunde*. A full *vom Balkon aus* can occur with a selected topic.

This heuristic can miss unusual contextual uses of a person or information carrier as a spatial landmark. It can leave extra readings with unclassified nouns, including genuine topic/channel ambiguities. The coordination fallback does not assign a new shared topic role. The analysis does not extend this choice to every communication verb. Independently, selected interrogative PP pronouns now share the interrogative quantifier's referent with the preposition's ARG2. This links the unknown topic to the PP while keeping its event index.

## Nominal wh fillers

The former direct wh rule required SF on the filler index. This demands an event where *was*, *wer* or *welches Buch* supplies a referent. Two disjoint daughters of the same rule type now preserve the event constraint for `wh-h` and require a referential nominal for `wh-np-h`. Both inherit the nonempty QUE list, filler–gap identity, clause force and punctuation checks. Removing the event constraint for every filler changed five older comparison items in a trial.

*Was hast du gesagt?* now has one perfect question. The speaker fills ARG1 and the questioned content fills ARG2. Both nominal-object senses of *sagen* use the [nonresult condition](participles.md). Saying something does not in itself establish a state of a possessed object. A retained dative in *Was hast du mir gesagt?* must not interrupt the link between a participle and its host. The complement–head rule therefore preserves the controller. Passive *Die Wahrheit wurde gesagt* remains available.

## Comparison

All 540 previous inputs kept their tree counts, with 490 successful inputs and 1,658 trees. In *Die Frau hat das Haus in Berlin gekauft* two of 18 trees now identify the patient of ditransitive *kaufen* with the object of lexical *haben* instead of leaving it free. The test checks this link, without claiming that every candidate is idiomatic. The remaining 539 inputs retained their MRS strings and rule sequences, including multiplicity. The [new tests](../tests/questions.py) also check direct and embedded questions, semantic roles, case, PP competition, coordination and strict punctuation.
