<!-- SPDX-FileCopyrightText: 2026 Andrii Co. -->
<!-- SPDX-License-Identifier: PolyForm-Small-Business-1.0.0 -->
<!-- Made by tools/segments/readmes.py from the crate's source. Don't edit here: change the source and run it again. -->

<a href="https://segments.rs"><img src="https://segments.rs/logo.png" align="right" width="72" height="72" alt="segments.rs"></a>

# gost28147

GOST 28147-89 (in Ukraine DSTU GOST 28147:2009): a cipher with 64-bit blocks and a 256-bit key, its ECB, counter and feedback modes, its MAC, and the key wrap of Ukraine's encrypted messages.

Ukrainian signatures, key files and tokens made before Kalyna use it. New data should use Kalyna: a 64-bit block is too short for much of it under one key. The standard leaves the substitution open, so `Sbox` is a parameter.

- Package: <https://segments.rs/s/gost28147>
- Specs: [RFC 4357](https://qed.re/rfc/#4357), [RFC 5831](https://qed.re/rfc/#5831), [RFC 3217](https://qed.re/rfc/#3217), [DSTU 4145](https://qed.re/dstu/#4145)
- Targets: `//crypto/gost28147:gost28147`

## Use it

With [seg](https://segments.rs/learn/seg.md) (it comes with the [installer](https://segments.rs/install)), in your project's folder, where `MODULE.bazel` is:

```sh
seg add gost28147
```

## See also

- [gost34311](https://segments.rs/s/gost34311) — the GOST 34.311-95 hash
- [ciphers](https://segments.rs/s/ciphers) — block ciphers by their names, in the usual modes
- [aria](https://segments.rs/s/aria) — the ARIA cipher (KS X 1213)
- [belt](https://segments.rs/s/belt) — the BelT cipher and hash (STB 34.101.31)
- [camellia](https://segments.rs/s/camellia) — the Camellia cipher (RFC 3713)
- [des](https://segments.rs/s/des) — Triple DES decryption for old files
- [kalyna](https://segments.rs/s/kalyna) — the Kalyna cipher (DSTU 7624:2014)
- [lea](https://segments.rs/s/lea) — the LEA cipher (KS X 3246)
- [rc2](https://segments.rs/s/rc2) — RC2 decryption for old files
- [seed](https://segments.rs/s/seed) — the SEED cipher (RFC 4269)
- [sm4](https://segments.rs/s/sm4) — the SM4 cipher (GB/T 32907-2016)
- [aes](https://segments.rs/s/aes) — AES-GCM, AES-CBC and AES key wrap
