# Capitalization in GG 1314

## What changes for *Lest das mal!*

In the [previous image](https://github.com/Sprengmeister-dev/gg/tree/5d30a83c637449847c09558fe957b344f6e36e79), both spellings produced the same seven trees. In the new image the spelling determines which lexical entries survive.

| Input | Trees | Role of *das* | Last word |
| --- | ---: | --- | --- |
| *Lest das mal!* | 2 | Demonstrative object | Particle `_mal_a_rel` |
| *Lest das Mal!* | 5 | Article | Temporal noun `_mal-n_n_rel` |
| *lest das mal!* | 0 | | Lowercase sentence onset |
| *Lest Das mal!* | 0 | | Medial capital on a demonstrative |

One reading with the particle is a plural command. The other uses the existing `topic-drop-comp-rule` with an unexpressed second-person plural subject, roughly *[Ihr] lest das mal!* The case constraints leave the ranking and clause rules unchanged. The noun entry also allows temporal modification. The five trees for *Mal* make no claim about five equally natural meanings or coverage of the sense “mark”.

## Where the information lives

1. [Token mapping](../tmr/class.tdl) classifies spelling before case folding for dictionary lookup. It distinguishes sentence boundaries, quoted titles, single-word mentions and possible terms of address. Ordinary words inside a sentence receive a more specific case type. The original `+CARG` and character offsets remain available.
2. [Lexical filters](../lfr.tdl) check individual inflected edges against their own token. They can remove the noun *Gefahren* while retaining the participle *gefahren*. A known form with an unexpected capital would otherwise activate an invented proper name. The filters suppress competing guesses before deleting incompatible native edges. The same checks apply to tagged input.
3. [Modifier spelling](../tmt.tdl) constrains adjective attachment in [the head–adjunct construction](../rule-types.tdl). This keeps *der alte Mann* and *der Alte* apart. A capitalized adjective remains available to nominalization. Lowercase elliptical readings can also be licensed by the existing silent-noun construction. Particles use the same spelling constraint, with lexical freedom for *recht/Recht* and *unrecht/Unrecht*. The lexicon includes the deverbal noun *Lesen* and gives *Deutsch* the noun inflection used by *Englisch*.
4. Within a sentence, capitalized *Sie* can use GG's plural agreement. It cannot select the third-person feminine singular reading. The existing agreement analysis does not encode a separate politeness meaning. Sentence-initial *Sie* remains ambiguous.

The default works with stock ACE. The companion fork's `--ignore-case` skips the additional `strict_case_` mapping rules for a single run. This leaves the earlier name filters and `strictpunct` active. The Explorer passes the chosen mode to feature reconstruction and tagged retries. Reloading the page restores the default.

## Measurement and limits

The three existing test tables contain 540 input rows. Both images parse 490. Raw trees decrease from 1,677 to 1,658 and per-input canonical MRS groups from 1,355 to 1,340. All changes are confined to [five rows](../tests/capitalization-changes.tsv). Three lose noun readings of *gefahren*. One loses adjective readings of *Licht*. The spaced *Kosten - Nutzen - Analyse* loses two analyses treating *Nutzen* as an inserted name. Its compound analysis remains. The [test instructions](../tests/README.md) describe replication.

These checks evaluate individual readings. A sentence can still parse if it permits a name, a quotation, an ellipsis or a nominalization. Unknown names remain guesses. The rules cover alphabetic tokens, short initialisms and the second component of lexical combinations such as *nach Hause*. Longer all-caps dictionary entries include ordinary surnames and cities, so their dictionary casing alone cannot identify acronyms reliably. Exact brand spelling, arbitrary compounds and all internal positions of longer multiword entries are outside this check.
