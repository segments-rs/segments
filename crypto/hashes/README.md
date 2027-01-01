<!-- SPDX-FileCopyrightText: 2026 Andrii Co. -->
<!-- SPDX-License-Identifier: PolyForm-Small-Business-1.0.0 -->
<!-- Made by tools/segments/readmes.py from the crate's source. Don't edit here: change the source and run it again. -->

<a href="https://segments.rs"><img src="https://segments.rs/logo.png" align="right" width="72" height="72" alt="segments.rs"></a>

# hashes

One type for the hashes that signatures, certificates and key files name, for programs that learn which one it is from the file: SHA-1, the SHA-2 family and SHA-3, each with HMAC (RFC 2104).

**SHA-1 is here for old key files,** where HMAC-SHA-1 still protects a password well enough. For signatures it is broken, and the signature crates refuse it. Every digest and HMAC is proved to be what the hash's standard and RFC 2104 define, in one part or in many.

- Package: <https://segments.rs/s/hashes>
- Specs: [RFC 2104](https://qed.re/rfc/2104/), [FIPS 180-4](https://qed.re/nist/#fips-180-4), [FIPS 202](https://qed.re/nist/#fips-202)
- Targets: `//crypto/hashes:hashes`

## Use it

With [seg](https://segments.rs/learn/seg.md) (it comes with the [installer](https://segments.rs/install)), in your project's folder, where `MODULE.bazel` is:

```sh
seg add hashes
```

## See also

- [keccak](https://segments.rs/s/keccak) — SHA-3, SHAKE and cSHAKE128 (FIPS 202, SP 800-185)
- [sha1](https://segments.rs/s/sha1) — SHA-1 and HMAC-SHA1
- [sha256](https://segments.rs/s/sha256) — SHA-256, HMAC and HKDF
- [sha512](https://segments.rs/s/sha512) — SHA-384, SHA-512, HMAC and HKDF
- [gost34311](https://segments.rs/s/gost34311) — the GOST 34.311-95 hash
- [md5](https://segments.rs/s/md5) — the MD5 hash, for old signatures only
- [pbkdf](https://segments.rs/s/pbkdf) — PBKDF2 and PKCS#12 password keys
- [dnssec](https://segments.rs/s/dnssec) — DNSSEC signatures and denial proofs
- [sha1dc](https://segments.rs/s/sha1dc) — SHA-1 that refuses collision attacks, as git does
- [filehash](https://segments.rs/s/filehash) — the hash of a file, as any country has it
- [bash](https://segments.rs/s/bash) — the hash bash (STB 34.101.77)
- [has160](https://segments.rs/s/has160) — the HAS-160 hash, for old signatures
