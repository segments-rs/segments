<!-- SPDX-FileCopyrightText: 2026 Andrii Co. -->
<!-- SPDX-License-Identifier: PolyForm-Small-Business-1.0.0 -->
<!-- Made by tools/segments/readmes.py from the crate's source. Don't edit here: change the source and run it again. -->

<a href="https://segments.rs"><img src="https://segments.rs/logo.png" align="right" width="72" height="72" alt="segments.rs"></a>

# modular

Arithmetic modulo an odd number of up to 8,192 bits, by Montgomery's method: what RSA and finite-field Diffie-Hellman calculate with.

Its results are proved, not only its bounds. **Montgomery form.** `Modulus::mul` gives a·b/R and not a·b, for R = 2^(64k) with k limbs in use.

- Package: <https://segments.rs/s/modular>
- Targets: `//crypto/modular:modular`

## Use it

With [seg](https://segments.rs/learn/seg.md) (it comes with the [installer](https://segments.rs/install)), in your project's folder, where `MODULE.bazel` is:

```sh
seg add modular
```

## See also

- [sequence_number](https://segments.rs/s/sequence_number) — numbers that start again at 0 (RFC 1982)
- [number_theory](https://segments.rs/s/number_theory) — gcd, lcm, modular powers and inverses, for 64-bit numbers
- [int_math](https://segments.rs/s/int_math) — midpoint, square root and more, without overflow
- [asic](https://segments.rs/s/asic) — containers of signed documents, .asice and .asics (EN 319 162)
- [aws_sigv4](https://segments.rs/s/aws_sigv4) — signing requests to AWS, Signature Version 4
- [bign](https://segments.rs/s/bign) — bign signatures (STB 34.101.45), Belarus's curves
- [brainpool](https://segments.rs/s/brainpool) — ECDSA and ECDH on Brainpool's curves
- [bundle](https://segments.rs/s/bundle) — which authorities to trust, for what, and which are blocked
- [cades](https://segments.rs/s/cades) — CAdES signatures of documents, all levels (EN 319 122)
- [calendar_days](https://segments.rs/s/calendar_days) — leap years, and the day of the year
- [carried](https://segments.rs/s/carried) — the trust bundle itself, for programs to carry
- [certificate](https://segments.rs/s/certificate) — X.509 certificates for document signatures (RFC 5280)
