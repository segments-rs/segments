<!-- SPDX-FileCopyrightText: 2026 Andrii Co. -->
<!-- SPDX-License-Identifier: PolyForm-Small-Business-1.0.0 -->
<!-- Made by tools/segments/readmes.py from the crate's source. Don't edit here: change the source and run it again. -->

<a href="https://segments.rs"><img src="https://segments.rs/logo.png" align="right" width="72" height="72" alt="segments.rs"></a>

# bytetable

Looks bytes up in a table of 256, in constant time.

An inner part of the crates for block ciphers whose tables have no short formula, such as `sm4` and `belt`. Each byte is looked up in all sixteen rows of the table, with an index that is past the end, and so gives 0, in all rows but its own. Such a lookup is a byte shuffle in the machine code.

- Package: <https://segments.rs/s/bytetable>
- Targets: `//crypto/bytetable:bytetable`

## Use it

With [seg](https://segments.rs/learn/seg.md) (it comes with the [installer](https://segments.rs/install)), in your project's folder, where `MODULE.bazel` is:

```sh
seg add bytetable
```

## See also

- [ciphers](https://segments.rs/s/ciphers) — block ciphers by their names, in the usual modes
- [aes](https://segments.rs/s/aes) — AES-GCM, AES-CBC and AES key wrap
- [aria](https://segments.rs/s/aria) — the ARIA cipher (KS X 1213)
- [belt](https://segments.rs/s/belt) — the BelT cipher and hash (STB 34.101.31)
- [camellia](https://segments.rs/s/camellia) — the Camellia cipher (RFC 3713)
- [des](https://segments.rs/s/des) — Triple DES decryption for old files
- [dsturound](https://segments.rs/s/dsturound) — the round of Kalyna and Kupyna
- [gost28147](https://segments.rs/s/gost28147) — the GOST 28147-89 cipher
- [gost3412](https://segments.rs/s/gost3412) — the ciphers Kuznyechik and Magma (GOST R 34.12-2015)
- [hight](https://segments.rs/s/hight) — the HIGHT cipher (ISO/IEC 18033-3)
- [kalyna](https://segments.rs/s/kalyna) — the Kalyna cipher (DSTU 7624:2014)
- [kcipher2](https://segments.rs/s/kcipher2) — the KCipher-2 stream cipher (RFC 7008)
