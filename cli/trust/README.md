<!-- SPDX-FileCopyrightText: 2026 Andrii Co. -->
<!-- SPDX-License-Identifier: PolyForm-Small-Business-1.0.0 -->
<!-- Made by tools/segments/readmes.py from the crate's source. Don't edit here: change the source and run it again. -->

<a href="https://segments.rs"><img src="https://segments.rs/logo.png" align="right" width="72" height="72" alt="segments.rs"></a>

# trust

`trust`: which authorities the trust bundle has, for what, and under whose rules; what happened to them, and why; who vouches for a certificate; and what changed between two bundles.

It never uses the network. The bundle is the one that this program was built with, unless `--bundle` names a file, or `--store` one with signed updates. It exits with 0 if it found something, if somebody vouches for the certificate, or if two bundles are the same.

- Package: <https://segments.rs/s/trust>
- Specs: [DSTU 4145](https://qed.re/dstu/#4145)
- Targets: `//cli/trust:trust`

## Run it

`seg` adds libraries only — how to run it is on [its page](https://segments.rs/s/trust).

## See also

- [der](https://segments.rs/s/der) — ASN.1 DER reading and writing (X.690)
- [args](https://segments.rs/s/args) — command-line argument parsing
- [files](https://segments.rs/s/files) — whole-file input and output for programs
- [parts](https://segments.rs/s/parts) — splitting files into their PEM and DER parts
- [text](https://segments.rs/s/text) — text for the terminal, safe with hostile names
- [refusals](https://segments.rs/s/refusals) — why a key file or a certificate is refused
- [cades](https://segments.rs/s/cades) — CAdES signatures of documents, all levels (EN 319 122)
- [certificate](https://segments.rs/s/certificate) — X.509 certificates for document signatures (RFC 5280)
- [certpath](https://segments.rs/s/certpath) — certificate paths to a trusted authority (RFC 5280)
- [bundle](https://segments.rs/s/bundle) — which authorities to trust, for what, and which are blocked
- [carried](https://segments.rs/s/carried) — the trust bundle itself, for programs to carry
- [update](https://segments.rs/s/update) — signed updates of the trust bundle, and who may sign them
