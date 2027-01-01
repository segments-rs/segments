<!-- SPDX-FileCopyrightText: 2026 Andrii Co. -->
<!-- SPDX-License-Identifier: PolyForm-Small-Business-1.0.0 -->
<!-- Made by tools/segments/readmes.py from the crate's source. Don't edit here: change the source and run it again. -->

<a href="https://segments.rs"><img src="https://segments.rs/logo.png" align="right" width="72" height="72" alt="segments.rs"></a>

# national

Signatures of countries that have algorithms of their own, as certificates and signed documents name them.

`signature` asks this crate for everything that it doesn't know itself, so most programs only see that one.

- Package: <https://segments.rs/s/national>
- Specs: [RFC 4357](https://qed.re/rfc/#4357), [RFC 4491](https://qed.re/rfc/#4491), [RFC 9215](https://qed.re/rfc/#9215)
- Targets: `//pki/national:national`

## Use it

With [seg](https://segments.rs/learn/seg.md) (it comes with the [installer](https://segments.rs/install)), in your project's folder, where `MODULE.bazel` is:

```sh
seg add national
```

## See also

- [der](https://segments.rs/s/der) — ASN.1 DER reading and writing (X.690)
- [readable](https://segments.rs/s/readable) — readable constants, made when a crate is built
- [bash](https://segments.rs/s/bash) — the hash bash (STB 34.101.77)
- [belt](https://segments.rs/s/belt) — the BelT cipher and hash (STB 34.101.31)
- [bign](https://segments.rs/s/bign) — bign signatures (STB 34.101.45), Belarus's curves
- [ecgdsa](https://segments.rs/s/ecgdsa) — ECGDSA signatures (BSI TR-03111)
- [eckcdsa](https://segments.rs/s/eckcdsa) — EC-KCDSA signatures, Korea's on elliptic curves
- [ed521](https://segments.rs/s/ed521) — Ed521 signatures, as Brazil's certificates have them
- [gost28147](https://segments.rs/s/gost28147) — the GOST 28147-89 cipher
- [gost3410](https://segments.rs/s/gost3410) — GOST R 34.10 signatures, on 256-bit and 512-bit curves
- [gost34311](https://segments.rs/s/gost34311) — the GOST 34.311-95 hash
- [has160](https://segments.rs/s/has160) — the HAS-160 hash, for old signatures
- [hashes](https://segments.rs/s/hashes) — SHA-1, SHA-2 and SHA-3 by name, with HMAC
- [kcdsa](https://segments.rs/s/kcdsa) — KCDSA signatures, Korea's modulo a prime
- [sm2](https://segments.rs/s/sm2) — SM2 signatures
- [sm3](https://segments.rs/s/sm3) — the SM3 hash
- [streebog](https://segments.rs/s/streebog) — the GOST R 34.11-2012 hash, Streebog
- [refusals](https://segments.rs/s/refusals) — why a key file or a certificate is refused
