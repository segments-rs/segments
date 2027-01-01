<!-- SPDX-FileCopyrightText: 2026 Andrii Co. -->
<!-- SPDX-License-Identifier: PolyForm-Small-Business-1.0.0 -->
<!-- Made by tools/segments/readmes.py from the crate's source. Don't edit here: change the source and run it again. -->

<a href="https://segments.rs"><img src="https://segments.rs/logo.png" align="right" width="72" height="72" alt="segments.rs"></a>

# padding

The padding that fills a message up to whole blocks before it is encrypted (PKCS#7, RFC 5652 section 6.3): one to a whole block of bytes, each of them saying how many there are.

**Padding tells nothing about who wrote a message.** A program that says "wrong padding" to whoever sends it ciphertexts lets them decrypt others (Vaudenay, 2002). So check a MAC or a signature first where there is one, and give the same answer for wrong padding as for any other failure.

- Package: <https://segments.rs/s/padding>
- Specs: [RFC 5652](https://qed.re/rfc/#5652)
- Targets: `//crypto/padding:padding`

## Use it

With [seg](https://segments.rs/learn/seg.md) (it comes with the [installer](https://segments.rs/install)), in your project's folder, where `MODULE.bazel` is:

```sh
seg add padding
```

## See also

- [des](https://segments.rs/s/des) — Triple DES decryption for old files
- [rc2](https://segments.rs/s/rc2) — RC2 decryption for old files
- [aes](https://segments.rs/s/aes) — AES-GCM, AES-CBC and AES key wrap
- [aria](https://segments.rs/s/aria) — the ARIA cipher (KS X 1213)
- [belt](https://segments.rs/s/belt) — the BelT cipher and hash (STB 34.101.31)
- [bytetable](https://segments.rs/s/bytetable) — looking bytes up in a table in constant time
- [camellia](https://segments.rs/s/camellia) — the Camellia cipher (RFC 3713)
- [ciphers](https://segments.rs/s/ciphers) — block ciphers by their names, in the usual modes
- [dsturound](https://segments.rs/s/dsturound) — the round of Kalyna and Kupyna
- [gost28147](https://segments.rs/s/gost28147) — the GOST 28147-89 cipher
- [gost3412](https://segments.rs/s/gost3412) — the ciphers Kuznyechik and Magma (GOST R 34.12-2015)
- [hight](https://segments.rs/s/hight) — the HIGHT cipher (ISO/IEC 18033-3)
