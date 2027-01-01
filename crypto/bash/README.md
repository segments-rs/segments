<!-- SPDX-FileCopyrightText: 2026 Andrii Co. -->
<!-- SPDX-License-Identifier: PolyForm-Small-Business-1.0.0 -->
<!-- Made by tools/segments/readmes.py from the crate's source. Don't edit here: change the source and run it again. -->

<a href="https://segments.rs"><img src="https://segments.rs/logo.png" align="right" width="72" height="72" alt="segments.rs"></a>

# bash

bash, Belarus's hash (STB 34.101.77), of 256, 384 or 512 bits.

It is proved to be what the standard defines, written out in `specs/Lib.antt`. No branch or memory address depends on what is hashed. The rest of the standard isn't here: its other lengths, and the encryption that is made of the same permutation.

- Package: <https://segments.rs/s/bash>
- Targets: `//crypto/bash:bash`

## Use it

With [seg](https://segments.rs/learn/seg.md) (it comes with the [installer](https://segments.rs/install)), in your project's folder, where `MODULE.bazel` is:

```sh
seg add bash
```

## See also

- [gost34311](https://segments.rs/s/gost34311) — the GOST 34.311-95 hash
- [keccak](https://segments.rs/s/keccak) — SHA-3, SHAKE and cSHAKE128 (FIPS 202, SP 800-185)
- [sha256](https://segments.rs/s/sha256) — SHA-256, HMAC and HKDF
- [streebog](https://segments.rs/s/streebog) — the GOST R 34.11-2012 hash, Streebog
- [belt](https://segments.rs/s/belt) — the BelT cipher and hash (STB 34.101.31)
- [filehash](https://segments.rs/s/filehash) — the hash of a file, as any country has it
- [has160](https://segments.rs/s/has160) — the HAS-160 hash, for old signatures
- [hashes](https://segments.rs/s/hashes) — SHA-1, SHA-2 and SHA-3 by name, with HMAC
- [kupyna](https://segments.rs/s/kupyna) — the Kupyna hash (DSTU 7564:2014)
- [lsh](https://segments.rs/s/lsh) — the LSH hashes (KS X 3262)
- [md4](https://segments.rs/s/md4) — the MD4 hash, for rsync block sums
- [pbkdf](https://segments.rs/s/pbkdf) — PBKDF2 and PKCS#12 password keys
