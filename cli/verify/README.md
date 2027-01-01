<!-- SPDX-FileCopyrightText: 2026 Andrii Co. -->
<!-- SPDX-License-Identifier: PolyForm-Small-Business-1.0.0 -->
<!-- Made by tools/segments/readmes.py from the crate's source. Don't edit here: change the source and run it again. -->

<a href="https://segments.rs"><img src="https://segments.rs/logo.png" align="right" width="72" height="72" alt="segments.rs"></a>

# verify

`verify`: says who signed a document, when, and whether that holds: for signatures in a file of their own (`.p7s`), in PDF, XML and JSON, in containers (`.asice`), and for messages that have the document inside.

For each signature it says what was found by each rule, and why. It never uses the network. Which authorities to trust is in the trust bundle that this program was built with, or in another one (`--bundle`), or in one with signed updates (`--store`), or in files that `--root` names, and then only those count.

- Package: <https://segments.rs/s/verify>
- Targets: `//cli/verify:verify`

## Run it

`seg` adds libraries only — how to run it is on [its page](https://segments.rs/s/verify).

## See also

- [der](https://segments.rs/s/der) — ASN.1 DER reading and writing (X.690)
- [args](https://segments.rs/s/args) — command-line argument parsing
- [files](https://segments.rs/s/files) — whole-file input and output for programs
- [findings](https://segments.rs/s/findings) — who signed a file, in words for people and for programs
- [formats](https://segments.rs/s/formats) — what kind of signed file this is
- [parts](https://segments.rs/s/parts) — splitting files into their PEM and DER parts
- [text](https://segments.rs/s/text) — text for the terminal, safe with hostile names
- [ukrainian](https://segments.rs/s/ukrainian) — what verify says, in Ukrainian
- [refusals](https://segments.rs/s/refusals) — why a key file or a certificate is refused
- [document](https://segments.rs/s/document) — the objects of a PDF file, read strictly (ISO 32000-2)
- [regimes](https://segments.rs/s/regimes) — under which countries' laws a signature counts, and as what
- [validate](https://segments.rs/s/validate) — a report for each signature of a document (EN 319 102)
- [bundle](https://segments.rs/s/bundle) — which authorities to trust, for what, and which are blocked
- [carried](https://segments.rs/s/carried) — the trust bundle itself, for programs to carry
- [update](https://segments.rs/s/update) — signed updates of the trust bundle, and who may sign them
