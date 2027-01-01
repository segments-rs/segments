<!-- SPDX-FileCopyrightText: 2026 Andrii Co. -->
<!-- SPDX-License-Identifier: PolyForm-Small-Business-1.0.0 -->
<!-- Made by tools/segments/readmes.py from the crate's source. Don't edit here: change the source and run it again. -->

<a href="https://segments.rs"><img src="https://segments.rs/logo.png" align="right" width="72" height="72" alt="segments.rs"></a>

# kcipher2

KCipher-2 (RFC 7008, ISO/IEC 18033-4), the stream cipher of Japan's list of recommended ciphers (CRYPTREC): keys of 128 bits, and a start value of 128 bits that must never be used twice with one key.

It only hides a text. It doesn't show that the text was changed, so send a MAC with it, made over what was encrypted. The key stream is proved to be the one that the RFC defines, written out in `specs/Lib.antt`, however a text is cut into pieces.

- Package: <https://segments.rs/s/kcipher2>
- Specs: [RFC 7008](https://qed.re/rfc/#7008)
- Targets: `//crypto/kcipher2:kcipher2`

## Use it

With [seg](https://segments.rs/learn/seg.md) (it comes with the [installer](https://segments.rs/install)), in your project's folder, where `MODULE.bazel` is:

```sh
seg add kcipher2
```

## See also

- [bytetable](https://segments.rs/s/bytetable) — looking bytes up in a table in constant time
- [camellia](https://segments.rs/s/camellia) — the Camellia cipher (RFC 3713)
- [aria](https://segments.rs/s/aria) — the ARIA cipher (KS X 1213)
- [belt](https://segments.rs/s/belt) — the BelT cipher and hash (STB 34.101.31)
- [hight](https://segments.rs/s/hight) — the HIGHT cipher (ISO/IEC 18033-3)
- [kalyna](https://segments.rs/s/kalyna) — the Kalyna cipher (DSTU 7624:2014)
- [lea](https://segments.rs/s/lea) — the LEA cipher (KS X 3246)
- [seed](https://segments.rs/s/seed) — the SEED cipher (RFC 4269)
- [sm4](https://segments.rs/s/sm4) — the SM4 cipher (GB/T 32907-2016)
- [aes](https://segments.rs/s/aes) — AES-GCM, AES-CBC and AES key wrap
- [ciphers](https://segments.rs/s/ciphers) — block ciphers by their names, in the usual modes
- [gost28147](https://segments.rs/s/gost28147) — the GOST 28147-89 cipher
