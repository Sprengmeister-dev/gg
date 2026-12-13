# Punctuation, tags and clause boundaries

## Question tags

In *Der Mann sieht die Frau mit dem Fernglas, nicht wahr?* the host makes an assertion and the tag asks for confirmation. The host contributes its own event index. The tag has question force and its first argument takes scope over the host through a qeq constraint. See [the tag schemata](../interj-q-tag-schemata.tdl) and [root conditions](../roots.tdl).

The rules require a comma, a lowercase tag and one final question mark. They cover *nicht wahr*, *oder*, *oder nicht* and *stimmt’s*. A verb-first yes/no question accepts *oder nicht?*. The proper name in *Die Oder fließt.* retains its capital letter and its own lexical reading.

## Delimiters and reporting

The analysis addresses gaps in [Kilian, chapter 8](https://www.grin.com/document/114333). The [tokenizer](../rpp/tokenizer.rpp) keeps delimiters available to the grammar. The [types](../quoted-types.tdl), [lexical entries](../quoted-lex.tdl) and [rules](../quoted-rules.tdl) share information about matching pairs via QPAIR. The checks operate with [strict punctuation](../punctswitch.tdl).

A local force on a parenthetical prevents its question mark from determining the host's force. In *Peter schläft (er kommt?).* the outer utterance is an assertion. For direct speech, verb valence constrains the reporting clause. Interrupted speech still needs the supported pairing of quotes and commas. An isolated punctuation test therefore gives limited evidence about unseen combinations.

## Reducing overgeneration

In *Peter schläft – er ist müde.* finite coordination combines the clauses. A verb-second clause cannot use the imperative rule to obtain an extra analysis. Copular predication can contribute an empty list of lexical relations. Degree modifiers attach to the adjective in *Er ist sehr müde.* Coordination still allows differences in scope. Capitalization helps distinguish lowercase *sehr* from a name with the same spelling.

The [test runner](../tests/regression.py) includes both accepted and rejected examples. More detailed checks of derivations, predicate arguments and token boundaries are in the [ACE Explorer tests](https://github.com/Sprengmeister-dev/ace/tree/codex/ace-0.9.34-apple-silicon/explorer).
