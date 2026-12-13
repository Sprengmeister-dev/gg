# Swiss spelling and strong verb inflection in GG 1314

The baseline is d578f3d. Two independent failures prevent *Ich weiss nicht, worüber sie sich unterhalten haben.* from receiving its intended reading. The lexicon expects *weiß*. Both verb entries for *unterhalten* select regular inflection, predicting the participle *unterhaltet*. Changing the spelling alone leaves the second failure in place.

## Token mapping

After case processing, the rules in `tmr/case.tdl` retain the input edge and offer a dictionary lookup with one *ss* read as *ß*. The original string, offsets and case information survive. Number agreement distinguishes *Die Masse ist gross* from *Die Masse sind gross* (plural of *Maß*). Neither interpretation takes lexical priority.

For words with several sites the rules try the last and first pair, including overlapping pairs in *Grossstadt*. This bounds the extra edges per source token at two. It does not cover every possible compound with internal or repeated substitutions. The mapping accepts both conventions in the same sentence. It does not check consistency across a document.

The alternative edge has type `swiss_trait`. Historical spelling rules and 54 legacy entries with current *ss* counterparts require `direct_trait` on the relevant token. This prevents a round trip through pre-reform spelling, including the second token in *ein bisschen*. Direct input such as *Rußland* remains available. Proper names and other lexical homographs can still be ambiguous.

## Inflection

A review of lexical stems, inflection classes and participle suffixes identified 178 entries for 92 stems with irregular participles lacking an extra *ge-*. The subtype `vclass-irr-no-ge` inherits finite inflection and fixes P to minus. The ordinary irregular participle rule requires P plus. A separate rule enumerates the attested stem alternations for the new class. No unrestricted prefix deletion is involved. This preserves *gehalten* alongside *behalten*, *unterhalten*, *behielt* and *unterhält*. The change also extends the ordinary participle table and corrects auxiliary selection for several intransitives including *schmelzen* and *zerfallen*. This review does not certify every finite form or every sense in the lexicon.

## Verification

Run the [regression suite](../tests/README.md). The 61 new inputs compare raw MRS multisets for spelling pairs after removing character offsets. They also check historical alternatives, auxiliary selection, capitalization, comma placement and malformed participles. In the target sentence one derivation must combine interrogative *wissen*, *worüber*, reflexive *sich*, the topic-selecting verb and the perfect. Both spellings have four trees. The other three use the transitive entry. These tests preserve the distinction for further valence work.

The 540 inputs from imperative-comparison.tsv, attachment.tsv and imperative-cases.tsv retained 490 successful parses and 1,658 trees. The MRS multiset for each input matched the baseline. This comparison measures stability on previously tested inputs, not coverage in a representative Swiss corpus.
