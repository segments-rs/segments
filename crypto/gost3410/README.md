<!-- SPDX-FileCopyrightText: 2026 Andrii Co. -->
<!-- SPDX-License-Identifier: PolyForm-Small-Business-1.0.0 -->
<!-- Made by tools/segments/readmes.py from the crate's source. Don't edit here: change the source and run it again. -->

<a href="https://segments.rs"><img src="https://segments.rs/logo.png" align="right" width="72" height="72" alt="segments.rs"></a>

# gost3410

GOST R 34.10 signatures: the standard of 2001 (RFC 5832), and that of 2012 (RFC 7091), which is the same arithmetic with another hash, and with keys of 512 bits too, in `long`.

A caller hashes the message with `gost34311` for the first and `streebog` for the second. Kazakhstan's standards of the same names have the same arithmetic and curves, and write a signature's bytes in the reverse order. The standard asks for a random one-time secret.

- Package: <https://segments.rs/s/gost3410>
- Specs: [RFC 4357](https://qed.re/rfc/#4357), [RFC 4490](https://qed.re/rfc/#4490), [RFC 5832](https://qed.re/rfc/#5832), [RFC 6979](https://qed.re/rfc/#6979), [RFC 7091](https://qed.re/rfc/#7091), [RFC 7836](https://qed.re/rfc/#7836)
- Targets: `//crypto/gost3410:gost3410`

## Use it

With [seg](https://segments.rs/learn/seg.md) (it comes with the [installer](https://segments.rs/install)), in your project's folder, where `MODULE.bazel` is:

```sh
seg add gost3410
```

## See also

- [hashes](https://segments.rs/s/hashes) — SHA-1, SHA-2 and SHA-3 by name, with HMAC
- [weierstrass](https://segments.rs/s/weierstrass) — arithmetic on short Weierstrass curves
- [ecgdsa](https://segments.rs/s/ecgdsa) — ECGDSA signatures (BSI TR-03111)
- [eckcdsa](https://segments.rs/s/eckcdsa) — EC-KCDSA signatures, Korea's on elliptic curves
- [ed521](https://segments.rs/s/ed521) — Ed521 signatures, as Brazil's certificates have them
- [kcdsa](https://segments.rs/s/kcdsa) — KCDSA signatures, Korea's modulo a prime
- [sm2](https://segments.rs/s/sm2) — SM2 signatures
- [brainpool](https://segments.rs/s/brainpool) — ECDSA and ECDH on Brainpool's curves
- [cades](https://segments.rs/s/cades) — CAdES signatures of documents, all levels (EN 319 122)
- [dsa](https://segments.rs/s/dsa) — DSA signatures, checked only (FIPS 186-4)
- [dstu4145](https://segments.rs/s/dstu4145) — DSTU 4145 signatures, Ukraine's curves
- [ecdsa](https://segments.rs/s/ecdsa) — ECDSA on NIST's and Brainpool's curves
