<!-- SPDX-FileCopyrightText: 2026 Andrii Co. -->
<!-- SPDX-License-Identifier: PolyForm-Small-Business-1.0.0 -->
<!-- Made by tools/segments/readmes.py from the crate's source. Don't edit here: change the source and run it again. -->

<a href="https://segments.rs"><img src="https://segments.rs/logo.png" align="right" width="72" height="72" alt="segments.rs"></a>

# http3

HTTP/3 (RFC 9114) for a server, sans IO, over QPACK with no dynamic table (`qpack`).

- **Requests:** a request stream is read whole (its bytes, then its FIN): one HEADERS frame, any DATA frames, and optionally trailers in a second HEADERS frame; frames of unknown types are skipped (they may be GREASE, RFC 9114 section 9), and HTTP/2's frame types and frames that belong on the control stream are H3_FRAME_UNEXPECTED. The fields are checked as section 4.3 asks (pseudo-header fields first, known, once each; lowercase names; no connection-specific fields), else H3_MESSAGE_ERROR.

- Package: <https://segments.rs/s/http3>
- Specs: [RFC 9000](https://qed.re/rfc/#9000), [RFC 9114](https://qed.re/rfc/#9114), [RFC 7541](https://qed.re/rfc/#7541), [RFC 9204](https://qed.re/rfc/#9204)
- Targets: `//http3:http3`

## Use it

With [seg](https://segments.rs/learn/seg.md) (it comes with the [installer](https://segments.rs/install)), in your project's folder, where `MODULE.bazel` is:

```sh
seg add http3
```

## See also

- [hpack](https://segments.rs/s/hpack) — HTTP/2 header compression (RFC 7541)
- [quic_packet](https://segments.rs/s/quic_packet) — QUIC packets (RFC 9000, RFC 9001)
- [http3_head](https://segments.rs/s/http3_head) — the head of an HTTP/3 response
- [quic_frame](https://segments.rs/s/quic_frame) — QUIC frames (RFC 9000)
- [quic_recovery](https://segments.rs/s/quic_recovery) — QUIC loss recovery (RFC 9002)
- [quic_server](https://segments.rs/s/quic_server) — a QUIC server connection (RFC 9000)
- [quic_stream](https://segments.rs/s/quic_stream) — QUIC streams (RFC 9000)
- [http2_server](https://segments.rs/s/http2_server) — an HTTP/2 server (RFC 9113)
- [http_head](https://segments.rs/s/http_head) — HTTP/1.1 request heads
- [rattle_web_h3](https://segments.rs/s/rattle_web_h3) — an HTTP/3 web server
- [svcb](https://segments.rs/s/svcb) — SVCB and HTTPS records for a client: where to connect
- [canonical_link](https://segments.rs/s/canonical_link) — Link headers for pages
