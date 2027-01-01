<!-- SPDX-FileCopyrightText: 2026 Andrii Co. -->
<!-- SPDX-License-Identifier: PolyForm-Small-Business-1.0.0 -->
<!-- Made by tools/segments/readmes.py from the crate's source. Don't edit here: change the source and run it again. -->

<a href="https://segments.rs"><img src="https://segments.rs/logo.png" align="right" width="72" height="72" alt="segments.rs"></a>

# ed25519

Ed25519 signatures (RFC 8032, FIPS 186-5): making keys, signing and checking, with the two variants that take a context or a hash.

**A signature has one valid form.** The number S must be below the group's order and both points must be written the one right way, so nobody can turn a signature into another that is right too. A public key of order 8 or less is refused: such a key would accept a signature for almost any message.

- Package: <https://segments.rs/s/ed25519>
- Specs: [RFC 8032](https://qed.re/rfc/#8032), [FIPS 186-5](https://qed.re/nist/#fips-186-5)
- Targets: `//crypto/ed25519:ed25519`

## Use it

With [seg](https://segments.rs/learn/seg.md) (it comes with the [installer](https://segments.rs/install)), in your project's folder, where `MODULE.bazel` is:

```sh
seg add ed25519
```

## See also

- [sha512](https://segments.rs/s/sha512) — SHA-384, SHA-512, HMAC and HKDF
- [x25519](https://segments.rs/s/x25519) — X25519 key exchange (RFC 7748)
- [ed448](https://segments.rs/s/ed448) — Ed448 signatures (RFC 8032)
- [sign](https://segments.rs/s/sign) — a signer for documents, .p7s
- [cades](https://segments.rs/s/cades) — CAdES signatures of documents, all levels (EN 319 122)
- [sm2](https://segments.rs/s/sm2) — SM2 signatures
- [aws_sigv4](https://segments.rs/s/aws_sigv4) — signing requests to AWS, Signature Version 4
- [brainpool](https://segments.rs/s/brainpool) — ECDSA and ECDH on Brainpool's curves
- [cms](https://segments.rs/s/cms) — signed messages, SignedData of CMS (RFC 5652)
- [contents](https://segments.rs/s/contents) — what is found in a key file
- [dsa](https://segments.rs/s/dsa) — DSA signatures, checked only (FIPS 186-4)
- [dstu4145](https://segments.rs/s/dstu4145) — DSTU 4145 signatures, Ukraine's curves
