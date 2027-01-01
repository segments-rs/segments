<!-- SPDX-FileCopyrightText: 2026 Andrii Co. -->
<!-- SPDX-License-Identifier: PolyForm-Small-Business-1.0.0 -->
<!-- Made by tools/segments/readmes.py from the crate's source. Don't edit here: change the source and run it again. -->

<a href="https://segments.rs"><img src="https://segments.rs/logo.png" align="right" width="72" height="72" alt="segments.rs"></a>

# http_reader

Reads an HTTP/1.1 response (RFC 9112) as it arrives, for a client.

A `Reader` keeps the response's head, up to 64 KiB, and gives the body as pieces of the caller's own input. So a body can have any length, and nothing of it is copied or kept. The body ends where RFC 9112 section 6.3 says: with the head for a HEAD request and for the statuses 204 and 304, with the last chunk, after Content-Length bytes, or else with the connection.

- Package: <https://segments.rs/s/http_reader>
- Specs: [RFC 9931](https://qed.re/rfc/#9931), [RFC 9112](https://qed.re/rfc/#9112)
- Targets: `//http/reader:http_reader`

## Use it

With [seg](https://segments.rs/learn/seg.md) (it comes with the [installer](https://segments.rs/install)), in your project's folder, where `MODULE.bazel` is:

```sh
seg add http_reader
```

## See also

- [client_messages](https://segments.rs/s/client_messages) — Protobuf messages one after another, for clients
- [http3_head](https://segments.rs/s/http3_head) — the head of an HTTP/3 response
- [http_client](https://segments.rs/s/http_client) — an HTTP/1.1 client (RFC 9112)
- [http_head](https://segments.rs/s/http_head) — HTTP/1.1 request heads
- [svcb](https://segments.rs/s/svcb) — SVCB and HTTPS records for a client: where to connect
- [client_https](https://segments.rs/s/client_https) — HTTPS requests and DNS queries from a program
- [client_input](https://segments.rs/s/client_input) — Inputs and secrets for clients
- [client_policy](https://segments.rs/s/client_policy) — Redirect rules for clients
- [client_range](https://segments.rs/s/client_range) — Byte ranges for clients (RFC 9110)
- [cloud_secrets](https://segments.rs/s/cloud_secrets) — secrets from Google, AWS, OpenBao and Vault
- [content_encoding](https://segments.rs/s/content_encoding) — Accept-Encoding negotiation
- [date_calc_format](https://segments.rs/s/date_calc_format) — calendar arithmetic and HTTP dates
