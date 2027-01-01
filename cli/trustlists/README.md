<!-- SPDX-FileCopyrightText: 2026 Andrii Co. -->
<!-- SPDX-License-Identifier: PolyForm-Small-Business-1.0.0 -->
<!-- Made by tools/segments/readmes.py from the crate's source. Don't edit here: change the source and run it again. -->

<a href="https://segments.rs"><img src="https://segments.rs/logo.png" align="right" width="72" height="72" alt="segments.rs"></a>

# trustlists

`trustlists`: checks countries' official lists of authorities, and keeps the newest good one of each in a file.

It never uses the network. `--addresses` says what to fetch, and whatever fetches it needn't be trusted: every list is signed, and the trust bundle says by whom. Everything is checked in memory.

- Package: <https://segments.rs/s/trustlists>
- Targets: `//cli/trustlists:trustlists`

## Run it

`seg` adds libraries only — how to run it is on [its page](https://segments.rs/s/trustlists).

## See also

- [args](https://segments.rs/s/args) — command-line argument parsing
- [files](https://segments.rs/s/files) — whole-file input and output for programs
- [keep](https://segments.rs/s/keep) — puts a new file in an old one's place in one step
- [text](https://segments.rs/s/text) — text for the terminal, safe with hostile names
- [certificate](https://segments.rs/s/certificate) — X.509 certificates for document signatures (RFC 5280)
- [tsl](https://segments.rs/s/tsl) — trusted lists of the EU and other countries (TS 119 612)
- [bundle](https://segments.rs/s/bundle) — which authorities to trust, for what, and which are blocked
- [carried](https://segments.rs/s/carried) — the trust bundle itself, for programs to carry
- [lists](https://segments.rs/s/lists) — which official lists of authorities to believe, and the newest of each
- [update](https://segments.rs/s/update) — signed updates of the trust bundle, and who may sign them
- [trustupdate](https://segments.rs/s/trustupdate) — a program that takes signed updates of the trust bundle
- [certpath](https://segments.rs/s/certpath) — certificate paths to a trusted authority (RFC 5280)
