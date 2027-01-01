<!-- SPDX-FileCopyrightText: 2026 Andrii Co. -->
<!-- SPDX-License-Identifier: PolyForm-Small-Business-1.0.0 -->
<!-- Made by tools/segments/readmes.py from the crate's source. Don't edit here: change the source and run it again. -->

<a href="https://segments.rs"><img src="https://segments.rs/logo.png" align="right" width="72" height="72" alt="segments.rs"></a>

# md4

MD4 (RFC 1320).

It is broken: same collision story as MD5. Rsync wire protocol 27 uses it for block strong sums.

- Package: <https://segments.rs/s/md4>
- Specs: [RFC 1320](https://qed.re/rfc/#1320)
- Targets: `//crypto/md4:md4`

## Use it

With [seg](https://segments.rs/learn/seg.md) (it comes with the [installer](https://segments.rs/install)), in your project's folder, where `MODULE.bazel` is:

```sh
seg add md4
```

## See also

- [gost34311](https://segments.rs/s/gost34311) — the GOST 34.311-95 hash
- [has160](https://segments.rs/s/has160) — the HAS-160 hash, for old signatures
- [bash](https://segments.rs/s/bash) — the hash bash (STB 34.101.77)
- [filehash](https://segments.rs/s/filehash) — the hash of a file, as any country has it
- [hashes](https://segments.rs/s/hashes) — SHA-1, SHA-2 and SHA-3 by name, with HMAC
- [keccak](https://segments.rs/s/keccak) — SHA-3, SHAKE and cSHAKE128 (FIPS 202, SP 800-185)
- [kupyna](https://segments.rs/s/kupyna) — the Kupyna hash (DSTU 7564:2014)
- [lsh](https://segments.rs/s/lsh) — the LSH hashes (KS X 3262)
- [md5](https://segments.rs/s/md5) — the MD5 hash, for old signatures only
- [pbkdf](https://segments.rs/s/pbkdf) — PBKDF2 and PKCS#12 password keys
- [sha1](https://segments.rs/s/sha1) — SHA-1 and HMAC-SHA1
- [sha256](https://segments.rs/s/sha256) — SHA-256, HMAC and HKDF
