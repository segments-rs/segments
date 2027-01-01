<!-- SPDX-FileCopyrightText: 2026 Andrii Co. -->
<!-- SPDX-License-Identifier: PolyForm-Small-Business-1.0.0 -->
<!-- Made by tools/segments/readmes.py from the crate's source. Don't edit here: change the source and run it again. -->

<a href="https://segments.rs"><img src="https://segments.rs/logo.png" align="right" width="72" height="72" alt="segments.rs"></a>

# ed448

Ed448 signatures (RFC 8032, FIPS 186-5): making keys, signing and checking, with a context if there is one, and the variant that takes a hash.

It is stronger than Ed25519 and several times slower. **A signature has one valid form.** The number S must be below the group's order and both points must be written the one right way, so nobody can turn a signature into another that is right too.

- Package: <https://segments.rs/s/ed448>
- Specs: [RFC 8032](https://qed.re/rfc/#8032), [FIPS 186-5](https://qed.re/nist/#fips-186-5)
- Targets: `//crypto/ed448:ed448`

## Use it

With [seg](https://segments.rs/learn/seg.md) (it comes with the [installer](https://segments.rs/install)), in your project's folder, where `MODULE.bazel` is:

```sh
seg add ed448
```

## See also

- [keccak](https://segments.rs/s/keccak) — SHA-3, SHAKE and cSHAKE128 (FIPS 202, SP 800-185)
- [x448](https://segments.rs/s/x448) — X448 key exchange (RFC 7748)
- [ed25519](https://segments.rs/s/ed25519) — Ed25519 signatures (RFC 8032)
- [aws_sigv4](https://segments.rs/s/aws_sigv4) — signing requests to AWS, Signature Version 4
- [brainpool](https://segments.rs/s/brainpool) — ECDSA and ECDH on Brainpool's curves
- [cades](https://segments.rs/s/cades) — CAdES signatures of documents, all levels (EN 319 122)
- [cms](https://segments.rs/s/cms) — signed messages, SignedData of CMS (RFC 5652)
- [dsa](https://segments.rs/s/dsa) — DSA signatures, checked only (FIPS 186-4)
- [dstu4145](https://segments.rs/s/dstu4145) — DSTU 4145 signatures, Ukraine's curves
- [ecdsa](https://segments.rs/s/ecdsa) — ECDSA on NIST's and Brainpool's curves
- [jades](https://segments.rs/s/jades) — JAdES signatures in JSON, all levels (TS 119 182)
- [rsa](https://segments.rs/s/rsa) — RSA signatures (RFC 8017)
