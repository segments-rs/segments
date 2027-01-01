<!-- SPDX-FileCopyrightText: 2026 Andrii Co. -->
<!-- SPDX-License-Identifier: PolyForm-Small-Business-1.0.0 -->
<!-- Made by tools/segments/readmes.py from the crate's source. Don't edit here: change the source and run it again. -->

<a href="https://segments.rs"><img src="https://segments.rs/logo.png" align="right" width="72" height="72" alt="segments.rs"></a>

# eckcdsa

EC-KCDSA (TTAK.KO-12.0015, ISO/IEC 14888-3), Korea's signatures on elliptic curves, on P-224 and P-256.

**It isn't ECDSA:** its public keys are made in another way, as the base point times 1/d, and the start of the public key is hashed before the message. The one-time secret comes from RFC 6979's generator, of the key and the message's hash, so no random bytes are needed. The standard lets the signer choose it.

- Package: <https://segments.rs/s/eckcdsa>
- Specs: [RFC 6979](https://qed.re/rfc/#6979)
- Targets: `//crypto/eckcdsa:eckcdsa`

## Use it

With [seg](https://segments.rs/learn/seg.md) (it comes with the [installer](https://segments.rs/install)), in your project's folder, where `MODULE.bazel` is:

```sh
seg add eckcdsa
```

## See also

- [has160](https://segments.rs/s/has160) — the HAS-160 hash, for old signatures
- [hashes](https://segments.rs/s/hashes) — SHA-1, SHA-2 and SHA-3 by name, with HMAC
- [lsh](https://segments.rs/s/lsh) — the LSH hashes (KS X 3262)
- [weierstrass](https://segments.rs/s/weierstrass) — arithmetic on short Weierstrass curves
- [kcdsa](https://segments.rs/s/kcdsa) — KCDSA signatures, Korea's modulo a prime
- [ecgdsa](https://segments.rs/s/ecgdsa) — ECGDSA signatures (BSI TR-03111)
- [ed521](https://segments.rs/s/ed521) — Ed521 signatures, as Brazil's certificates have them
- [gost3410](https://segments.rs/s/gost3410) — GOST R 34.10 signatures, on 256-bit and 512-bit curves
- [sm2](https://segments.rs/s/sm2) — SM2 signatures
- [brainpool](https://segments.rs/s/brainpool) — ECDSA and ECDH on Brainpool's curves
- [cades](https://segments.rs/s/cades) — CAdES signatures of documents, all levels (EN 319 122)
- [dsa](https://segments.rs/s/dsa) — DSA signatures, checked only (FIPS 186-4)
