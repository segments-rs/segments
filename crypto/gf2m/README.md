<!-- SPDX-FileCopyrightText: 2026 Andrii Co. -->
<!-- SPDX-License-Identifier: PolyForm-Small-Business-1.0.0 -->
<!-- Made by tools/segments/readmes.py from the crate's source. Don't edit here: change the source and run it again. -->

<a href="https://segments.rs"><img src="https://segments.rs/logo.png" align="right" width="72" height="72" alt="segments.rs"></a>

# gf2m

The binary fields GF(2^m) of Ukraine's signature standard, DSTU 4145-2002, for m from 163 to 431.

An element is a polynomial over GF(2) of degree below m, its lowest coefficient in the lowest bit of the first word. Some of the standard's curves write their elements in an optimal normal basis. `from_normal` and `to_normal` convert those, and all arithmetic is on polynomials.

- Package: <https://segments.rs/s/gf2m>
- Specs: [DSTU 4145](https://qed.re/dstu/#4145)
- Targets: `//crypto/gf2m:gf2m`

## Use it

With [seg](https://segments.rs/learn/seg.md) (it comes with the [installer](https://segments.rs/install)), in your project's folder, where `MODULE.bazel` is:

```sh
seg add gf2m
```

## See also

- [dstu4145](https://segments.rs/s/dstu4145) — DSTU 4145 signatures, Ukraine's curves
- [weierstrass](https://segments.rs/s/weierstrass) — arithmetic on short Weierstrass curves
- [bign](https://segments.rs/s/bign) — bign signatures (STB 34.101.45), Belarus's curves
- [brainpool](https://segments.rs/s/brainpool) — ECDSA and ECDH on Brainpool's curves
- [ecgdsa](https://segments.rs/s/ecgdsa) — ECGDSA signatures (BSI TR-03111)
- [eckcdsa](https://segments.rs/s/eckcdsa) — EC-KCDSA signatures, Korea's on elliptic curves
- [ed521](https://segments.rs/s/ed521) — Ed521 signatures, as Brazil's certificates have them
- [gost3410](https://segments.rs/s/gost3410) — GOST R 34.10 signatures, on 256-bit and 512-bit curves
- [p256](https://segments.rs/s/p256) — P-256 ECDSA signing and ECDH
- [p384](https://segments.rs/s/p384) — P-384 ECDSA and ECDH
- [p521](https://segments.rs/s/p521) — P-521 ECDSA and ECDH
- [sm2](https://segments.rs/s/sm2) — SM2 signatures
