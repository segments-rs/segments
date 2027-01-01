<!-- SPDX-FileCopyrightText: 2026 Andrii Co. -->
<!-- SPDX-License-Identifier: PolyForm-Small-Business-1.0.0 -->
<!-- Made by tools/segments/readmes.py from the crate's source. Don't edit here: change the source and run it again. -->

<a href="https://segments.rs"><img src="https://segments.rs/logo.png" align="right" width="72" height="72" alt="segments.rs"></a>

# ecgdsa

ECGDSA (BSI TR-03111, section 4.2.2; ISO/IEC 14888-3), Germany's own way to sign on elliptic curves, on the curves of the crate `brainpool`.

**It isn't ECDSA:** its public keys are made in another way, as the base point times 1/d, so a key of one is no key of the other. The one-time secret comes from RFC 6979's generator, with the hash as long as the curve and this scheme's name in it: the same key and digest always give the same signature, no random bytes are needed, and an ECDSA signature with the same number has another secret. Still, **use a private key for one scheme only.**

- Package: <https://segments.rs/s/ecgdsa>
- Specs: [RFC 6979](https://qed.re/rfc/#6979)
- Targets: `//crypto/ecgdsa:ecgdsa`

## Use it

With [seg](https://segments.rs/learn/seg.md) (it comes with the [installer](https://segments.rs/install)), in your project's folder, where `MODULE.bazel` is:

```sh
seg add ecgdsa
```

## See also

- [brainpool](https://segments.rs/s/brainpool) — ECDSA and ECDH on Brainpool's curves
- [hashes](https://segments.rs/s/hashes) — SHA-1, SHA-2 and SHA-3 by name, with HMAC
- [weierstrass](https://segments.rs/s/weierstrass) — arithmetic on short Weierstrass curves
- [eckcdsa](https://segments.rs/s/eckcdsa) — EC-KCDSA signatures, Korea's on elliptic curves
- [ed521](https://segments.rs/s/ed521) — Ed521 signatures, as Brazil's certificates have them
- [gost3410](https://segments.rs/s/gost3410) — GOST R 34.10 signatures, on 256-bit and 512-bit curves
- [kcdsa](https://segments.rs/s/kcdsa) — KCDSA signatures, Korea's modulo a prime
- [sm2](https://segments.rs/s/sm2) — SM2 signatures
- [cades](https://segments.rs/s/cades) — CAdES signatures of documents, all levels (EN 319 122)
- [dsa](https://segments.rs/s/dsa) — DSA signatures, checked only (FIPS 186-4)
- [dstu4145](https://segments.rs/s/dstu4145) — DSTU 4145 signatures, Ukraine's curves
- [ecdsa](https://segments.rs/s/ecdsa) — ECDSA on NIST's and Brainpool's curves
