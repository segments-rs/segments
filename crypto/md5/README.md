<!-- SPDX-FileCopyrightText: 2026 Andrii Co. -->
<!-- SPDX-License-Identifier: PolyForm-Small-Business-1.0.0 -->
<!-- Made by tools/segments/readmes.py from the crate's source. Don't edit here: change the source and run it again. -->

<a href="https://segments.rs"><img src="https://segments.rs/logo.png" align="right" width="72" height="72" alt="segments.rs"></a>

# md5

MD5 (RFC 1321) and HMAC-MD5 (RFC 2104).

MD5 is broken: anybody can make two texts with the same MD5 in a second. It is here only to tell whether a DNSSEC signature of the retired algorithm 1 is what it says it is, and nothing should trust such a signature. HMAC-MD5 doesn't rest on what is broken, and old protocols such as RADIUS still use it.

- Package: <https://segments.rs/s/md5>
- Specs: [RFC 1321](https://qed.re/rfc/#1321), [RFC 2104](https://qed.re/rfc/2104/), [RFC 6151](https://qed.re/rfc/#6151)
- Targets: `//crypto/md5:md5`

## Use it

With [seg](https://segments.rs/learn/seg.md) (it comes with the [installer](https://segments.rs/install)), in your project's folder, where `MODULE.bazel` is:

```sh
seg add md5
```

## See also

- [hashes](https://segments.rs/s/hashes) — SHA-1, SHA-2 and SHA-3 by name, with HMAC
- [gost34311](https://segments.rs/s/gost34311) — the GOST 34.311-95 hash
- [pbkdf](https://segments.rs/s/pbkdf) — PBKDF2 and PKCS#12 password keys
- [sha1](https://segments.rs/s/sha1) — SHA-1 and HMAC-SHA1
- [sha256](https://segments.rs/s/sha256) — SHA-256, HMAC and HKDF
- [sha512](https://segments.rs/s/sha512) — SHA-384, SHA-512, HMAC and HKDF
- [filehash](https://segments.rs/s/filehash) — the hash of a file, as any country has it
- [has160](https://segments.rs/s/has160) — the HAS-160 hash, for old signatures
- [md4](https://segments.rs/s/md4) — the MD4 hash, for rsync block sums
- [bash](https://segments.rs/s/bash) — the hash bash (STB 34.101.77)
- [belt](https://segments.rs/s/belt) — the BelT cipher and hash (STB 34.101.31)
- [dsturound](https://segments.rs/s/dsturound) — the round of Kalyna and Kupyna
