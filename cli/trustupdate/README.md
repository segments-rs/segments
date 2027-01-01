<!-- SPDX-FileCopyrightText: 2026 Andrii Co. -->
<!-- SPDX-License-Identifier: PolyForm-Small-Business-1.0.0 -->
<!-- Made by tools/segments/readmes.py from the crate's source. Don't edit here: change the source and run it again. -->

<a href="https://segments.rs"><img src="https://segments.rs/logo.png" align="right" width="72" height="72" alt="segments.rs"></a>

# trustupdate

`trustupdate`: checks signed updates of the trust bundle, and puts those that are right into a file, the store, which `verify --store` and `trust --store` read.

It never uses the network. Something else fetches the files, and it needn't be trusted: each file is signed by several keys, and this program knows them. Everything is checked in memory.

- Package: <https://segments.rs/s/trustupdate>
- Targets: `//cli/trustupdate:trustupdate`

## Run it

`seg` adds libraries only — how to run it is on [its page](https://segments.rs/s/trustupdate).

## See also

- [args](https://segments.rs/s/args) — command-line argument parsing
- [files](https://segments.rs/s/files) — whole-file input and output for programs
- [keep](https://segments.rs/s/keep) — puts a new file in an old one's place in one step
- [text](https://segments.rs/s/text) — text for the terminal, safe with hostile names
- [bundle](https://segments.rs/s/bundle) — which authorities to trust, for what, and which are blocked
- [carried](https://segments.rs/s/carried) — the trust bundle itself, for programs to carry
- [update](https://segments.rs/s/update) — signed updates of the trust bundle, and who may sign them
- [trustlists](https://segments.rs/s/trustlists) — checks countries' official lists and keeps the newest good ones
- [trust](https://segments.rs/s/trust) — a program that shows, explains and compares trust bundles
- [certpath](https://segments.rs/s/certpath) — certificate paths to a trusted authority (RFC 5280)
- [lists](https://segments.rs/s/lists) — which official lists of authorities to believe, and the newest of each
- [qualified](https://segments.rs/s/qualified) — whether a certificate was a qualified one, by a trusted list (TS 119 615)
