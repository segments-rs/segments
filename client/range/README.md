<!-- SPDX-FileCopyrightText: 2026 Andrii Co. -->
<!-- SPDX-License-Identifier: PolyForm-Small-Business-1.0.0 -->
<!-- Made by tools/segments/readmes.py from the crate's source. Don't edit here: change the source and run it again. -->

<a href="https://segments.rs"><img src="https://segments.rs/logo.png" align="right" width="72" height="72" alt="segments.rs"></a>

# client_range

How a client asks for a part of a file, and whether what a server sends is that part (RFC 9110 section 14).

It does no IO: `want` reads what a user asks for, `value` writes the Range field's value, and `judge` says what the answer is. A server may ignore a range and send the whole file, send less than was asked, or send something else, and then a client that just writes what comes has a damaged file. Proved of each part that `judge` accepts: it starts at the first byte that was asked for, no byte in it wasn't, and it is called complete only if nothing is missing.

- Package: <https://segments.rs/s/client_range>
- Specs: [RFC 9110](https://qed.re/rfc/#9110)
- Targets: `//client/range:client_range`

## Use it

With [seg](https://segments.rs/learn/seg.md) (it comes with the [installer](https://segments.rs/install)), in your project's folder, where `MODULE.bazel` is:

```sh
seg add client_range
```

## See also

- [http_head](https://segments.rs/s/http_head) — HTTP/1.1 request heads
- [http_range](https://segments.rs/s/http_range) — HTTP range requests
- [client_input](https://segments.rs/s/client_input) — Inputs and secrets for clients
- [client_policy](https://segments.rs/s/client_policy) — Redirect rules for clients
- [http_cache](https://segments.rs/s/http_cache) — Cache-Control and ETag
- [http_parse](https://segments.rs/s/http_parse) — an HTTP/1.1 request parser
- [client_https](https://segments.rs/s/client_https) — HTTPS requests and DNS queries from a program
- [http_client](https://segments.rs/s/http_client) — an HTTP/1.1 client (RFC 9112)
- [client_messages](https://segments.rs/s/client_messages) — Protobuf messages one after another, for clients
- [file_cache](https://segments.rs/s/file_cache) — which files a server keeps in memory
- [http_reader](https://segments.rs/s/http_reader) — HTTP/1.1 responses of any length (RFC 9112)
- [oauth_google](https://segments.rs/s/oauth_google) — Google credential JSON and service-account JWT claims
