<!-- SPDX-FileCopyrightText: 2026 Andrii Co. -->
<!-- SPDX-License-Identifier: PolyForm-Small-Business-1.0.0 -->
<!-- Made by tools/segments/readmes.py from the crate's source. Don't edit here: change the source and run it again. -->

<a href="https://segments.rs"><img src="https://segments.rs/logo.png" align="right" width="72" height="72" alt="segments.rs"></a>

# sha512

SHA-384 and SHA-512 (FIPS 180-4), with HMAC (RFC 2104) and HKDF (RFC 5869) over each: what TLS 1.3's `TLS_AES_256_GCM_SHA384` needs, and CNSA 2.0's hash.

And SHA-512/256, which signed documents may have. Each digest, HMAC and HKDF output is proved to be what its standard defines, written out in `specs/Lib.antt`. No branch or index depends on the data hashed or the key, except the lengths, which TLS makes public.

- Package: <https://segments.rs/s/sha512>
- Specs: [RFC 2104](https://qed.re/rfc/2104/), [RFC 5869](https://qed.re/rfc/5869/), [FIPS 180-4](https://qed.re/nist/#fips-180-4)
- Targets: `//crypto/sha512:sha512`

## Use it

With [seg](https://segments.rs/learn/seg.md) (it comes with the [installer](https://segments.rs/install)), in your project's folder, where `MODULE.bazel` is:

```sh
seg add sha512
```

## See also

- [gost34311](https://segments.rs/s/gost34311) — the GOST 34.311-95 hash
- [hashes](https://segments.rs/s/hashes) — SHA-1, SHA-2 and SHA-3 by name, with HMAC
- [md5](https://segments.rs/s/md5) — the MD5 hash, for old signatures only
- [pbkdf](https://segments.rs/s/pbkdf) — PBKDF2 and PKCS#12 password keys
- [sha1](https://segments.rs/s/sha1) — SHA-1 and HMAC-SHA1
- [sha256](https://segments.rs/s/sha256) — SHA-256, HMAC and HKDF
- [dnssec](https://segments.rs/s/dnssec) — DNSSEC signatures and denial proofs
- [sha1dc](https://segments.rs/s/sha1dc) — SHA-1 that refuses collision attacks, as git does
- [keccak](https://segments.rs/s/keccak) — SHA-3, SHAKE and cSHAKE128 (FIPS 202, SP 800-185)
- [bash](https://segments.rs/s/bash) — the hash bash (STB 34.101.77)
- [belt](https://segments.rs/s/belt) — the BelT cipher and hash (STB 34.101.31)
- [dsturound](https://segments.rs/s/dsturound) — the round of Kalyna and Kupyna
