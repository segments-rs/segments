<!-- SPDX-FileCopyrightText: 2026 Andrii Co. -->
<!-- SPDX-License-Identifier: PolyForm-Small-Business-1.0.0 -->
<!-- Made by tools/segments/readmes.py from the crate's source. Don't edit here: change the source and run it again. -->

<a href="https://segments.rs"><img src="https://segments.rs/logo.png" align="right" width="72" height="72" alt="segments.rs"></a>

# sign

`sign`: signs a document with a key from a file, and writes the signature to a file of its own, or with the document inside.

The signature is CAdES B-B: it names the signer's certificate by its hash. `extend` adds time stamps and evidence to it. A Ukrainian key signs with DSTU 4145 over Kupyna.

- Package: <https://segments.rs/s/sign>
- Specs: [DSTU 4145](https://qed.re/dstu/#4145)
- Targets: `//cli/sign:sign`

## Run it

`seg` adds libraries only — how to run it is on [its page](https://segments.rs/s/sign).

## See also

- [args](https://segments.rs/s/args) — command-line argument parsing
- [files](https://segments.rs/s/files) — whole-file input and output for programs
- [signing](https://segments.rs/s/signing) — what programs that sign documents have in common
- [gost28147](https://segments.rs/s/gost28147) — the GOST 28147-89 cipher
- [keyfile](https://segments.rs/s/keyfile) — key files of every kind
- [pbes](https://segments.rs/s/pbes) — encryption with a password in key files
- [pkcs8](https://segments.rs/s/pkcs8) — private keys in PKCS#8
- [signature](https://segments.rs/s/signature) — signatures in certificates and documents, of any kind
- [cades](https://segments.rs/s/cades) — CAdES signatures of documents, all levels (EN 319 122)
- [checksig](https://segments.rs/s/checksig) — a checker of RSA, ECDSA and EdDSA signatures
- [pdfedit](https://segments.rs/s/pdfedit) — fills in PDF forms, puts notes on pages, and makes PDF files from text
- [verify](https://segments.rs/s/verify) — a checker of signed documents, .p7s and .p7m
