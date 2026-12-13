# Changelog

## GG 1312 · 2026-12-13

Independent adaptation by Nicolai Kilian. Each step below is a separate commit. The supplied ACE configuration continues to use `strictpunct`.

1. [Tree labels](https://github.com/Sprengmeister-dev/gg/commit/2eba7e9a6d3a6b001cf4715934c99f5b00ba3833) · Use GG's `SYNSEM LOC` path for the category of an extracted constituent.
2. [Question tags](https://github.com/Sprengmeister-dev/gg/commit/a512c384e213e3efe617f165f1d90c1a8b084d89) · Reconnect the tag and host through MRS scope. Constrain punctuation, host types and case.
3. [Punctuation](https://github.com/Sprengmeister-dev/gg/commit/013dde5b7a3b868e676e038b1a40bbf9d451872d) · Add matching quotation marks, reporting clauses, parentheticals, dashes and ellipses.
4. [Disambiguation](https://github.com/Sprengmeister-dev/gg/commit/cbdd80b5e5deb648d89f352a077810517cdfde48) · Constrain clause coordination, nominalized adjectives, degree modifiers and competing proper-name readings.
5. [Participles](https://github.com/Sprengmeister-dev/gg/commit/9a48513f7c83705175e740f16018c4a0406749b4) · Link an object state to its holder and distinguish it from an auxiliary perfect.
6. [PP attachment](https://github.com/Sprengmeister-dev/gg/commit/8589afa62a305a10a083615579a31a59fb403f14) · Limit equivalent sites in transparent auxiliary chains. Retain fronted phrases and finite verb-final combinations.

The Explorer's optional passive ranking is a separate software change. It leaves ACE ranks and all grammar readings accessible.

## GG 1311 · upstream snapshot

[Imported from DELPH-IN SVN r28904](https://github.com/Sprengmeister-dev/gg/commit/6e0d2e426e3720483bccfb25d72f116634d6e887). The grammar files in this tag are unmodified. See [NOTICE.md](NOTICE.md) for scope and licensing.
