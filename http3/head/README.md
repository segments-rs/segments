<!-- SPDX-FileCopyrightText: 2026 Andrii Co. -->
<!-- SPDX-License-Identifier: PolyForm-Small-Business-1.0.0 -->
<!-- Made by tools/segments/readmes.py from the crate's source. Don't edit here: change the source and run it again. -->

<a href="https://segments.rs"><img src="https://segments.rs/logo.png" align="right" width="72" height="72" alt="segments.rs"></a>

# http3_head

The head of an HTTP/3 response, written from a small record of what it depends on (docs/QUIC_MEMORY.md, M2): the HEADERS frame, with QPACK's static names, and the header of the DATA frame after it.

A server need not keep these bytes until they have arrived. It keeps the record, `Head`, and if a part is lost it writes them again. That is sound only if the same bytes come out, or a client would get a mix of two heads.

- Package: <https://segments.rs/s/http3_head>
- Specs: [RFC 9000](https://qed.re/rfc/#9000), [RFC 9204](https://qed.re/rfc/#9204)
- Targets: `//http3/head:http3_head`

## Use it

With [seg](https://segments.rs/learn/seg.md) (it comes with the [installer](https://segments.rs/install)), in your project's folder, where `MODULE.bazel` is:

```sh
seg add http3_head
```

## See also

- [http3](https://segments.rs/s/http3) — an HTTP/3 server (RFC 9114)
- [quic_frame](https://segments.rs/s/quic_frame) — QUIC frames (RFC 9000)
- [quic_packet](https://segments.rs/s/quic_packet) — QUIC packets (RFC 9000, RFC 9001)
- [quic_recovery](https://segments.rs/s/quic_recovery) — QUIC loss recovery (RFC 9002)
- [quic_server](https://segments.rs/s/quic_server) — a QUIC server connection (RFC 9000)
- [quic_stream](https://segments.rs/s/quic_stream) — QUIC streams (RFC 9000)
- [hpack](https://segments.rs/s/hpack) — HTTP/2 header compression (RFC 7541)
- [http_head](https://segments.rs/s/http_head) — HTTP/1.1 request heads
- [canonical_link](https://segments.rs/s/canonical_link) — Link headers for pages
- [date_calc_format](https://segments.rs/s/date_calc_format) — calendar arithmetic and HTTP dates
- [http2_server](https://segments.rs/s/http2_server) — an HTTP/2 server (RFC 9113)
- [http_reader](https://segments.rs/s/http_reader) — HTTP/1.1 responses of any length (RFC 9112)
