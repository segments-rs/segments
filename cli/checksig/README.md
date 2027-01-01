<!-- SPDX-FileCopyrightText: 2026 Andrii Co. -->
<!-- SPDX-License-Identifier: PolyForm-Small-Business-1.0.0 -->
<!-- Made by tools/segments/readmes.py from the crate's source. Don't edit here: change the source and run it again. -->

<a href="https://segments.rs"><img src="https://segments.rs/logo.png" align="right" width="72" height="72" alt="segments.rs"></a>

# checksig

`checksig`: whether a file's signature is right, with a public key of any kind that signed documents have: RSA of 2,048 to 8,192 bits, ECDSA on six curves, Ed25519 and Ed448.

The key is PEM or DER, as `openssl pkey -pubout` writes it, and the signature is in a file of its own, as `openssl dgst -sign` or `openssl pkeyutl -sign` writes it. It says what kind of key it was, and whether the hash is as strong as the key. **It can't say whose key it is:** that takes a certificate, or somebody you trust who gave you the key.

- Package: <https://segments.rs/s/checksig>
- Specs: [RFC 5280](https://qed.re/rfc/#5280)
- Targets: `//cli/checksig:checksig`

## Run it

`seg` adds libraries only — how to run it is on [its page](https://segments.rs/s/checksig).

## See also

- [der](https://segments.rs/s/der) — ASN.1 DER reading and writing (X.690)
- [args](https://segments.rs/s/args) — command-line argument parsing
- [files](https://segments.rs/s/files) — whole-file input and output for programs
- [pem](https://segments.rs/s/pem) — PEM reading and writing (RFC 7468)
- [ecdsa](https://segments.rs/s/ecdsa) — ECDSA on NIST's and Brainpool's curves
- [ed25519](https://segments.rs/s/ed25519) — Ed25519 signatures (RFC 8032)
- [ed448](https://segments.rs/s/ed448) — Ed448 signatures (RFC 8032)
- [hashes](https://segments.rs/s/hashes) — SHA-1, SHA-2 and SHA-3 by name, with HMAC
- [rsa](https://segments.rs/s/rsa) — RSA signatures (RFC 8017)
- [sign](https://segments.rs/s/sign) — a signer for documents, .p7s
- [asn1dump](https://segments.rs/s/asn1dump) — an ASN.1 viewer for certificates, signatures and keys
- [filehash](https://segments.rs/s/filehash) — the hash of a file, as any country has it
