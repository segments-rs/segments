<!-- SPDX-FileCopyrightText: 2026 Andrii Co. -->
<!-- SPDX-License-Identifier: PolyForm-Small-Business-1.0.0 -->
<!-- Made by tools/segments/readmes.py from the crate's source. Don't edit here: change the source and run it again. -->

<a href="https://segments.rs"><img src="https://segments.rs/logo.png" align="right" width="72" height="72" alt="segments.rs"></a>

# dsturound

The round that Ukraine's cipher Kalyna (DSTU 7624:2014) and hash Kupyna (DSTU 7564:2014) share: four byte substitutions, a shift of the rows and a mixing of the columns.

An inner part of the crates `kalyna` and `kupyna`, not for direct use. Both work on columns of eight bytes. `State` holds sixteen of them, as eight rows of sixteen bytes, which is one wide state or several small ones side by side.

- Package: <https://segments.rs/s/dsturound>
- Specs: [DSTU 7564](https://qed.re/dstu/#7564), [DSTU 7624](https://qed.re/dstu/#7624)
- Targets: `//crypto/dsturound:dsturound`

## Use it

With [seg](https://segments.rs/learn/seg.md) (it comes with the [installer](https://segments.rs/install)), in your project's folder, where `MODULE.bazel` is:

```sh
seg add dsturound
```

## See also

- [bytetable](https://segments.rs/s/bytetable) — looking bytes up in a table in constant time
- [kupyna](https://segments.rs/s/kupyna) — the Kupyna hash (DSTU 7564:2014)
- [kalyna](https://segments.rs/s/kalyna) — the Kalyna cipher (DSTU 7624:2014)
- [aes](https://segments.rs/s/aes) — AES-GCM, AES-CBC and AES key wrap
- [aria](https://segments.rs/s/aria) — the ARIA cipher (KS X 1213)
- [bash](https://segments.rs/s/bash) — the hash bash (STB 34.101.77)
- [belt](https://segments.rs/s/belt) — the BelT cipher and hash (STB 34.101.31)
- [camellia](https://segments.rs/s/camellia) — the Camellia cipher (RFC 3713)
- [ciphers](https://segments.rs/s/ciphers) — block ciphers by their names, in the usual modes
- [des](https://segments.rs/s/des) — Triple DES decryption for old files
- [filehash](https://segments.rs/s/filehash) — the hash of a file, as any country has it
- [gost28147](https://segments.rs/s/gost28147) — the GOST 28147-89 cipher
