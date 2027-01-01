<!-- SPDX-FileCopyrightText: 2026 Andrii Co. -->
<!-- SPDX-License-Identifier: PolyForm-Small-Business-1.0.0 -->
<!-- Made by tools/segments/readmes.py from the crate's source. Don't edit here: change the source and run it again. -->

<a href="https://segments.rs"><img src="https://segments.rs/logo.png" align="right" width="72" height="72" alt="segments.rs"></a>

# http_parse

The HTTP/1.1 request parser.

It reads bytes and does no IO, and it never panics. Each function's contract names its twin in `specs/Lib.antt`, and `proofs/Grammar.antt` shows that the twins accept exactly the grammar of RFC 9112 in its strict form.

- Package: <https://segments.rs/s/http_parse>
- Specs: [RFC 3864](https://qed.re/rfc/#3864), [RFC 5234](https://qed.re/rfc/#5234), [RFC 9110](https://qed.re/rfc/#9110), [RFC 9112](https://qed.re/rfc/#9112)
- Targets: `//http/parse:http_parse`

## Use it

With [seg](https://segments.rs/learn/seg.md) (it comes with the [installer](https://segments.rs/install)), in your project's folder, where `MODULE.bazel` is:

```sh
seg add http_parse
```

## See also

- [client_input](https://segments.rs/s/client_input) — Inputs and secrets for clients
- [client_policy](https://segments.rs/s/client_policy) — Redirect rules for clients
- [client_range](https://segments.rs/s/client_range) — Byte ranges for clients (RFC 9110)
- [http_cache](https://segments.rs/s/http_cache) — Cache-Control and ETag
- [http_head](https://segments.rs/s/http_head) — HTTP/1.1 request heads
- [http_range](https://segments.rs/s/http_range) — HTTP range requests
- [hpack](https://segments.rs/s/hpack) — HTTP/2 header compression (RFC 7541)
- [http2_client](https://segments.rs/s/http2_client) — an HTTP/2 client connection (RFC 9113)
- [http_client](https://segments.rs/s/http_client) — an HTTP/1.1 client (RFC 9112)
- [http_date](https://segments.rs/s/http_date) — HTTP dates (IMF-fixdate)
- [aws_sigv4](https://segments.rs/s/aws_sigv4) — signing requests to AWS, Signature Version 4
- [client_https](https://segments.rs/s/client_https) — HTTPS requests and DNS queries from a program
