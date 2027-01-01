<!-- SPDX-FileCopyrightText: 2026 Andrii Co. -->
<!-- SPDX-License-Identifier: PolyForm-Small-Business-1.0.0 -->
<!-- Made by tools/segments/readmes.py from the crate's source. Don't edit here: change the source and run it again. -->

<a href="https://segments.rs"><img src="https://segments.rs/logo.png" align="right" width="72" height="72" alt="segments.rs"></a>

# ecdsa

ECDSA signatures (FIPS 186-5) for programs that learn the curve and the hash from the file they read: seven curves (P-256, P-384, P-521, three Brainpool ones and France's FRP256v1), any hash of `hashes`, and both ways to write a signature.

**A signature is only as strong as the weaker of its curve and its hash.** So `sign` refuses a hash that is weaker than the curve. Checking takes any but SHA-1, since old documents have such pairs.

- Package: <https://segments.rs/s/ecdsa>
- Specs: [FIPS 186-5](https://qed.re/nist/#fips-186-5), [SP 800-56A](https://qed.re/nist/#sp-800-56a)
- Targets: `//crypto/ecdsa:ecdsa`

## Use it

With [seg](https://segments.rs/learn/seg.md) (it comes with the [installer](https://segments.rs/install)), in your project's folder, where `MODULE.bazel` is:

```sh
seg add ecdsa
```

## See also

- [brainpool](https://segments.rs/s/brainpool) — ECDSA and ECDH on Brainpool's curves
- [hashes](https://segments.rs/s/hashes) — SHA-1, SHA-2 and SHA-3 by name, with HMAC
- [p256](https://segments.rs/s/p256) — P-256 ECDSA signing and ECDH
- [p384](https://segments.rs/s/p384) — P-384 ECDSA and ECDH
- [p521](https://segments.rs/s/p521) — P-521 ECDSA and ECDH
- [dstu4145](https://segments.rs/s/dstu4145) — DSTU 4145 signatures, Ukraine's curves
- [jades](https://segments.rs/s/jades) — JAdES signatures in JSON, all levels (TS 119 182)
- [pades](https://segments.rs/s/pades) — PAdES signatures in PDF files, all levels (EN 319 142)
- [rsa](https://segments.rs/s/rsa) — RSA signatures (RFC 8017)
- [sm2](https://segments.rs/s/sm2) — SM2 signatures
- [xades](https://segments.rs/s/xades) — XAdES signatures in XML, all levels (EN 319 132)
- [aws_sigv4](https://segments.rs/s/aws_sigv4) — signing requests to AWS, Signature Version 4
