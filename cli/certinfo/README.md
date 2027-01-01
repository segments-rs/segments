<!-- SPDX-FileCopyrightText: 2026 Andrii Co. -->
<!-- SPDX-License-Identifier: PolyForm-Small-Business-1.0.0 -->
<!-- Made by tools/segments/readmes.py from the crate's source. Don't edit here: change the source and run it again. -->

<a href="https://segments.rs"><img src="https://segments.rs/logo.png" align="right" width="72" height="72" alt="segments.rs"></a>

# certinfo

`certinfo`: says what is in certificates, revocation lists, status answers (OCSP) and time stamps.

With `--root` it also says whether the first certificate is good: signed by a trusted authority, valid, and not taken back. It says the same about time stamps. The other certificates, lists and answers are what it judges by.

- Package: <https://segments.rs/s/certinfo>
- Targets: `//cli/certinfo:certinfo`

## Run it

`seg` adds libraries only — how to run it is on [its page](https://segments.rs/s/certinfo).

## See also

- [der](https://segments.rs/s/der) — ASN.1 DER reading and writing (X.690)
- [oid](https://segments.rs/s/oid) — object identifier names with their sources
- [args](https://segments.rs/s/args) — command-line argument parsing
- [files](https://segments.rs/s/files) — whole-file input and output for programs
- [parts](https://segments.rs/s/parts) — splitting files into their PEM and DER parts
- [text](https://segments.rs/s/text) — text for the terminal, safe with hostile names
- [gost28147](https://segments.rs/s/gost28147) — the GOST 28147-89 cipher
- [gost34311](https://segments.rs/s/gost34311) — the GOST 34.311-95 hash
- [hashes](https://segments.rs/s/hashes) — SHA-1, SHA-2 and SHA-3 by name, with HMAC
- [refusals](https://segments.rs/s/refusals) — why a key file or a certificate is refused
- [certificate](https://segments.rs/s/certificate) — X.509 certificates for document signatures (RFC 5280)
- [certpath](https://segments.rs/s/certpath) — certificate paths to a trusted authority (RFC 5280)
- [cmp](https://segments.rs/s/cmp) — asking a Ukrainian provider for a key's certificate
- [cms](https://segments.rs/s/cms) — signed messages, SignedData of CMS (RFC 5652)
- [crl](https://segments.rs/s/crl) — certificate revocation lists (RFC 5280)
- [ocsp](https://segments.rs/s/ocsp) — certificate status questions and answers (RFC 6960)
- [providers](https://segments.rs/s/providers) — addresses of Ukraine's signature providers
- [revocation](https://segments.rs/s/revocation) — whether a certificate was taken back
- [signature](https://segments.rs/s/signature) — signatures in certificates and documents, of any kind
- [tsp](https://segments.rs/s/tsp) — time stamps (RFC 3161)
