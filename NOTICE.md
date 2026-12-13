# Copyright, license and provenance

GG is copyright DFKI GmbH and the respective authors and rights holders named in the source files. The grammar was developed at DFKI and the University of Bonn. The [original README](README) contains the acknowledgements, funding history and bibliography. The original source and the changes in this release are available under the [Lesser General Public License for Linguistic Resources](LICENSE) (SPDX `LGPLLR`), without warranty, including implied warranties of merchantability or fitness for a particular purpose. See sections 12 and 13 of LICENSE for the full disclaimer.

Nicolai Kilian adapted GG on 2026-12-13. The [changelog](CHANGELOG.md), file headers and commits identify the changes. This independent release has no claim to an official DELPH-IN version designation. Preserve the existing notices and include the license when redistributing the grammar. For further modifications, record who changed each file and the date in that file, and keep the modified resource freely licensed under the same terms.

## Upstream snapshot

The source of tag `gg-1311` is the [DELPH-IN SVN archive at r28904](http://svn.delph-in.net/!svn/bc/28904/trunk/dfki/gg/). The import retains the original contents of 168 files. It includes the grammar, lexicon, morphology, tokenization and mapping rules, ACE, PET and LKB configuration files, helper scripts, MaxEnt models, the upstream README and the complete license. The [SHA-256 manifest](docs/gg-1311.sha256) refers to these files at the baseline tag.

The import covers the grammar sources. It omits the generated PET images and TAGS index, the separate data, tsdb and www directories, and the optional deWaC.blm and mrs.blm language models. Those items are outside the ACE parsing build tested here. Neither the ACE executable nor a compiled ACE image is distributed here.

The grammar rules, lexicon and tests contain German text. Retain the original file encodings and line endings when creating a checkout.
