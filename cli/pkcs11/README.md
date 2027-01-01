<!-- SPDX-FileCopyrightText: 2026 Andrii Co. -->
<!-- SPDX-License-Identifier: PolyForm-Small-Business-1.0.0 -->
<!-- Made by tools/segments/readmes.py from the crate's source. Don't edit here: change the source and run it again. -->

<a href="https://segments.rs"><img src="https://segments.rs/logo.png" align="right" width="72" height="72" alt="segments.rs"></a>

# pkcs11

A program's connection to `p11-kit server`, and through it to smart cards and USB keys.

`p11rpc` has the messages. **Whoever serves the socket gets the PIN.** So the other end has to be run by the same user as this program, and Linux says who that is.

- Package: <https://segments.rs/s/pkcs11>
- Targets: `//cli/pkcs11:pkcs11`

## Use it

With [seg](https://segments.rs/learn/seg.md) (it comes with the [installer](https://segments.rs/install)), in your project's folder, where `MODULE.bazel` is:

```sh
seg add pkcs11
```

## See also

- [p11rpc](https://segments.rs/s/p11rpc) — the messages of p11-kit's server, for keys on tokens (PKCS#11)
- [tokens](https://segments.rs/s/tokens) — lists smart cards and USB keys, and signs documents with them
- [ed25519](https://segments.rs/s/ed25519) — Ed25519 signatures (RFC 8032)
- [sign](https://segments.rs/s/sign) — a signer for documents, .p7s
- [asic](https://segments.rs/s/asic) — containers of signed documents, .asice and .asics (EN 319 162)
- [asn1dump](https://segments.rs/s/asn1dump) — an ASN.1 viewer for certificates, signatures and keys
- [aws_sigv4](https://segments.rs/s/aws_sigv4) — signing requests to AWS, Signature Version 4
- [bign](https://segments.rs/s/bign) — bign signatures (STB 34.101.45), Belarus's curves
- [brainpool](https://segments.rs/s/brainpool) — ECDSA and ECDH on Brainpool's curves
- [cades](https://segments.rs/s/cades) — CAdES signatures of documents, all levels (EN 319 122)
- [cmp](https://segments.rs/s/cmp) — asking a Ukrainian provider for a key's certificate
- [contents](https://segments.rs/s/contents) — what is found in a key file
