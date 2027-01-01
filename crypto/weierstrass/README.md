<!-- SPDX-FileCopyrightText: 2026 Andrii Co. -->
<!-- SPDX-License-Identifier: PolyForm-Small-Business-1.0.0 -->
<!-- Made by tools/segments/readmes.py from the crate's source. Don't edit here: change the source and run it again. -->

<a href="https://segments.rs"><img src="https://segments.rs/logo.png" align="right" width="72" height="72" alt="segments.rs"></a>

# weierstrass

The arithmetic of elliptic curves y² = x³ + ax + b over prime fields of 256, 384 and 512 bits.

It is for the crates that sign on such curves, `brainpool`, `gost3410` and `sm2`, and not for programs: it checks little of what it gets. Numbers are up to eight 64-bit limbs in Montgomery form, and points are projective. Every sum is by the complete formula of Renes, Costello and Batina (2016, Algorithm 1), which has no special cases among points of odd order.

- Package: <https://segments.rs/s/weierstrass>
- Specs: [RFC 6979](https://qed.re/rfc/#6979), [FIPS 186-5](https://qed.re/nist/#fips-186-5)
- Targets: `//crypto/weierstrass:weierstrass`

## Use it

With [seg](https://segments.rs/learn/seg.md) (it comes with the [installer](https://segments.rs/install)), in your project's folder, where `MODULE.bazel` is:

```sh
seg add weierstrass
```

## See also

- [hashes](https://segments.rs/s/hashes) — SHA-1, SHA-2 and SHA-3 by name, with HMAC
- [brainpool](https://segments.rs/s/brainpool) — ECDSA and ECDH on Brainpool's curves
- [gf2m](https://segments.rs/s/gf2m) — binary fields for DSTU 4145
- [bign](https://segments.rs/s/bign) — bign signatures (STB 34.101.45), Belarus's curves
- [dstu4145](https://segments.rs/s/dstu4145) — DSTU 4145 signatures, Ukraine's curves
- [ecgdsa](https://segments.rs/s/ecgdsa) — ECGDSA signatures (BSI TR-03111)
- [eckcdsa](https://segments.rs/s/eckcdsa) — EC-KCDSA signatures, Korea's on elliptic curves
- [ed521](https://segments.rs/s/ed521) — Ed521 signatures, as Brazil's certificates have them
- [gost3410](https://segments.rs/s/gost3410) — GOST R 34.10 signatures, on 256-bit and 512-bit curves
- [p256](https://segments.rs/s/p256) — P-256 ECDSA signing and ECDH
- [p384](https://segments.rs/s/p384) — P-384 ECDSA and ECDH
- [p521](https://segments.rs/s/p521) — P-521 ECDSA and ECDH
