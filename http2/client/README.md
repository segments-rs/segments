<!-- SPDX-FileCopyrightText: 2026 Andrii Co. -->
<!-- SPDX-License-Identifier: PolyForm-Small-Business-1.0.0 -->
<!-- Made by tools/segments/readmes.py from the crate's source. Don't edit here: change the source and run it again. -->

<a href="https://segments.rs"><img src="https://segments.rs/logo.png" align="right" width="72" height="72" alt="segments.rs"></a>

# http2_client

HTTP/2 (RFC 9113) for a client, sans IO: one connection, and one stream after another on it.

`start` writes what a connection begins with, `open` a request's headers, and `send` as much of its body as the server takes now. The caller hands `receive` the bytes that it has read. It handles one frame at a time and says how many bytes that used, what to write back, and what happened: the response's headers, body data, trailers, a reset, or a window that opened.

- Package: <https://segments.rs/s/http2_client>
- Specs: [RFC 8740](https://qed.re/rfc/#8740), [RFC 9113](https://qed.re/rfc/#9113)
- Targets: `//http2/client:http2_client`

## Use it

With [seg](https://segments.rs/learn/seg.md) (it comes with the [installer](https://segments.rs/install)), in your project's folder, where `MODULE.bazel` is:

```sh
seg add http2_client
```

## See also

- [hpack](https://segments.rs/s/hpack) — HTTP/2 header compression (RFC 7541)
- [grpc_client](https://segments.rs/s/grpc_client) — unary gRPC calls for clients
- [http_client](https://segments.rs/s/http_client) — an HTTP/1.1 client (RFC 9112)
- [client_https](https://segments.rs/s/client_https) — HTTPS requests and DNS queries from a program
- [http2_server](https://segments.rs/s/http2_server) — an HTTP/2 server (RFC 9113)
- [http_head](https://segments.rs/s/http_head) — HTTP/1.1 request heads
- [http_parse](https://segments.rs/s/http_parse) — an HTTP/1.1 request parser
- [oauth_token](https://segments.rs/s/oauth_token) — OAuth token requests, answers, and when to refresh
- [aws_sigv4](https://segments.rs/s/aws_sigv4) — signing requests to AWS, Signature Version 4
- [client_policy](https://segments.rs/s/client_policy) — Redirect rules for clients
- [date_calc_format](https://segments.rs/s/date_calc_format) — calendar arithmetic and HTTP dates
- [http3](https://segments.rs/s/http3) — an HTTP/3 server (RFC 9114)
