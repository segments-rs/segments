<!-- SPDX-FileCopyrightText: 2026 Andrii Co. -->
<!-- SPDX-License-Identifier: PolyForm-Small-Business-1.0.0 -->
<!-- Made by tools/segments/readmes.py from the crate's source. Don't edit here: change the source and run it again. -->

<a href="https://segments.rs"><img src="https://segments.rs/logo.png" align="right" width="72" height="72" alt="segments.rs"></a>

# gost3412

Russia's two block ciphers, GOST R 34.12-2015 (GOST 34.12-2018): Kuznyechik (RFC 7801) with blocks of 128 bits, and Magma (RFC 8891) with blocks of 64, which is GOST 28147-89 with one fixed substitution and its bytes the other way round.

Keys have 256 bits. This crate has the ciphers alone. `ciphers` has them with modes.

- Package: <https://segments.rs/s/gost3412>
- Specs: [RFC 7801](https://qed.re/rfc/#7801), [RFC 8891](https://qed.re/rfc/#8891)
- Targets: `//crypto/gost3412:gost3412`

## Use it

With [seg](https://segments.rs/learn/seg.md) (it comes with the [installer](https://segments.rs/install)), in your project's folder, where `MODULE.bazel` is:

```sh
seg add gost3412
```

## See also

- [bytetable](https://segments.rs/s/bytetable) — looking bytes up in a table in constant time
- [gost28147](https://segments.rs/s/gost28147) — the GOST 28147-89 cipher
- [aria](https://segments.rs/s/aria) — the ARIA cipher (KS X 1213)
- [belt](https://segments.rs/s/belt) — the BelT cipher and hash (STB 34.101.31)
- [camellia](https://segments.rs/s/camellia) — the Camellia cipher (RFC 3713)
- [kalyna](https://segments.rs/s/kalyna) — the Kalyna cipher (DSTU 7624:2014)
- [lea](https://segments.rs/s/lea) — the LEA cipher (KS X 3246)
- [seed](https://segments.rs/s/seed) — the SEED cipher (RFC 4269)
- [sm4](https://segments.rs/s/sm4) — the SM4 cipher (GB/T 32907-2016)
- [aes](https://segments.rs/s/aes) — AES-GCM, AES-CBC and AES key wrap
- [ciphers](https://segments.rs/s/ciphers) — block ciphers by their names, in the usual modes
- [hight](https://segments.rs/s/hight) — the HIGHT cipher (ISO/IEC 18033-3)
