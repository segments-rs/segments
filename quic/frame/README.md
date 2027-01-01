<!-- SPDX-FileCopyrightText: 2026 Andrii Co. -->
<!-- SPDX-License-Identifier: PolyForm-Small-Business-1.0.0 -->
<!-- Made by tools/segments/readmes.py from the crate's source. Don't edit here: change the source and run it again. -->

<a href="https://segments.rs"><img src="https://segments.rs/logo.png" align="right" width="72" height="72" alt="segments.rs"></a>

# quic_frame

QUIC's frames (RFC 9000 section 19, and DATAGRAM of RFC 9221) and transport parameters (section 18), sans IO.

`read_frame` reads one frame strictly into a `Frame`, whose fields mean what the frame's type says (listed at `Frame`), or gives the transport error to close with: FRAME_ENCODING_ERROR for an unknown type, a truncated or impossible field (an ACK range below zero, an offset past 2^62 - 1, an empty NEW_TOKEN, a connection ID of 0 or more than 20 bytes), and PROTOCOL_VIOLATION for a type in a longer encoding than it needs (section 12.4). Data (CRYPTO, STREAM, NEW_TOKEN, a close's reason) is left in the packet and given as a range.

- Package: <https://segments.rs/s/quic_frame>
- Specs: [RFC 9000](https://qed.re/rfc/#9000), [RFC 9221](https://qed.re/rfc/#9221), [RFC 9368](https://qed.re/rfc/#9368)
- Targets: `//quic/frame:quic_frame`

## Use it

With [seg](https://segments.rs/learn/seg.md) (it comes with the [installer](https://segments.rs/install)), in your project's folder, where `MODULE.bazel` is:

```sh
seg add quic_frame
```

## See also

- [quic_packet](https://segments.rs/s/quic_packet) — QUIC packets (RFC 9000, RFC 9001)
- [http3](https://segments.rs/s/http3) — an HTTP/3 server (RFC 9114)
- [http3_head](https://segments.rs/s/http3_head) — the head of an HTTP/3 response
- [quic_recovery](https://segments.rs/s/quic_recovery) — QUIC loss recovery (RFC 9002)
- [quic_server](https://segments.rs/s/quic_server) — a QUIC server connection (RFC 9000)
- [quic_stream](https://segments.rs/s/quic_stream) — QUIC streams (RFC 9000)
- [quic_body](https://segments.rs/s/quic_body) — file data for QUIC streams
- [quic_client](https://segments.rs/s/quic_client) — a QUIC client connection (RFC 9000)
- [quic_conns](https://segments.rs/s/quic_conns) — QUIC connection lookup and timers
- [quic_pair](https://segments.rs/s/quic_pair) — a QUIC client and server test
- [quic_steer](https://segments.rs/s/quic_steer) — steering for several QUIC servers on one port
- [rattle_quic_echo](https://segments.rs/s/rattle_quic_echo) — a QUIC echo server
