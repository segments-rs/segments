<!-- SPDX-FileCopyrightText: 2026 Andrii Co. -->
<!-- SPDX-License-Identifier: PolyForm-Small-Business-1.0.0 -->
<!-- Made by tools/segments/readmes.py from the crate's source. Don't edit here: change the source and run it again. -->

<a href="https://segments.rs"><img src="https://segments.rs/logo.png" align="right" width="72" height="72" alt="segments.rs"></a>

# ukrainian

What `verify` says, in Ukrainian: a table with every phrase that it prints.

What the trust bundle says of authorities and laws is in it in both languages, and names and file names stay as they are. `tools/crypto/words.py` finds phrases that were added to the program and not here. They are in the order of their bytes in English, since they are looked up by halves.

- Package: <https://segments.rs/s/ukrainian>
- Targets: `//cli/ukrainian:ukrainian`

## Use it

With [seg](https://segments.rs/learn/seg.md) (it comes with the [installer](https://segments.rs/install)), in your project's folder, where `MODULE.bazel` is:

```sh
seg add ukrainian
```

## See also

- [text](https://segments.rs/s/text) — text for the terminal, safe with hostile names
- [dstu4145](https://segments.rs/s/dstu4145) — DSTU 4145 signatures, Ukraine's curves
- [providers](https://segments.rs/s/providers) — addresses of Ukraine's signature providers
- [aws_sigv4](https://segments.rs/s/aws_sigv4) — signing requests to AWS, Signature Version 4
- [brainpool](https://segments.rs/s/brainpool) — ECDSA and ECDH on Brainpool's curves
- [cades](https://segments.rs/s/cades) — CAdES signatures of documents, all levels (EN 319 122)
- [cmp](https://segments.rs/s/cmp) — asking a Ukrainian provider for a key's certificate
- [cms](https://segments.rs/s/cms) — signed messages, SignedData of CMS (RFC 5652)
- [dsa](https://segments.rs/s/dsa) — DSA signatures, checked only (FIPS 186-4)
- [ecdsa](https://segments.rs/s/ecdsa) — ECDSA on NIST's and Brainpool's curves
- [ecgdsa](https://segments.rs/s/ecgdsa) — ECGDSA signatures (BSI TR-03111)
- [eckcdsa](https://segments.rs/s/eckcdsa) — EC-KCDSA signatures, Korea's on elliptic curves
