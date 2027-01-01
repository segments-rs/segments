<!-- SPDX-FileCopyrightText: 2026 Andrii Co. -->
<!-- SPDX-License-Identifier: PolyForm-Small-Business-1.0.0 -->
<!-- Made by tools/segments/readmes.py from the crate's source. Don't edit here: change the source and run it again. -->

<a href="https://segments.rs"><img src="https://segments.rs/logo.png" align="right" width="72" height="72" alt="segments.rs"></a>

# http_client

The client side of HTTP/1.1 (RFC 9112), as the ACME program needs it: a request with an optional body, and a response parsed strictly.

A response must have a well-formed status line and fields, no obsolete line folding and no bare LF, and either one Content-Length, or chunked Transfer-Encoding, or neither and a body that runs to the connection's close. Both at once, or two lengths that differ, is refused, as RFC 9112 section 6.3 asks. Every read goes through `get` and every position through checked arithmetic.

- Package: <https://segments.rs/s/http_client>
- Specs: [RFC 9112](https://qed.re/rfc/#9112)
- Targets: `//http/client:http_client`

## Use it

With [seg](https://segments.rs/learn/seg.md) (it comes with the [installer](https://segments.rs/install)), in your project's folder, where `MODULE.bazel` is:

```sh
seg add http_client
```

## See also

- [client_https](https://segments.rs/s/client_https) — HTTPS requests and DNS queries from a program
- [aws_sigv4](https://segments.rs/s/aws_sigv4) — signing requests to AWS, Signature Version 4
- [http2_client](https://segments.rs/s/http2_client) — an HTTP/2 client connection (RFC 9113)
- [oauth_google](https://segments.rs/s/oauth_google) — Google credential JSON and service-account JWT claims
- [client_range](https://segments.rs/s/client_range) — Byte ranges for clients (RFC 9110)
- [http_cache](https://segments.rs/s/http_cache) — Cache-Control and ETag
- [http_form](https://segments.rs/s/http_form) — form bodies, application/x-www-form-urlencoded
- [http_head](https://segments.rs/s/http_head) — HTTP/1.1 request heads
- [http_parse](https://segments.rs/s/http_parse) — an HTTP/1.1 request parser
- [http_range](https://segments.rs/s/http_range) — HTTP range requests
- [http_reader](https://segments.rs/s/http_reader) — HTTP/1.1 responses of any length (RFC 9112)
- [jwt](https://segments.rs/s/jwt) — compact JWTs signed with RS256
