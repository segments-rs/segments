<!-- SPDX-FileCopyrightText: 2026 Andrii Co. -->
<!-- SPDX-License-Identifier: PolyForm-Small-Business-1.0.0 -->
<!-- Made by tools/segments/readmes.py from the crate's source. Don't edit here: change the source and run it again. -->

<a href="https://segments.rs"><img src="https://segments.rs/logo.png" align="right" width="72" height="72" alt="segments.rs"></a>

# jwt

Compact JSON Web Tokens signed with RS256 (RFC 7515, RFC 7519).

The header and the claims are already JSON, and each has to be one object. The token is three base64url parts joined by dots. Signing hashes the first two parts with SHA-256 and signs that digest with `rsa::PrivateKey::sign_pkcs1`.

- Package: <https://segments.rs/s/jwt>
- Specs: [RFC 7515](https://qed.re/rfc/#7515), [RFC 7519](https://qed.re/rfc/#7519)
- Targets: `//oauth/jwt:jwt`

## Use it

With [seg](https://segments.rs/learn/seg.md) (it comes with the [installer](https://segments.rs/install)), in your project's folder, where `MODULE.bazel` is:

```sh
seg add jwt
```

## See also

- [base64](https://segments.rs/s/base64) — Base64url and PEM decoding
- [json](https://segments.rs/s/json) — strict JSON, reading and writing (RFC 8259)
- [rsa](https://segments.rs/s/rsa) — RSA signatures (RFC 8017)
- [aws_sigv4](https://segments.rs/s/aws_sigv4) — signing requests to AWS, Signature Version 4
- [http_client](https://segments.rs/s/http_client) — an HTTP/1.1 client (RFC 9112)
- [oauth_google](https://segments.rs/s/oauth_google) — Google credential JSON and service-account JWT claims
- [client_dns](https://segments.rs/s/client_dns) — DNS lookups by URL (RFC 4501)
- [client_https](https://segments.rs/s/client_https) — HTTPS requests and DNS queries from a program
- [git_https](https://segments.rs/s/git_https) — git fetch and push over HTTPS
- [http2_client](https://segments.rs/s/http2_client) — an HTTP/2 client connection (RFC 9113)
- [http_cache](https://segments.rs/s/http_cache) — Cache-Control and ETag
- [http_form](https://segments.rs/s/http_form) — form bodies, application/x-www-form-urlencoded
