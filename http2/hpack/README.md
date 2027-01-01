<!-- SPDX-FileCopyrightText: 2026 Andrii Co. -->
<!-- SPDX-License-Identifier: PolyForm-Small-Business-1.0.0 -->
<!-- Made by tools/segments/readmes.py from the crate's source. Don't edit here: change the source and run it again. -->

<a href="https://segments.rs"><img src="https://segments.rs/logo.png" align="right" width="72" height="72" alt="segments.rs"></a>

# hpack

HPACK (RFC 7541), HTTP/2's header compression: a decoder with a bounded dynamic table, and an encoder that uses only the static table and plain literals, so it keeps no state and never needs Huffman coding.

Every read of a header block goes through `get` and every position through checked arithmetic; integers are bounded, so a block can't overflow anything; the dynamic table never exceeds the size the server advertised; and a decoded list never exceeds the buffer it is given. What RFC 7541 calls a decoding error is refused: an index of 0 or past the table, a size update that isn't at the start of a block or exceeds the advertised size, the EOS symbol in a string, or padding longer than 7 bits or not all ones.

- Package: <https://segments.rs/s/hpack>
- Specs: [RFC 7541](https://qed.re/rfc/#7541), [RFC 9204](https://qed.re/rfc/#9204)
- Targets: `//http2/hpack:hpack`

## Use it

With [seg](https://segments.rs/learn/seg.md) (it comes with the [installer](https://segments.rs/install)), in your project's folder, where `MODULE.bazel` is:

```sh
seg add hpack
```

## See also

- [grpc_client](https://segments.rs/s/grpc_client) — unary gRPC calls for clients
- [http3_head](https://segments.rs/s/http3_head) — the head of an HTTP/3 response
- [http2_client](https://segments.rs/s/http2_client) — an HTTP/2 client connection (RFC 9113)
- [http2_server](https://segments.rs/s/http2_server) — an HTTP/2 server (RFC 9113)
- [http_head](https://segments.rs/s/http_head) — HTTP/1.1 request heads
- [http_parse](https://segments.rs/s/http_parse) — an HTTP/1.1 request parser
- [client_policy](https://segments.rs/s/client_policy) — Redirect rules for clients
- [date_calc_format](https://segments.rs/s/date_calc_format) — calendar arithmetic and HTTP dates
- [http3](https://segments.rs/s/http3) — an HTTP/3 server (RFC 9114)
- [http_client](https://segments.rs/s/http_client) — an HTTP/1.1 client (RFC 9112)
- [http_date](https://segments.rs/s/http_date) — HTTP dates (IMF-fixdate)
- [http_form](https://segments.rs/s/http_form) — form bodies, application/x-www-form-urlencoded
