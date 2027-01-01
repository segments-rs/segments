<!-- SPDX-FileCopyrightText: 2026 Andrii Co. -->
<!-- SPDX-License-Identifier: PolyForm-Small-Business-1.0.0 -->
<!-- Made by tools/segments/readmes.py from the crate's source. Don't edit here: change the source and run it again. -->

<a href="https://segments.rs"><img src="https://segments.rs/logo.png" align="right" width="72" height="72" alt="segments.rs"></a>

# tokens

`tokens`: shows the smart cards and USB keys of this computer, and signs documents with a key that never leaves one.

The library of a token's maker runs in p11-kit's server, a program of its own. `tokens` only talks to that, through a socket on this computer that has to belong to the same user. **A wrong PIN is given once,** and never a second time without somebody asking for it.

- Package: <https://segments.rs/s/tokens>
- Specs: [DSTU 4145](https://qed.re/dstu/#4145)
- Targets: `//cli/tokens:tokens`

## Run it

`seg` adds libraries only — how to run it is on [its page](https://segments.rs/s/tokens).

## See also

- [der](https://segments.rs/s/der) — ASN.1 DER reading and writing (X.690)
- [args](https://segments.rs/s/args) — command-line argument parsing
- [files](https://segments.rs/s/files) — whole-file input and output for programs
- [pkcs11](https://segments.rs/s/pkcs11) — a connection to p11-kit's server on the same computer
- [signing](https://segments.rs/s/signing) — what programs that sign documents have in common
- [text](https://segments.rs/s/text) — text for the terminal, safe with hostile names
- [gost28147](https://segments.rs/s/gost28147) — the GOST 28147-89 cipher
- [keyfile](https://segments.rs/s/keyfile) — key files of every kind
- [p11rpc](https://segments.rs/s/p11rpc) — the messages of p11-kit's server, for keys on tokens (PKCS#11)
- [pkcs8](https://segments.rs/s/pkcs8) — private keys in PKCS#8
- [certificate](https://segments.rs/s/certificate) — X.509 certificates for document signatures (RFC 5280)
- [signature](https://segments.rs/s/signature) — signatures in certificates and documents, of any kind
