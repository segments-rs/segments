<!-- SPDX-FileCopyrightText: 2026 Andrii Co. -->
<!-- SPDX-License-Identifier: PolyForm-Small-Business-1.0.0 -->
<!-- Made by tools/segments/readmes.py from the crate's source. Don't edit here: change the source and run it again. -->

<a href="https://segments.rs"><img src="https://segments.rs/logo.png" align="right" width="72" height="72" alt="segments.rs"></a>

# kupyna

Kupyna (DSTU 7564:2014), the hash that Ukraine's digital signatures use now, at 256, 384 and 512 bits, with its keyed mode (the standard's MAC, often called KMAC) and PBKDF2 over that, which opens the newer key files.

The keyed mode isn't HMAC, and its key has the same length as its result. SHA-3's KMAC is another function. It is proved to be what the standard defines, written out in `specs/Lib.antt`.

- Package: <https://segments.rs/s/kupyna>
- Specs: [RFC 8018](https://qed.re/rfc/#8018), [DSTU 7564](https://qed.re/dstu/#7564)
- Targets: `//crypto/kupyna:kupyna`

## Use it

With [seg](https://segments.rs/learn/seg.md) (it comes with the [installer](https://segments.rs/install)), in your project's folder, where `MODULE.bazel` is:

```sh
seg add kupyna
```

## See also

- [dsturound](https://segments.rs/s/dsturound) — the round of Kalyna and Kupyna
- [gost34311](https://segments.rs/s/gost34311) — the GOST 34.311-95 hash
- [pbkdf](https://segments.rs/s/pbkdf) — PBKDF2 and PKCS#12 password keys
- [zip_aes](https://segments.rs/s/zip_aes) — the AES encryption of ZIP entries, AE-1 and AE-2
- [bash](https://segments.rs/s/bash) — the hash bash (STB 34.101.77)
- [filehash](https://segments.rs/s/filehash) — the hash of a file, as any country has it
- [has160](https://segments.rs/s/has160) — the HAS-160 hash, for old signatures
- [hashes](https://segments.rs/s/hashes) — SHA-1, SHA-2 and SHA-3 by name, with HMAC
- [keccak](https://segments.rs/s/keccak) — SHA-3, SHAKE and cSHAKE128 (FIPS 202, SP 800-185)
- [lsh](https://segments.rs/s/lsh) — the LSH hashes (KS X 3262)
- [md4](https://segments.rs/s/md4) — the MD4 hash, for rsync block sums
- [sha1](https://segments.rs/s/sha1) — SHA-1 and HMAC-SHA1
