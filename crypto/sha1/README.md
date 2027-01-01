<!-- SPDX-FileCopyrightText: 2026 Andrii Co. -->
<!-- SPDX-License-Identifier: PolyForm-Small-Business-1.0.0 -->
<!-- Made by tools/segments/readmes.py from the crate's source. Don't edit here: change the source and run it again. -->

<a href="https://segments.rs"><img src="https://segments.rs/logo.png" align="right" width="72" height="72" alt="segments.rs"></a>

# sha1

SHA-1 (FIPS 180-4 section 6.1) and HMAC-SHA1 (RFC 2104).

SHA-1 is broken for collisions and is here only because two formats authenticate with HMAC-SHA1, whose security doesn't rest on collision resistance: SRTP's mandatory profile, SRTP_AES128_CM_HMAC_SHA1_80 (RFC 3711, RFC 8827), and ZIP files that are encrypted with AES.

- Package: <https://segments.rs/s/sha1>
- Specs: [RFC 2104](https://qed.re/rfc/2104/), [FIPS 180-4](https://qed.re/nist/#fips-180-4), [RFC 3711](https://qed.re/rfc/#3711), [RFC 8827](https://qed.re/rfc/#8827)
- Targets: `//crypto/sha1:sha1`

## Use it

With [seg](https://segments.rs/learn/seg.md) (it comes with the [installer](https://segments.rs/install)), in your project's folder, where `MODULE.bazel` is:

```sh
seg add sha1
```

## See also

- [gost34311](https://segments.rs/s/gost34311) — the GOST 34.311-95 hash
- [hashes](https://segments.rs/s/hashes) — SHA-1, SHA-2 and SHA-3 by name, with HMAC
- [md5](https://segments.rs/s/md5) — the MD5 hash, for old signatures only
- [pbkdf](https://segments.rs/s/pbkdf) — PBKDF2 and PKCS#12 password keys
- [sha256](https://segments.rs/s/sha256) — SHA-256, HMAC and HKDF
- [sha512](https://segments.rs/s/sha512) — SHA-384, SHA-512, HMAC and HKDF
- [dnssec](https://segments.rs/s/dnssec) — DNSSEC signatures and denial proofs
- [sha1dc](https://segments.rs/s/sha1dc) — SHA-1 that refuses collision attacks, as git does
- [keccak](https://segments.rs/s/keccak) — SHA-3, SHAKE and cSHAKE128 (FIPS 202, SP 800-185)
- [bash](https://segments.rs/s/bash) — the hash bash (STB 34.101.77)
- [filehash](https://segments.rs/s/filehash) — the hash of a file, as any country has it
- [has160](https://segments.rs/s/has160) — the HAS-160 hash, for old signatures
