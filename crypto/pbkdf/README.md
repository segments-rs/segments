<!-- SPDX-FileCopyrightText: 2026 Andrii Co. -->
<!-- SPDX-License-Identifier: PolyForm-Small-Business-1.0.0 -->
<!-- Made by tools/segments/readmes.py from the crate's source. Don't edit here: change the source and run it again. -->

<a href="https://segments.rs"><img src="https://segments.rs/logo.png" align="right" width="72" height="72" alt="segments.rs"></a>

# pbkdf

Keys from passwords, as key files have them: PBKDF2 (RFC 8018 section 5.2), and the older way of `.p12` and `.pfx` files (RFC 7292 appendix B), with any hash of `hashes`.

Then PBKDF2 with China's SM3, and PBKDF1 (RFC 8018 section 5.1), which South Korea's key files have. **A password is easy to guess, and these make each guess slow.** How slow, the count of rounds says.

- Package: <https://segments.rs/s/pbkdf>
- Specs: [RFC 2104](https://qed.re/rfc/2104/), [RFC 8018](https://qed.re/rfc/#8018), [RFC 7292](https://qed.re/rfc/#7292)
- Targets: `//crypto/pbkdf:pbkdf`

## Use it

With [seg](https://segments.rs/learn/seg.md) (it comes with the [installer](https://segments.rs/install)), in your project's folder, where `MODULE.bazel` is:

```sh
seg add pbkdf
```

## See also

- [hashes](https://segments.rs/s/hashes) — SHA-1, SHA-2 and SHA-3 by name, with HMAC
- [sm3](https://segments.rs/s/sm3) — the SM3 hash
- [gost34311](https://segments.rs/s/gost34311) — the GOST 34.311-95 hash
- [md5](https://segments.rs/s/md5) — the MD5 hash, for old signatures only
- [sha1](https://segments.rs/s/sha1) — SHA-1 and HMAC-SHA1
- [sha256](https://segments.rs/s/sha256) — SHA-256, HMAC and HKDF
- [sha512](https://segments.rs/s/sha512) — SHA-384, SHA-512, HMAC and HKDF
- [kupyna](https://segments.rs/s/kupyna) — the Kupyna hash (DSTU 7564:2014)
- [zip_aes](https://segments.rs/s/zip_aes) — the AES encryption of ZIP entries, AE-1 and AE-2
- [bash](https://segments.rs/s/bash) — the hash bash (STB 34.101.77)
- [filehash](https://segments.rs/s/filehash) — the hash of a file, as any country has it
- [has160](https://segments.rs/s/has160) — the HAS-160 hash, for old signatures
