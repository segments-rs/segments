<!-- SPDX-FileCopyrightText: 2026 Andrii Co. -->
<!-- SPDX-License-Identifier: PolyForm-Small-Business-1.0.0 -->
<!-- Made by tools/segments/readmes.py from the crate's source. Don't edit here: change the source and run it again. -->

<a href="https://segments.rs"><img src="https://segments.rs/logo.png" align="right" width="72" height="72" alt="segments.rs"></a>

# siphash

SipHash-2-4 (Aumasson and Bernstein, 2012), a hash of 64 bits under a secret key of 128, made for short data.

Without the key, nobody can tell its hashes from random numbers or make the hash of other data. So it suits a tag on a few bytes that only its maker has to check, such as a DNS server's cookies (RFC 9018), and the places of a hash table that strangers fill. It isn't for signatures or files: with 64 bits, a hash can be guessed in 2^64 tries, and two data with the same hash are found after about 2^32.

- Package: <https://segments.rs/s/siphash>
- Specs: [RFC 9018](https://qed.re/rfc/9018/)
- Targets: `//crypto/siphash:siphash`

## Use it

With [seg](https://segments.rs/learn/seg.md) (it comes with the [installer](https://segments.rs/install)), in your project's folder, where `MODULE.bazel` is:

```sh
seg add siphash
```

## See also

- [sha256](https://segments.rs/s/sha256) — SHA-256, HMAC and HKDF
- [bash](https://segments.rs/s/bash) — the hash bash (STB 34.101.77)
- [filehash](https://segments.rs/s/filehash) — the hash of a file, as any country has it
- [gost34311](https://segments.rs/s/gost34311) — the GOST 34.311-95 hash
- [has160](https://segments.rs/s/has160) — the HAS-160 hash, for old signatures
- [hashes](https://segments.rs/s/hashes) — SHA-1, SHA-2 and SHA-3 by name, with HMAC
- [keccak](https://segments.rs/s/keccak) — SHA-3, SHAKE and cSHAKE128 (FIPS 202, SP 800-185)
- [kupyna](https://segments.rs/s/kupyna) — the Kupyna hash (DSTU 7564:2014)
- [lsh](https://segments.rs/s/lsh) — the LSH hashes (KS X 3262)
- [md4](https://segments.rs/s/md4) — the MD4 hash, for rsync block sums
- [pbkdf](https://segments.rs/s/pbkdf) — PBKDF2 and PKCS#12 password keys
- [sha1](https://segments.rs/s/sha1) — SHA-1 and HMAC-SHA1
