<!-- SPDX-FileCopyrightText: 2026 Andrii Co. -->
<!-- SPDX-License-Identifier: PolyForm-Small-Business-1.0.0 -->
<!-- Made by tools/segments/readmes.py from the crate's source. Don't edit here: change the source and run it again. -->

<a href="https://segments.rs"><img src="https://segments.rs/logo.png" align="right" width="72" height="72" alt="segments.rs"></a>

# bign

bign, Belarus's signatures (STB 34.101.45), on its three curves of 256, 384 and 512 bits.

What is signed is a digest as long as the curve's numbers, together with the name of its hash: the object identifier in DER, tag and length included, as `BELT_HASH`. On the curve of 256 bits that is usually BelT's hash, on the others `bash`. The one-time secret is made of the key, the name of the hash and the digest, as the standard's 6.3.3 has it.

- Package: <https://segments.rs/s/bign>
- Targets: `//crypto/bign:bign`

## Use it

With [seg](https://segments.rs/learn/seg.md) (it comes with the [installer](https://segments.rs/install)), in your project's folder, where `MODULE.bazel` is:

```sh
seg add bign
```

## See also

- [belt](https://segments.rs/s/belt) — the BelT cipher and hash (STB 34.101.31)
- [weierstrass](https://segments.rs/s/weierstrass) — arithmetic on short Weierstrass curves
- [dstu4145](https://segments.rs/s/dstu4145) — DSTU 4145 signatures, Ukraine's curves
- [cades](https://segments.rs/s/cades) — CAdES signatures of documents, all levels (EN 319 122)
- [fndsa](https://segments.rs/s/fndsa) — FN-DSA (Falcon) signatures
- [jades](https://segments.rs/s/jades) — JAdES signatures in JSON, all levels (TS 119 182)
- [lms](https://segments.rs/s/lms) — LMS and HSS signatures (RFC 8554)
- [mldsa](https://segments.rs/s/mldsa) — ML-DSA signatures (FIPS 204)
- [pades](https://segments.rs/s/pades) — PAdES signatures in PDF files, all levels (EN 319 142)
- [asic](https://segments.rs/s/asic) — containers of signed documents, .asice and .asics (EN 319 162)
- [aws_sigv4](https://segments.rs/s/aws_sigv4) — signing requests to AWS, Signature Version 4
- [brainpool](https://segments.rs/s/brainpool) — ECDSA and ECDH on Brainpool's curves
