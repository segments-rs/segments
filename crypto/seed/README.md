<!-- SPDX-FileCopyrightText: 2026 Andrii Co. -->
<!-- SPDX-License-Identifier: PolyForm-Small-Business-1.0.0 -->
<!-- Made by tools/segments/readmes.py from the crate's source. Don't edit here: change the source and run it again. -->

<a href="https://segments.rs"><img src="https://segments.rs/logo.png" align="right" width="72" height="72" alt="segments.rs"></a>

# seed

SEED (TTAS.KO-12.0004, RFC 4269, ISO/IEC 18033-3), a Korean block cipher: blocks and keys of 128 bits.

The key files and messages of Korea's national PKI use it. New data in Korea should use ARIA or LEA. This crate has the cipher alone.

- Package: <https://segments.rs/s/seed>
- Specs: [RFC 4269](https://qed.re/rfc/#4269)
- Targets: `//crypto/seed:seed`

## Use it

With [seg](https://segments.rs/learn/seg.md) (it comes with the [installer](https://segments.rs/install)), in your project's folder, where `MODULE.bazel` is:

```sh
seg add seed
```

## See also

- [bytetable](https://segments.rs/s/bytetable) — looking bytes up in a table in constant time
- [aria](https://segments.rs/s/aria) — the ARIA cipher (KS X 1213)
- [lea](https://segments.rs/s/lea) — the LEA cipher (KS X 3246)
- [belt](https://segments.rs/s/belt) — the BelT cipher and hash (STB 34.101.31)
- [camellia](https://segments.rs/s/camellia) — the Camellia cipher (RFC 3713)
- [hight](https://segments.rs/s/hight) — the HIGHT cipher (ISO/IEC 18033-3)
- [kalyna](https://segments.rs/s/kalyna) — the Kalyna cipher (DSTU 7624:2014)
- [sm4](https://segments.rs/s/sm4) — the SM4 cipher (GB/T 32907-2016)
- [ciphers](https://segments.rs/s/ciphers) — block ciphers by their names, in the usual modes
- [gost28147](https://segments.rs/s/gost28147) — the GOST 28147-89 cipher
- [gost3412](https://segments.rs/s/gost3412) — the ciphers Kuznyechik and Magma (GOST R 34.12-2015)
- [kcipher2](https://segments.rs/s/kcipher2) — the KCipher-2 stream cipher (RFC 7008)
