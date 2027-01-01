<!-- SPDX-FileCopyrightText: 2026 Andrii Co. -->
<!-- SPDX-License-Identifier: PolyForm-Small-Business-1.0.0 -->
<!-- Made by tools/segments/readmes.py from the crate's source. Don't edit here: change the source and run it again. -->

<a href="https://segments.rs"><img src="https://segments.rs/logo.png" align="right" width="72" height="72" alt="segments.rs"></a>

# x448

X448 (RFC 7748): Diffie-Hellman on Curve448, by the Montgomery ladder.

p = 2^448 - 2^224 - 1. A field element is eight 56-bit limbs, which are also its 56 bytes seven at a time, and 2^448 = 2^224 + 1 mod p folds a product's upper half onto its lower: limb k ≥ 8 adds to limbs k - 8 and k - 4. The ladder swaps by masks, so no branch and no index depends on the scalar or the point.

- Package: <https://segments.rs/s/x448>
- Specs: [RFC 7748](https://qed.re/rfc/#7748), [RFC 8446](https://qed.re/rfc/#8446)
- Targets: `//crypto/x448:x448`

## Use it

With [seg](https://segments.rs/learn/seg.md) (it comes with the [installer](https://segments.rs/install)), in your project's folder, where `MODULE.bazel` is:

```sh
seg add x448
```

## See also

- [x25519](https://segments.rs/s/x25519) — X25519 key exchange (RFC 7748)
- [bign](https://segments.rs/s/bign) — bign signatures (STB 34.101.45), Belarus's curves
- [brainpool](https://segments.rs/s/brainpool) — ECDSA and ECDH on Brainpool's curves
- [dstu4145](https://segments.rs/s/dstu4145) — DSTU 4145 signatures, Ukraine's curves
- [ecgdsa](https://segments.rs/s/ecgdsa) — ECGDSA signatures (BSI TR-03111)
- [eckcdsa](https://segments.rs/s/eckcdsa) — EC-KCDSA signatures, Korea's on elliptic curves
- [ed521](https://segments.rs/s/ed521) — Ed521 signatures, as Brazil's certificates have them
- [gf2m](https://segments.rs/s/gf2m) — binary fields for DSTU 4145
- [gost3410](https://segments.rs/s/gost3410) — GOST R 34.10 signatures, on 256-bit and 512-bit curves
- [p256](https://segments.rs/s/p256) — P-256 ECDSA signing and ECDH
- [p384](https://segments.rs/s/p384) — P-384 ECDSA and ECDH
- [p521](https://segments.rs/s/p521) — P-521 ECDSA and ECDH
