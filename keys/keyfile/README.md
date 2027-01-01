<!-- SPDX-FileCopyrightText: 2026 Andrii Co. -->
<!-- SPDX-License-Identifier: PolyForm-Small-Business-1.0.0 -->
<!-- Made by tools/segments/readmes.py from the crate's source. Don't edit here: change the source and run it again. -->

<a href="https://segments.rs"><img src="https://segments.rs/logo.png" align="right" width="72" height="72" alt="segments.rs"></a>

# keyfile

Opens a key file of any kind: PKCS#12 (`.p12`, `.pfx`), IIT's `Key-6.dat`, Java's `.jks`, and single keys and certificates in PEM or DER.

**What a file is shows from its contents,** never from its name: a `Key-6.dat` is often a PKCS#12 file these days, and a `.pfx` may be anything. A file often has two keys, one to sign and one to decrypt. `signing` finds the first of them: by the certificates in the file, by where IIT's format has it, or because there is no other.

- Package: <https://segments.rs/s/keyfile>
- Specs: [DSTU 4145](https://qed.re/dstu/#4145)
- Targets: `//keys/keyfile:keyfile`

## Use it

With [seg](https://segments.rs/learn/seg.md) (it comes with the [installer](https://segments.rs/install)), in your project's folder, where `MODULE.bazel` is:

```sh
seg add keyfile
```

## See also

- [ber](https://segments.rs/s/ber) — ASN.1 BER to DER (X.690)
- [der](https://segments.rs/s/der) — ASN.1 DER reading and writing (X.690)
- [pem](https://segments.rs/s/pem) — PEM reading and writing (RFC 7468)
- [gost34311](https://segments.rs/s/gost34311) — the GOST 34.311-95 hash
- [hashes](https://segments.rs/s/hashes) — SHA-1, SHA-2 and SHA-3 by name, with HMAC
- [kupyna](https://segments.rs/s/kupyna) — the Kupyna hash (DSTU 7564:2014)
- [contents](https://segments.rs/s/contents) — what is found in a key file
- [iit](https://segments.rs/s/iit) — Ukraine's Key-6.dat key files
- [jks](https://segments.rs/s/jks) — Java keystore (JKS) reading
- [pbes](https://segments.rs/s/pbes) — encryption with a password in key files
- [pkcs12](https://segments.rs/s/pkcs12) — PKCS#12 (PFX) reading and writing
- [pkcs8](https://segments.rs/s/pkcs8) — private keys in PKCS#8
- [refusals](https://segments.rs/s/refusals) — why a key file or a certificate is refused
