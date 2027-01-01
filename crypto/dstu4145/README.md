<!-- SPDX-FileCopyrightText: 2026 Andrii Co. -->
<!-- SPDX-License-Identifier: PolyForm-Small-Business-1.0.0 -->
<!-- Made by tools/segments/readmes.py from the crate's source. Don't edit here: change the source and run it again. -->

<a href="https://segments.rs"><img src="https://segments.rs/logo.png" align="right" width="72" height="72" alt="segments.rs"></a>

# dstu4145

DSTU 4145-2002, Ukraine's digital signatures on elliptic curves over binary fields: making keys, signing, checking, and key agreement, on all fifteen curves of the standard.

Qualified signatures use `M257`. **The byte order is the usual trap.** Here a public key, a private key and both halves of a signature have their lowest byte first, as in Ukrainian certificates and signed files.

- Package: <https://segments.rs/s/dstu4145>
- Specs: [DSTU 4145](https://qed.re/dstu/#4145)
- Targets: `//crypto/dstu4145:dstu4145`

## Use it

With [seg](https://segments.rs/learn/seg.md) (it comes with the [installer](https://segments.rs/install)), in your project's folder, where `MODULE.bazel` is:

```sh
seg add dstu4145
```

## See also

- [gf2m](https://segments.rs/s/gf2m) — binary fields for DSTU 4145
- [gost28147](https://segments.rs/s/gost28147) — the GOST 28147-89 cipher
- [gost34311](https://segments.rs/s/gost34311) — the GOST 34.311-95 hash
- [kupyna](https://segments.rs/s/kupyna) — the Kupyna hash (DSTU 7564:2014)
- [jades](https://segments.rs/s/jades) — JAdES signatures in JSON, all levels (TS 119 182)
- [bign](https://segments.rs/s/bign) — bign signatures (STB 34.101.45), Belarus's curves
- [brainpool](https://segments.rs/s/brainpool) — ECDSA and ECDH on Brainpool's curves
- [cades](https://segments.rs/s/cades) — CAdES signatures of documents, all levels (EN 319 122)
- [ecdsa](https://segments.rs/s/ecdsa) — ECDSA on NIST's and Brainpool's curves
- [national](https://segments.rs/s/national) — signatures of countries with algorithms of their own
- [pades](https://segments.rs/s/pades) — PAdES signatures in PDF files, all levels (EN 319 142)
- [rsa](https://segments.rs/s/rsa) — RSA signatures (RFC 8017)
