<!-- SPDX-FileCopyrightText: 2026 Andrii Co. -->
<!-- SPDX-License-Identifier: PolyForm-Small-Business-1.0.0 -->
<!-- Made by tools/segments/readmes.py from the crate's source. Don't edit here: change the source and run it again. -->

<a href="https://segments.rs"><img src="https://segments.rs/logo.png" align="right" width="72" height="72" alt="segments.rs"></a>

# envelope

`envelope`: encrypts a document so that only the owners of some certificates can read it, and decrypts what others encrypted for a key.

It does that for Ukrainian keys (DSTU 4145), in the format that Ukrainian programs use, and for RSA and elliptic-curve keys with AES. `seal` first looks at whose certificate each one is: an authority that the trust bundle confirms has to vouch for it, or one that `--root` names. `--store` takes the bundle's signed updates too.

- Package: <https://segments.rs/s/envelope>
- Specs: [DSTU 4145](https://qed.re/dstu/#4145)
- Targets: `//cli/envelope:envelope`

## Run it

`seg` adds libraries only — how to run it is on [its page](https://segments.rs/s/envelope).

## See also

- [args](https://segments.rs/s/args) — command-line argument parsing
- [files](https://segments.rs/s/files) — whole-file input and output for programs
- [parts](https://segments.rs/s/parts) — splitting files into their PEM and DER parts
- [signing](https://segments.rs/s/signing) — what programs that sign documents have in common
- [text](https://segments.rs/s/text) — text for the terminal, safe with hostile names
- [dstu4145](https://segments.rs/s/dstu4145) — DSTU 4145 signatures, Ukraine's curves
- [hashes](https://segments.rs/s/hashes) — SHA-1, SHA-2 and SHA-3 by name, with HMAC
- [keyfile](https://segments.rs/s/keyfile) — key files of every kind
- [pbes](https://segments.rs/s/pbes) — encryption with a password in key files
- [pkcs8](https://segments.rs/s/pkcs8) — private keys in PKCS#8
- [refusals](https://segments.rs/s/refusals) — why a key file or a certificate is refused
- [certificate](https://segments.rs/s/certificate) — X.509 certificates for document signatures (RFC 5280)
- [certpath](https://segments.rs/s/certpath) — certificate paths to a trusted authority (RFC 5280)
- [cms](https://segments.rs/s/cms) — signed messages, SignedData of CMS (RFC 5652)
- [enveloped](https://segments.rs/s/enveloped) — encrypted messages (CMS, RFC 5652 and 5083), Ukraine's format too
- [signature](https://segments.rs/s/signature) — signatures in certificates and documents, of any kind
- [bundle](https://segments.rs/s/bundle) — which authorities to trust, for what, and which are blocked
- [carried](https://segments.rs/s/carried) — the trust bundle itself, for programs to carry
- [update](https://segments.rs/s/update) — signed updates of the trust bundle, and who may sign them
