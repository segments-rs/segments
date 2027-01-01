<!-- SPDX-FileCopyrightText: 2026 Andrii Co. -->
<!-- SPDX-License-Identifier: PolyForm-Small-Business-1.0.0 -->
<!-- Made by tools/segments/readmes.py from the crate's source. Don't edit here: change the source and run it again. -->

<a href="https://segments.rs"><img src="https://segments.rs/logo.png" align="right" width="72" height="72" alt="segments.rs"></a>

# http_head

The request head: CRLF lines, the request line, field lines, Host and framing.

It reads bytes and does no IO, and it never panics. The policy is strict and never repairs. A line must end in CRLF, a bare CR or LF is refused, the head may hold at most `MAX_FIELDS` field lines, Host must appear exactly once, and a request may not carry a body: any Transfer-Encoding, and any Content-Length other than zero, is refused and the connection closes.

- Package: <https://segments.rs/s/http_head>
- Specs: [RFC 9110](https://qed.re/rfc/#9110), [RFC 9112](https://qed.re/rfc/#9112)
- Targets: `//http/head:http_head`

## Use it

With [seg](https://segments.rs/learn/seg.md) (it comes with the [installer](https://segments.rs/install)), in your project's folder, where `MODULE.bazel` is:

```sh
seg add http_head
```

## See also

- [http_parse](https://segments.rs/s/http_parse) — an HTTP/1.1 request parser
- [client_input](https://segments.rs/s/client_input) — Inputs and secrets for clients
- [client_policy](https://segments.rs/s/client_policy) — Redirect rules for clients
- [client_range](https://segments.rs/s/client_range) — Byte ranges for clients (RFC 9110)
- [http_cache](https://segments.rs/s/http_cache) — Cache-Control and ETag
- [http_range](https://segments.rs/s/http_range) — HTTP range requests
- [svcb](https://segments.rs/s/svcb) — SVCB and HTTPS records for a client: where to connect
- [http2_server](https://segments.rs/s/http2_server) — an HTTP/2 server (RFC 9113)
- [http3](https://segments.rs/s/http3) — an HTTP/3 server (RFC 9114)
- [http3_head](https://segments.rs/s/http3_head) — the head of an HTTP/3 response
- [canonical_link](https://segments.rs/s/canonical_link) — Link headers for pages
- [date_calc_format](https://segments.rs/s/date_calc_format) — calendar arithmetic and HTTP dates
