<!-- SPDX-FileCopyrightText: 2026 Andrii Co. -->
<!-- SPDX-License-Identifier: PolyForm-Small-Business-1.0.0 -->
<!-- Made by tools/segments/readmes.py from the crate's source. Don't edit here: change the source and run it again. -->

<a href="https://segments.rs"><img src="https://segments.rs/logo.png" align="right" width="72" height="72" alt="segments.rs"></a>

# keccak

Keccak-f[1600] and the sponge built on it (FIPS 202): SHA3-224, -256, -384 and -512, and the extendable-output functions SHAKE128 and SHAKE256, which ML-KEM and ML-DSA use for hashing, key derivation and sampling.

cSHAKE128 is SHAKE128 with a word in front for what it is used for (NIST SP 800-185). What each function returns is proved to be what these standards define, written out in `specs/Lib.antt`. The state is kept as 25 little-endian lanes, and input and output go through it a lane at a time where they can.

- Package: <https://segments.rs/s/keccak>
- Specs: [FIPS 202](https://qed.re/nist/#fips-202), [SP 800-185](https://qed.re/nist/#sp-800-185)
- Targets: `//crypto/keccak:keccak`

## Use it

With [seg](https://segments.rs/learn/seg.md) (it comes with the [installer](https://segments.rs/install)), in your project's folder, where `MODULE.bazel` is:

```sh
seg add keccak
```

## See also

- [hashes](https://segments.rs/s/hashes) — SHA-1, SHA-2 and SHA-3 by name, with HMAC
- [sha256](https://segments.rs/s/sha256) — SHA-256, HMAC and HKDF
- [bash](https://segments.rs/s/bash) — the hash bash (STB 34.101.77)
- [sha1](https://segments.rs/s/sha1) — SHA-1 and HMAC-SHA1
- [filehash](https://segments.rs/s/filehash) — the hash of a file, as any country has it
- [gost34311](https://segments.rs/s/gost34311) — the GOST 34.311-95 hash
- [has160](https://segments.rs/s/has160) — the HAS-160 hash, for old signatures
- [kupyna](https://segments.rs/s/kupyna) — the Kupyna hash (DSTU 7564:2014)
- [lsh](https://segments.rs/s/lsh) — the LSH hashes (KS X 3262)
- [md4](https://segments.rs/s/md4) — the MD4 hash, for rsync block sums
- [pbkdf](https://segments.rs/s/pbkdf) — PBKDF2 and PKCS#12 password keys
- [sha1dc](https://segments.rs/s/sha1dc) — SHA-1 that refuses collision attacks, as git does
