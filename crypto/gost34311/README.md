<!-- SPDX-FileCopyrightText: 2026 Andrii Co. -->
<!-- SPDX-License-Identifier: PolyForm-Small-Business-1.0.0 -->
<!-- Made by tools/segments/readmes.py from the crate's source. Don't edit here: change the source and run it again. -->

<a href="https://segments.rs"><img src="https://segments.rs/logo.png" align="right" width="72" height="72" alt="segments.rs"></a>

# gost34311

GOST 34.311-95 (in Russia GOST R 34.11-94): a 256-bit hash built on the cipher GOST 28147-89, with HMAC and PBKDF2 over it.

Ukrainian signatures, certificates and key files made before Kupyna use it. It is weaker than its length suggests (collisions take 2^105 steps, not 2^128), so new signatures should use Kupyna. The cipher's substitution is a parameter.

- Package: <https://segments.rs/s/gost34311>
- Specs: [RFC 2104](https://qed.re/rfc/2104/), [RFC 4357](https://qed.re/rfc/#4357), [RFC 5831](https://qed.re/rfc/#5831), [RFC 8018](https://qed.re/rfc/#8018)
- Targets: `//crypto/gost34311:gost34311`

## Use it

With [seg](https://segments.rs/learn/seg.md) (it comes with the [installer](https://segments.rs/install)), in your project's folder, where `MODULE.bazel` is:

```sh
seg add gost34311
```

## See also

- [gost28147](https://segments.rs/s/gost28147) — the GOST 28147-89 cipher
- [hashes](https://segments.rs/s/hashes) — SHA-1, SHA-2 and SHA-3 by name, with HMAC
- [md5](https://segments.rs/s/md5) — the MD5 hash, for old signatures only
- [pbkdf](https://segments.rs/s/pbkdf) — PBKDF2 and PKCS#12 password keys
- [sha1](https://segments.rs/s/sha1) — SHA-1 and HMAC-SHA1
- [sha256](https://segments.rs/s/sha256) — SHA-256, HMAC and HKDF
- [sha512](https://segments.rs/s/sha512) — SHA-384, SHA-512, HMAC and HKDF
- [kupyna](https://segments.rs/s/kupyna) — the Kupyna hash (DSTU 7564:2014)
- [zip_aes](https://segments.rs/s/zip_aes) — the AES encryption of ZIP entries, AE-1 and AE-2
- [streebog](https://segments.rs/s/streebog) — the GOST R 34.11-2012 hash, Streebog
- [bash](https://segments.rs/s/bash) — the hash bash (STB 34.101.77)
- [has160](https://segments.rs/s/has160) — the HAS-160 hash, for old signatures
