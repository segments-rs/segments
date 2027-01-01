<!-- SPDX-FileCopyrightText: 2026 Andrii Co. -->
<!-- SPDX-License-Identifier: PolyForm-Small-Business-1.0.0 -->
<!-- Made by tools/segments/readmes.py from the crate's source. Don't edit here: change the source and run it again. -->

<a href="https://segments.rs"><img src="https://segments.rs/logo.png" align="right" width="72" height="72" alt="segments.rs"></a>

# brainpool

ECDSA signatures (FIPS 186-5) and key agreement on the Brainpool curves brainpoolP256r1, brainpoolP384r1 and brainpoolP512r1 (RFC 5639), which German identity cards and some trust services use, and on France's FRP256v1.

A signature's one-time secret comes from RFC 6979, with the hash as long as the curve: the same key and digest always give the same signature, and no random bytes are needed. No branch or memory address depends on a private key or on a one-time secret that is used. One that is above the order is drawn again, which shows how often that was.

- Package: <https://segments.rs/s/brainpool>
- Specs: [RFC 5639](https://qed.re/rfc/#5639), [RFC 6979](https://qed.re/rfc/#6979), [FIPS 186-5](https://qed.re/nist/#fips-186-5)
- Targets: `//crypto/brainpool:brainpool`

## Use it

With [seg](https://segments.rs/learn/seg.md) (it comes with the [installer](https://segments.rs/install)), in your project's folder, where `MODULE.bazel` is:

```sh
seg add brainpool
```

## See also

- [hashes](https://segments.rs/s/hashes) — SHA-1, SHA-2 and SHA-3 by name, with HMAC
- [weierstrass](https://segments.rs/s/weierstrass) — arithmetic on short Weierstrass curves
- [ecdsa](https://segments.rs/s/ecdsa) — ECDSA on NIST's and Brainpool's curves
- [dstu4145](https://segments.rs/s/dstu4145) — DSTU 4145 signatures, Ukraine's curves
- [jades](https://segments.rs/s/jades) — JAdES signatures in JSON, all levels (TS 119 182)
- [rsa](https://segments.rs/s/rsa) — RSA signatures (RFC 8017)
- [sm2](https://segments.rs/s/sm2) — SM2 signatures
- [xades](https://segments.rs/s/xades) — XAdES signatures in XML, all levels (EN 319 132)
- [aws_sigv4](https://segments.rs/s/aws_sigv4) — signing requests to AWS, Signature Version 4
- [cades](https://segments.rs/s/cades) — CAdES signatures of documents, all levels (EN 319 122)
- [dsa](https://segments.rs/s/dsa) — DSA signatures, checked only (FIPS 186-4)
- [ecgdsa](https://segments.rs/s/ecgdsa) — ECGDSA signatures (BSI TR-03111)
