<!-- SPDX-FileCopyrightText: 2026 Andrii Co. -->
<!-- SPDX-License-Identifier: PolyForm-Small-Business-1.0.0 -->
<!-- Made by tools/segments/readmes.py from the crate's source. Don't edit here: change the source and run it again. -->

<a href="https://segments.rs"><img src="https://segments.rs/logo.png" align="right" width="72" height="72" alt="segments.rs"></a>

# pkcs8

Private keys as files hold them.

All of today's files have PKCS#8 (RFC 5208 and 5958) inside: `read` takes it apart, and `Key::read` makes a key of it that can be used. `read_encrypted` and `seal` are for a key with a password.

- Package: <https://segments.rs/s/pkcs8>
- Specs: [RFC 5208](https://qed.re/rfc/#5208), [RFC 5915](https://qed.re/rfc/#5915), [RFC 5958](https://qed.re/rfc/#5958), [RFC 8017](https://qed.re/rfc/#8017), [RFC 8410](https://qed.re/rfc/#8410), [DSTU 4145](https://qed.re/dstu/#4145)
- Targets: `//keys/pkcs8:pkcs8`

## Use it

With [seg](https://segments.rs/learn/seg.md) (it comes with the [installer](https://segments.rs/install)), in your project's folder, where `MODULE.bazel` is:

```sh
seg add pkcs8
```

## See also

- [der](https://segments.rs/s/der) — ASN.1 DER reading and writing (X.690)
- [dstu4145](https://segments.rs/s/dstu4145) — DSTU 4145 signatures, Ukraine's curves
- [ecdsa](https://segments.rs/s/ecdsa) — ECDSA on NIST's and Brainpool's curves
- [ed25519](https://segments.rs/s/ed25519) — Ed25519 signatures (RFC 8032)
- [ed448](https://segments.rs/s/ed448) — Ed448 signatures (RFC 8032)
- [gost28147](https://segments.rs/s/gost28147) — the GOST 28147-89 cipher
- [hashes](https://segments.rs/s/hashes) — SHA-1, SHA-2 and SHA-3 by name, with HMAC
- [rsa](https://segments.rs/s/rsa) — RSA signatures (RFC 8017)
- [x25519](https://segments.rs/s/x25519) — X25519 key exchange (RFC 7748)
- [x448](https://segments.rs/s/x448) — X448 key exchange (RFC 7748)
- [pbes](https://segments.rs/s/pbes) — encryption with a password in key files
- [refusals](https://segments.rs/s/refusals) — why a key file or a certificate is refused
