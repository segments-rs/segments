<!-- SPDX-FileCopyrightText: 2026 Andrii Co. -->
<!-- SPDX-License-Identifier: PolyForm-Small-Business-1.0.0 -->
<!-- Made by tools/segments/readmes.py from the crate's source. Don't edit here: change the source and run it again. -->

<a href="https://segments.rs"><img src="https://segments.rs/logo.png" align="right" width="72" height="72" alt="segments.rs"></a>

# enveloped

Encrypted documents: CMS's EnvelopedData (RFC 5652 section 6) and AuthEnvelopedData (RFC 5083).

The document is encrypted with a new key. For each recipient that key is encrypted once more, in the way of the recipient's own key: - DSTU 4145, in the format of Ukraine's rules for protected messages (order 687 of 2020). Both sides' keys agree on a secret, which encrypts the document's key.

- Package: <https://segments.rs/s/enveloped>
- Specs: [RFC 3394](https://qed.re/rfc/#3394), [RFC 4055](https://qed.re/rfc/#4055), [RFC 5083](https://qed.re/rfc/#5083), [RFC 5652](https://qed.re/rfc/#5652), [RFC 5753](https://qed.re/rfc/#5753), [RFC 8017](https://qed.re/rfc/#8017), [RFC 9629](https://qed.re/rfc/#9629), [DSTU 4145](https://qed.re/dstu/#4145), [DSTU 7624](https://qed.re/dstu/#7624)
- Targets: `//pki/enveloped:enveloped`

## Use it

With [seg](https://segments.rs/learn/seg.md) (it comes with the [installer](https://segments.rs/install)), in your project's folder, where `MODULE.bazel` is:

```sh
seg add enveloped
```

## See also

- [der](https://segments.rs/s/der) — ASN.1 DER reading and writing (X.690)
- [aes](https://segments.rs/s/aes) — AES-GCM, AES-CBC and AES key wrap
- [ciphers](https://segments.rs/s/ciphers) — block ciphers by their names, in the usual modes
- [des](https://segments.rs/s/des) — Triple DES decryption for old files
- [dstu4145](https://segments.rs/s/dstu4145) — DSTU 4145 signatures, Ukraine's curves
- [ecdsa](https://segments.rs/s/ecdsa) — ECDSA on NIST's and Brainpool's curves
- [gost28147](https://segments.rs/s/gost28147) — the GOST 28147-89 cipher
- [hashes](https://segments.rs/s/hashes) — SHA-1, SHA-2 and SHA-3 by name, with HMAC
- [kalyna](https://segments.rs/s/kalyna) — the Kalyna cipher (DSTU 7624:2014)
- [rsa](https://segments.rs/s/rsa) — RSA signatures (RFC 8017)
- [pkcs8](https://segments.rs/s/pkcs8) — private keys in PKCS#8
- [refusals](https://segments.rs/s/refusals) — why a key file or a certificate is refused
- [certificate](https://segments.rs/s/certificate) — X.509 certificates for document signatures (RFC 5280)
- [signature](https://segments.rs/s/signature) — signatures in certificates and documents, of any kind
