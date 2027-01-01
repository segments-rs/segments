<!-- SPDX-FileCopyrightText: 2026 Andrii Co. -->
<!-- SPDX-License-Identifier: PolyForm-Small-Business-1.0.0 -->
<!-- Made by tools/segments/readmes.py from the crate's source. Don't edit here: change the source and run it again. -->

<a href="https://segments.rs"><img src="https://segments.rs/logo.png" align="right" width="72" height="72" alt="segments.rs"></a>

# ciphers

Block ciphers behind one type, for programs that learn from a file or a message which one to use, and the modes that these use.

| Cipher | From | Keys, in bits | Blocks, in bytes | |---|---|---|---| | AES | United States | 128, 192, 256 | 16 | | ARIA, LEA | South Korea | 128, 192, 256 | 16 | | SEED | South Korea | 128 | 16 | | HIGHT | South Korea | 128 | 8 | | Camellia | Japan | 128, 192, 256 | 16 | | SM4 | China | 128 | 16 | | Kuznyechik | Russia | 256 | 16 | | Magma | Russia | 256 | 8 | - **CBC, CTR, OFB and CFB only hide.** Whoever can change what is sent can change what comes out. Use GCM or CCM for something new, or check a MAC over everything that was sent before you decrypt it.

- Package: <https://segments.rs/s/ciphers>
- Specs: [RFC 3610](https://qed.re/rfc/#3610), [SP 800-38B](https://qed.re/nist/#sp-800-38b), [SP 800-38D](https://qed.re/nist/#sp-800-38d)
- Targets: `//crypto/ciphers:ciphers`

## Use it

With [seg](https://segments.rs/learn/seg.md) (it comes with the [installer](https://segments.rs/install)), in your project's folder, where `MODULE.bazel` is:

```sh
seg add ciphers
```

## See also

- [aes](https://segments.rs/s/aes) — AES-GCM, AES-CBC and AES key wrap
- [aria](https://segments.rs/s/aria) — the ARIA cipher (KS X 1213)
- [camellia](https://segments.rs/s/camellia) — the Camellia cipher (RFC 3713)
- [gost3412](https://segments.rs/s/gost3412) — the ciphers Kuznyechik and Magma (GOST R 34.12-2015)
- [hight](https://segments.rs/s/hight) — the HIGHT cipher (ISO/IEC 18033-3)
- [lea](https://segments.rs/s/lea) — the LEA cipher (KS X 3246)
- [padding](https://segments.rs/s/padding) — PKCS#7 padding for block ciphers
- [seed](https://segments.rs/s/seed) — the SEED cipher (RFC 4269)
- [sm4](https://segments.rs/s/sm4) — the SM4 cipher (GB/T 32907-2016)
- [gost28147](https://segments.rs/s/gost28147) — the GOST 28147-89 cipher
- [belt](https://segments.rs/s/belt) — the BelT cipher and hash (STB 34.101.31)
- [des](https://segments.rs/s/des) — Triple DES decryption for old files
