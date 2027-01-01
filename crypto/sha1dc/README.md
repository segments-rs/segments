<!-- SPDX-FileCopyrightText: 2026 Andrii Co. -->
<!-- SPDX-License-Identifier: PolyForm-Small-Business-1.0.0 -->
<!-- Made by tools/segments/readmes.py from the crate's source. Don't edit here: change the source and run it again. -->

<a href="https://segments.rs"><img src="https://segments.rs/logo.png" align="right" width="72" height="72" alt="segments.rs"></a>

# sha1dc

SHA-1 (FIPS 180-4 section 6.1) that notices the known ways to make two messages with the same hash: the collision detection of Marc Stevens and Dan Shumow, as git uses it ("Counter-cryptanalysis", Marc Stevens, CRYPTO 2013).

Each block is computed once more from step 58 or 65 with the differences of 32 disturbance vectors, if the block meets that vector's unavoidable conditions; if that ends in the same state, the block is one half of a near-collision, and the message is said to be attacked. Messages that don't look so get their usual SHA-1. What is proved: the digest is that of FIPS 180-4, for every message (`Rattle.sha1.specs.digest`).

- Package: <https://segments.rs/s/sha1dc>
- Specs: [FIPS 180-4](https://qed.re/nist/#fips-180-4)
- Targets: `//crypto/sha1dc:sha1dc`

## Use it

With [seg](https://segments.rs/learn/seg.md) (it comes with the [installer](https://segments.rs/install)), in your project's folder, where `MODULE.bazel` is:

```sh
seg add sha1dc
```

## See also

- [sha1](https://segments.rs/s/sha1) — SHA-1 and HMAC-SHA1
- [dnssec](https://segments.rs/s/dnssec) — DNSSEC signatures and denial proofs
- [hashes](https://segments.rs/s/hashes) — SHA-1, SHA-2 and SHA-3 by name, with HMAC
- [sha256](https://segments.rs/s/sha256) — SHA-256, HMAC and HKDF
- [sha512](https://segments.rs/s/sha512) — SHA-384, SHA-512, HMAC and HKDF
- [keccak](https://segments.rs/s/keccak) — SHA-3, SHAKE and cSHAKE128 (FIPS 202, SP 800-185)
- [bash](https://segments.rs/s/bash) — the hash bash (STB 34.101.77)
- [belt](https://segments.rs/s/belt) — the BelT cipher and hash (STB 34.101.31)
- [dsturound](https://segments.rs/s/dsturound) — the round of Kalyna and Kupyna
- [filehash](https://segments.rs/s/filehash) — the hash of a file, as any country has it
- [gost34311](https://segments.rs/s/gost34311) — the GOST 34.311-95 hash
- [has160](https://segments.rs/s/has160) — the HAS-160 hash, for old signatures
