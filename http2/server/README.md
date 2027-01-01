<!-- SPDX-FileCopyrightText: 2026 Andrii Co. -->
<!-- SPDX-License-Identifier: PolyForm-Small-Business-1.0.0 -->
<!-- Made by tools/segments/readmes.py from the crate's source. Don't edit here: change the source and run it again. -->

<a href="https://segments.rs"><img src="https://segments.rs/logo.png" align="right" width="72" height="72" alt="segments.rs"></a>

# http2_server

HTTP/2 (RFC 9113) for a server, sans IO.

The caller hands `receive` the bytes it has read; it handles one frame at a time and says how many bytes it used, what to write back (acknowledgements, window updates, resets, GOAWAY), and what happened: a request's headers, body data, trailers, a reset, a window opening, or the client leaving. Responses go out through `send_headers`, `send_data` and `send_reset`.

- Package: <https://segments.rs/s/http2_server>
- Specs: [RFC 7540](https://qed.re/rfc/#7540), [RFC 9110](https://qed.re/rfc/#9110), [RFC 9113](https://qed.re/rfc/#9113)
- Targets: `//http2/server:http2_server`

## Use it

With [seg](https://segments.rs/learn/seg.md) (it comes with the [installer](https://segments.rs/install)), in your project's folder, where `MODULE.bazel` is:

```sh
seg add http2_server
```

## See also

- [hpack](https://segments.rs/s/hpack) — HTTP/2 header compression (RFC 7541)
- [http3](https://segments.rs/s/http3) — an HTTP/3 server (RFC 9114)
- [http_head](https://segments.rs/s/http_head) — HTTP/1.1 request heads
- [http2_client](https://segments.rs/s/http2_client) — an HTTP/2 client connection (RFC 9113)
- [http3_head](https://segments.rs/s/http3_head) — the head of an HTTP/3 response
- [svcb](https://segments.rs/s/svcb) — SVCB and HTTPS records for a client: where to connect
- [canonical_link](https://segments.rs/s/canonical_link) — Link headers for pages
- [client_policy](https://segments.rs/s/client_policy) — Redirect rules for clients
- [content_encoding](https://segments.rs/s/content_encoding) — Accept-Encoding negotiation
- [date_calc_format](https://segments.rs/s/date_calc_format) — calendar arithmetic and HTTP dates
- [file_cache](https://segments.rs/s/file_cache) — which files a server keeps in memory
- [git_https](https://segments.rs/s/git_https) — git fetch and push over HTTPS
