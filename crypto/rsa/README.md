<!-- SPDX-FileCopyrightText: 2026 Andrii Co. -->
<!-- SPDX-License-Identifier: PolyForm-Small-Business-1.0.0 -->
<!-- Made by tools/segments/readmes.py from the crate's source. Don't edit here: change the source and run it again. -->

<a href="https://segments.rs"><img src="https://segments.rs/logo.png" align="right" width="72" height="72" alt="segments.rs"></a>

# rsa

RSA signatures (RFC 8017): checking them with keys of 2,048 to 8,192 bits, and making them.

Both kinds are here, RSASSA-PKCS1-v1_5 and RSASSA-PSS, with any hash of `hashes` but SHA-1, which only DNSSEC's `verify_short_sha1` takes. `verify_short_md5` is for telling what a retired DNSSEC signature is, and nothing should trust one. **For signed documents and key files,** use `PublicKey` and `PrivateKey`.

- Package: <https://segments.rs/s/rsa>
- Specs: [RFC 8017](https://qed.re/rfc/#8017), [RFC 3110](https://qed.re/rfc/#3110), [RFC 5702](https://qed.re/rfc/#5702), [RFC 6944](https://qed.re/rfc/#6944), [RFC 8446](https://qed.re/rfc/#8446), [RFC 9905](https://qed.re/rfc/#9905)
- Targets: `//crypto/rsa:rsa`

## Use it

With [seg](https://segments.rs/learn/seg.md) (it comes with the [installer](https://segments.rs/install)), in your project's folder, where `MODULE.bazel` is:

```sh
seg add rsa
```

## See also

- [hashes](https://segments.rs/s/hashes) — SHA-1, SHA-2 and SHA-3 by name, with HMAC
- [modular](https://segments.rs/s/modular) — arithmetic modulo large odd numbers, by Montgomery's method
- [sha256](https://segments.rs/s/sha256) — SHA-256, HMAC and HKDF
- [readable](https://segments.rs/s/readable) — readable constants, made when a crate is built
- [brainpool](https://segments.rs/s/brainpool) — ECDSA and ECDH on Brainpool's curves
- [dstu4145](https://segments.rs/s/dstu4145) — DSTU 4145 signatures, Ukraine's curves
- [ecdsa](https://segments.rs/s/ecdsa) — ECDSA on NIST's and Brainpool's curves
- [jades](https://segments.rs/s/jades) — JAdES signatures in JSON, all levels (TS 119 182)
- [sm2](https://segments.rs/s/sm2) — SM2 signatures
- [xades](https://segments.rs/s/xades) — XAdES signatures in XML, all levels (EN 319 132)
- [aws_sigv4](https://segments.rs/s/aws_sigv4) — signing requests to AWS, Signature Version 4
- [cades](https://segments.rs/s/cades) — CAdES signatures of documents, all levels (EN 319 122)
