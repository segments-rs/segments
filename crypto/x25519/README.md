<!-- SPDX-FileCopyrightText: 2026 Andrii Co. -->
<!-- SPDX-License-Identifier: PolyForm-Small-Business-1.0.0 -->
<!-- Made by tools/segments/readmes.py from the crate's source. Don't edit here: change the source and run it again. -->

<a href="https://segments.rs"><img src="https://segments.rs/logo.png" align="right" width="72" height="72" alt="segments.rs"></a>

# x25519

X25519 (RFC 7748): Diffie-Hellman on Curve25519, by the Montgomery ladder.

A field element is five 51-bit limbs, and a product is summed in 128 bits. The ladder swaps by masks, so no branch and no index depends on the scalar or the point. The arithmetic uses wrapping operations, so no proof has to carry the limbs' bounds; the tests check the results.

- Package: <https://segments.rs/s/x25519>
- Specs: [RFC 7748](https://qed.re/rfc/#7748), [RFC 8446](https://qed.re/rfc/#8446)
- Targets: `//crypto/x25519:x25519`

## Use it

With [seg](https://segments.rs/learn/seg.md) (it comes with the [installer](https://segments.rs/install)), in your project's folder, where `MODULE.bazel` is:

```sh
seg add x25519
```

## See also

- [x448](https://segments.rs/s/x448) — X448 key exchange (RFC 7748)
- [p256](https://segments.rs/s/p256) — P-256 ECDSA signing and ECDH
- [bign](https://segments.rs/s/bign) — bign signatures (STB 34.101.45), Belarus's curves
- [brainpool](https://segments.rs/s/brainpool) — ECDSA and ECDH on Brainpool's curves
- [dstu4145](https://segments.rs/s/dstu4145) — DSTU 4145 signatures, Ukraine's curves
- [ecgdsa](https://segments.rs/s/ecgdsa) — ECGDSA signatures (BSI TR-03111)
- [eckcdsa](https://segments.rs/s/eckcdsa) — EC-KCDSA signatures, Korea's on elliptic curves
- [ed521](https://segments.rs/s/ed521) — Ed521 signatures, as Brazil's certificates have them
- [gf2m](https://segments.rs/s/gf2m) — binary fields for DSTU 4145
- [gost3410](https://segments.rs/s/gost3410) — GOST R 34.10 signatures, on 256-bit and 512-bit curves
- [p384](https://segments.rs/s/p384) — P-384 ECDSA and ECDH
- [p521](https://segments.rs/s/p521) — P-521 ECDSA and ECDH
