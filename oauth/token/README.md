<!-- SPDX-FileCopyrightText: 2026 Andrii Co. -->
<!-- SPDX-License-Identifier: PolyForm-Small-Business-1.0.0 -->
<!-- Made by tools/segments/readmes.py from the crate's source. Don't edit here: change the source and run it again. -->

<a href="https://segments.rs"><img src="https://segments.rs/logo.png" align="right" width="72" height="72" alt="segments.rs"></a>

# oauth_token

OAuth token requests and answers (RFC 6749).

A jwt-bearer POST and a refresh-token POST are form bodies. A successful answer is JSON with `access_token` and `token_type` `Bearer` in any case. `expires_in` defaults to 3600 if it is missing.

- Package: <https://segments.rs/s/oauth_token>
- Specs: [RFC 6749](https://qed.re/rfc/#6749)
- Targets: `//oauth/token:oauth_token`

## Use it

With [seg](https://segments.rs/learn/seg.md) (it comes with the [installer](https://segments.rs/install)), in your project's folder, where `MODULE.bazel` is:

```sh
seg add oauth_token
```

## See also

- [json](https://segments.rs/s/json) — strict JSON, reading and writing (RFC 8259)
- [http_form](https://segments.rs/s/http_form) — form bodies, application/x-www-form-urlencoded
- [http2_client](https://segments.rs/s/http2_client) — an HTTP/2 client connection (RFC 9113)
- [aws_sigv4](https://segments.rs/s/aws_sigv4) — signing requests to AWS, Signature Version 4
- [client_https](https://segments.rs/s/client_https) — HTTPS requests and DNS queries from a program
- [client_url](https://segments.rs/s/client_url) — URLs for clients (RFC 3986)
- [cloud_secrets](https://segments.rs/s/cloud_secrets) — secrets from Google, AWS, OpenBao and Vault
- [git_https](https://segments.rs/s/git_https) — git fetch and push over HTTPS
- [hpack](https://segments.rs/s/hpack) — HTTP/2 header compression (RFC 7541)
- [http2_server](https://segments.rs/s/http2_server) — an HTTP/2 server (RFC 9113)
- [http_client](https://segments.rs/s/http_client) — an HTTP/1.1 client (RFC 9112)
- [http_head](https://segments.rs/s/http_head) — HTTP/1.1 request heads
