<!-- SPDX-FileCopyrightText: 2026 Andrii Co. -->
<!-- SPDX-License-Identifier: PolyForm-Small-Business-1.0.0 -->
<!-- Made by tools/segments/readmes.py from the crate's source. Don't edit here: change the source and run it again. -->

<a href="https://segments.rs"><img src="https://segments.rs/logo.png" align="right" width="72" height="72" alt="segments.rs"></a>

# aws_sigv4

The signature that Amazon Web Services wants on each request: Signature Version 4, with a secret access key.

What comes out is proved to be what AWS's documentation defines, over the proved SHA-256 and HMAC. `authorization` gives the value of the `Authorization` field. The caller says which header fields are signed, and sends just those with the same values.

- Package: <https://segments.rs/s/aws_sigv4>
- Specs: [AWS Signature Version 4](https://qed.re/vendor/#aws-sigv4)
- Targets: `//cloud/sigv4:aws_sigv4`

## Use it

With [seg](https://segments.rs/learn/seg.md) (it comes with the [installer](https://segments.rs/install)), in your project's folder, where `MODULE.bazel` is:

```sh
seg add aws_sigv4
```

## See also

- [sha256](https://segments.rs/s/sha256) — SHA-256, HMAC and HKDF
- [date_calc_format](https://segments.rs/s/date_calc_format) — calendar arithmetic and HTTP dates
- [http_client](https://segments.rs/s/http_client) — an HTTP/1.1 client (RFC 9112)
- [brainpool](https://segments.rs/s/brainpool) — ECDSA and ECDH on Brainpool's curves
- [cades](https://segments.rs/s/cades) — CAdES signatures of documents, all levels (EN 319 122)
- [client_https](https://segments.rs/s/client_https) — HTTPS requests and DNS queries from a program
- [dstu4145](https://segments.rs/s/dstu4145) — DSTU 4145 signatures, Ukraine's curves
- [ecdsa](https://segments.rs/s/ecdsa) — ECDSA on NIST's and Brainpool's curves
- [ed25519](https://segments.rs/s/ed25519) — Ed25519 signatures (RFC 8032)
- [ed448](https://segments.rs/s/ed448) — Ed448 signatures (RFC 8032)
- [jades](https://segments.rs/s/jades) — JAdES signatures in JSON, all levels (TS 119 182)
- [jwt](https://segments.rs/s/jwt) — compact JWTs signed with RS256
