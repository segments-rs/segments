<!-- SPDX-FileCopyrightText: 2026 Andrii Co. -->
<!-- SPDX-License-Identifier: PolyForm-Small-Business-1.0.0 -->
<!-- Made by tools/segments/readmes.py from the crate's source. Don't edit here: change the source and run it again. -->

<a href="https://segments.rs"><img src="https://segments.rs/logo.png" align="right" width="72" height="72" alt="segments.rs"></a>

# p11rpc

What a program and `p11-kit server` say to each other about tokens: smart cards and USB keys that sign, and never give their private keys away.

The makers' libraries for them have an interface in C, PKCS#11. `p11-kit server` loads such a library in a process of its own, and takes the same calls as messages over a socket. So a program that uses this crate has none of a maker's code in it.

- Package: <https://segments.rs/s/p11rpc>
- Specs: [DSTU 4145](https://qed.re/dstu/#4145)
- Targets: `//keys/p11rpc:p11rpc`

## Use it

With [seg](https://segments.rs/learn/seg.md) (it comes with the [installer](https://segments.rs/install)), in your project's folder, where `MODULE.bazel` is:

```sh
seg add p11rpc
```

## See also

- [der](https://segments.rs/s/der) — ASN.1 DER reading and writing (X.690)
- [pkcs8](https://segments.rs/s/pkcs8) — private keys in PKCS#8
- [tokens](https://segments.rs/s/tokens) — lists smart cards and USB keys, and signs documents with them
- [pkcs11](https://segments.rs/s/pkcs11) — a connection to p11-kit's server on the same computer
- [secretfetch](https://segments.rs/s/secretfetch) — fetches a server's keys from a cloud's secret manager
- [x509](https://segments.rs/s/x509) — X.509 certificate checking (RFC 5280)
- [asic](https://segments.rs/s/asic) — containers of signed documents, .asice and .asics (EN 319 162)
- [asn1dump](https://segments.rs/s/asn1dump) — an ASN.1 viewer for certificates, signatures and keys
- [aws_sigv4](https://segments.rs/s/aws_sigv4) — signing requests to AWS, Signature Version 4
- [ber](https://segments.rs/s/ber) — ASN.1 BER to DER (X.690)
- [bign](https://segments.rs/s/bign) — bign signatures (STB 34.101.45), Belarus's curves
- [brainpool](https://segments.rs/s/brainpool) — ECDSA and ECDH on Brainpool's curves
