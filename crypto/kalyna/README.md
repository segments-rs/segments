<!-- SPDX-FileCopyrightText: 2026 Andrii Co. -->
<!-- SPDX-License-Identifier: PolyForm-Small-Business-1.0.0 -->
<!-- Made by tools/segments/readmes.py from the crate's source. Don't edit here: change the source and run it again. -->

<a href="https://segments.rs"><img src="https://segments.rs/logo.png" align="right" width="72" height="72" alt="segments.rs"></a>

# kalyna

Kalyna (DSTU 7624:2014), Ukraine's block cipher: blocks of 128, 256 and 512 bits with keys of the same or twice that length, up to 512 bits.

It has all ten modes of the standard (ECB, CTR, CFB, CMAC, CBC, OFB, GCM with GMAC, CCM, XTS and KW) and `Dstu7624Wrap`, the key wrap of Ukraine's encrypted messages. Names follow the standard's: Kalyna-256/512 has blocks of 256 bits and a key of 512. Modes work in place.

- Package: <https://segments.rs/s/kalyna>
- Specs: [DSTU 7624](https://qed.re/dstu/#7624)
- Targets: `//crypto/kalyna:kalyna`

## Use it

With [seg](https://segments.rs/learn/seg.md) (it comes with the [installer](https://segments.rs/install)), in your project's folder, where `MODULE.bazel` is:

```sh
seg add kalyna
```

## See also

- [dsturound](https://segments.rs/s/dsturound) — the round of Kalyna and Kupyna
- [aria](https://segments.rs/s/aria) — the ARIA cipher (KS X 1213)
- [belt](https://segments.rs/s/belt) — the BelT cipher and hash (STB 34.101.31)
- [camellia](https://segments.rs/s/camellia) — the Camellia cipher (RFC 3713)
- [lea](https://segments.rs/s/lea) — the LEA cipher (KS X 3246)
- [seed](https://segments.rs/s/seed) — the SEED cipher (RFC 4269)
- [sm4](https://segments.rs/s/sm4) — the SM4 cipher (GB/T 32907-2016)
- [ciphers](https://segments.rs/s/ciphers) — block ciphers by their names, in the usual modes
- [gost28147](https://segments.rs/s/gost28147) — the GOST 28147-89 cipher
- [gost3412](https://segments.rs/s/gost3412) — the ciphers Kuznyechik and Magma (GOST R 34.12-2015)
- [hight](https://segments.rs/s/hight) — the HIGHT cipher (ISO/IEC 18033-3)
- [kcipher2](https://segments.rs/s/kcipher2) — the KCipher-2 stream cipher (RFC 7008)
