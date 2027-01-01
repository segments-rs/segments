<!-- SPDX-FileCopyrightText: 2026 Andrii Co. -->
<!-- SPDX-License-Identifier: PolyForm-Small-Business-1.0.0 -->
<!-- Made by tools/segments/readmes.py from the crate's source. Don't edit here: change the source and run it again. -->

<a href="https://segments.rs"><img src="https://segments.rs/logo.png" align="right" width="72" height="72" alt="segments.rs"></a>

# belt

BelT, Belarus's cipher (STB 34.101.31): blocks of 128 bits, and keys of 128, 192 or 256.

With it come the modes that documents and messages use: the counter, the feedback mode, the counter with a MAC over text and header (`seal` and `open`, the standard's DWP), the MAC by itself, the key wrap, keys made from other keys, and the hash of 256 bits. No branch or memory address depends on a key or on what is encrypted. The cipher and the hash are proved to be what the standard defines, written out in `specs/Lib.antt`, and decryption to undo encryption.

- Package: <https://segments.rs/s/belt>
- Targets: `//crypto/belt:belt`

## Use it

With [seg](https://segments.rs/learn/seg.md) (it comes with the [installer](https://segments.rs/install)), in your project's folder, where `MODULE.bazel` is:

```sh
seg add belt
```

## See also

- [bytetable](https://segments.rs/s/bytetable) — looking bytes up in a table in constant time
- [aria](https://segments.rs/s/aria) — the ARIA cipher (KS X 1213)
- [camellia](https://segments.rs/s/camellia) — the Camellia cipher (RFC 3713)
- [kalyna](https://segments.rs/s/kalyna) — the Kalyna cipher (DSTU 7624:2014)
- [lea](https://segments.rs/s/lea) — the LEA cipher (KS X 3246)
- [seed](https://segments.rs/s/seed) — the SEED cipher (RFC 4269)
- [sm4](https://segments.rs/s/sm4) — the SM4 cipher (GB/T 32907-2016)
- [ciphers](https://segments.rs/s/ciphers) — block ciphers by their names, in the usual modes
- [gost28147](https://segments.rs/s/gost28147) — the GOST 28147-89 cipher
- [gost3412](https://segments.rs/s/gost3412) — the ciphers Kuznyechik and Magma (GOST R 34.12-2015)
- [hight](https://segments.rs/s/hight) — the HIGHT cipher (ISO/IEC 18033-3)
- [kcipher2](https://segments.rs/s/kcipher2) — the KCipher-2 stream cipher (RFC 7008)
