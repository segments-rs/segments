<!-- SPDX-FileCopyrightText: 2026 Andrii Co. -->
<!-- SPDX-License-Identifier: PolyForm-Small-Business-1.0.0 -->
<!-- Made by tools/segments/readmes.py from the crate's source. Don't edit here: change the source and run it again. -->

<a href="https://segments.rs"><img src="https://segments.rs/logo.png" align="right" width="72" height="72" alt="segments.rs"></a>

# rc2

RC2 decryption in CBC mode (RFC 2268), for reading old files only: many `.p12` and `.pfx` files from before about 2022 have their certificates encrypted with it, by a key of only 40 bits that anybody can find.

The private key next to them usually has Triple DES. **There is no encryption here, on purpose.** Whatever is read with it should be written with AES.

- Package: <https://segments.rs/s/rc2>
- Specs: [RFC 2268](https://qed.re/rfc/#2268)
- Targets: `//crypto/rc2:rc2`

## Use it

With [seg](https://segments.rs/learn/seg.md) (it comes with the [installer](https://segments.rs/install)), in your project's folder, where `MODULE.bazel` is:

```sh
seg add rc2
```

## See also

- [padding](https://segments.rs/s/padding) — PKCS#7 padding for block ciphers
- [des](https://segments.rs/s/des) — Triple DES decryption for old files
- [ciphers](https://segments.rs/s/ciphers) — block ciphers by their names, in the usual modes
- [gost28147](https://segments.rs/s/gost28147) — the GOST 28147-89 cipher
- [aes](https://segments.rs/s/aes) — AES-GCM, AES-CBC and AES key wrap
- [aria](https://segments.rs/s/aria) — the ARIA cipher (KS X 1213)
- [belt](https://segments.rs/s/belt) — the BelT cipher and hash (STB 34.101.31)
- [bytetable](https://segments.rs/s/bytetable) — looking bytes up in a table in constant time
- [camellia](https://segments.rs/s/camellia) — the Camellia cipher (RFC 3713)
- [dsturound](https://segments.rs/s/dsturound) — the round of Kalyna and Kupyna
- [gost3412](https://segments.rs/s/gost3412) — the ciphers Kuznyechik and Magma (GOST R 34.12-2015)
- [hight](https://segments.rs/s/hight) — the HIGHT cipher (ISO/IEC 18033-3)
