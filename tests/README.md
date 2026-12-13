# Regression tests

Compile the image following the [build instructions](../README.md#parse-a-sentence) and run

```sh
python3 tests/regression.py --ace /path/to/ace build/gg.dat
```

The runner uses only the Python standard library. It checks 88 attachment examples and 12 controls, including punctuation errors, a river name, tags, clause coordination and selected MRS predicates. The parser runs with the native grammar, without lexical retry or display preferences. A resource limit or an incomplete run fails the test.

In [attachment.tsv](attachment.tsv), *before* means the grammar after the [participles change](https://github.com/Sprengmeister-dev/gg/commit/9a48513f7c83705175e740f16018c4a0406749b4) and *after* means GG 1312. Both count raw trees. The *groups* column records the shared number of distinct canonical MRS structures. Two inputs failed to parse with both grammars and remain in this suite as observations. They are not negative grammaticality judgments.

## Check full semantic equivalence

The standalone test checks raw counts and selected semantic facts. For full per-sentence equality use the [ACE comparison script](https://github.com/Sprengmeister-dev/ace/blob/codex/ace-0.9.34-apple-silicon/apple-silicon/check_adjunction.py). With this Git checkout in a directory named `gg` beside the built ACE fork, run from the ACE repository root. The source checkout needs the intermediate commits.

```sh
mkdir -p build/gg-before
git -C ../gg archive 9a48513 | tar -x -C build/gg-before
build/ace -g build/gg-before/ace/config.parse.tdl -G build/before.dat
build/ace -g ../gg/ace/config.parse.tdl -G build/gg.dat
python3 apple-silicon/check_adjunction.py build/before.dat build/gg.dat
```

The comparison retains predicates, argument links, variable properties and scope constraints while ignoring variable names, character offsets and relation order. The intended result is 86 of 88 inputs parsed, 1,183 trees reduced to 623 and all 450 groups retained.
