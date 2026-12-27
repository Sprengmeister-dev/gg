# Copyright, license and provenance

GG is copyright DFKI GmbH and the respective authors and rights holders named in the source files. The grammar was developed at DFKI and the University of Bonn. The [original README](README) contains the acknowledgements, funding history and bibliography. The original source and the changes in this release are available under the [Lesser General Public License for Linguistic Resources](LICENSE) (SPDX `LGPLLR`), without warranty, including implied warranties of merchantability or fitness for a particular purpose. See sections 12 and 13 of LICENSE for the full disclaimer.

Nicolai Kilian adapted GG on 2026-12-13. The [changelog](CHANGELOG.md), file headers and commits identify the changes. This independent release has no claim to an official DELPH-IN version designation. Preserve the existing notices and include the license when redistributing the grammar. For further modifications, record who changed each file and the date in that file, and keep the modified resource freely licensed under the same terms.

## Upstream snapshot

The source of tag `gg-1311` is the [DELPH-IN SVN archive at r28904](http://svn.delph-in.net/!svn/bc/28904/trunk/dfki/gg/). The import retains the original contents of 168 files. It includes the grammar, lexicon, morphology, tokenization and mapping rules, ACE, PET and LKB configuration files, helper scripts, MaxEnt models, the upstream README and the complete license. The [SHA-256 manifest](docs/gg-1311.sha256) refers to these files at the baseline tag.

The import covers the grammar sources. It omits the generated PET images and TAGS index, the separate data, tsdb and www directories, and the optional deWaC.blm and mrs.blm language models. Those items are outside the ACE parsing build tested here. Neither the ACE executable nor a compiled ACE image is distributed here.

The grammar rules, lexicon and tests contain German text. Retain the original file encodings and line endings when creating a checkout.

## Additional lexical resources

The grammar uses several data sources with their own attribution and reuse terms.
Retain the source notices and per-lemma links in the generated files.

* [German Wiktionary contributors](https://de.wiktionary.org/) and
  [English Wiktionary contributors](https://en.wiktionary.org/), via
  [Kaikki and Wiktextract](https://kaikki.org/dictionary/German/).
  Adaptations of these data in the [German inventory](docs/wiktionary.md),
  [abstract noun selection](docs/abstract-nouns.md),
  [adjective inventory](scripts/property_adjectives.tsv) and
  [generated adjective entries](property-adjectives.tdl) are under
  [CC BY-SA 4.0](https://creativecommons.org/licenses/by-sa/4.0/).
* [GeoNames](https://www.geonames.org/) supplies geographical names for
  [derived adjective forms](place-adjectives.tdl) and
  [multiword geographical names](multiword-places.tdl), selected from
  [cities500](https://download.geonames.org/export/dump/cities500.zip),
  [CC BY 4.0](https://creativecommons.org/licenses/by/4.0/).
* [Berlin Open Data, Landesamt für Bürger- und Ordnungsangelegenheiten](https://github.com/berlin/haeufige-vornamen-berlin/tree/34ce79c5eccb7bc1f24087a7a3edb1a100bf39e4),
  [CC BY 3.0 DE](https://creativecommons.org/licenses/by/3.0/de/).
  Counts from 2012–2023 were aggregated and filtered for the
  [bound given-name construction](tmr/registered-names.tdl).
* [US Social Security Administration](https://www.ssa.gov/oact/babynames/limits.html).
  The [supplementary given names](tmr/us-given-names.tdl) use aggregates
  from 1900–2020, with the data snapshot and transformation recorded in
  [the generator](scripts/international_names.py).
* [Wikidata family names](https://names.toolforge.org/) via Sascha Brawer's
  [Wikidata Names](https://github.com/brawer/wikidata-names), CC0 for the
  data. [Selection](scripts/news_family_names.py) used the given-name
  resources above and the [Leipzig Corpora Collection](https://wortschatz.uni-leipzig.de/)
  German News 2022 sample for supporting occurrences. No news text
  is included. See [measurement notes](docs/news-coverage.md).
