<!-- SPDX-FileCopyrightText: 2026 Andrii Co. -->
<!-- SPDX-License-Identifier: PolyForm-Small-Business-1.0.0 -->
<!-- Made by tools/segments/readmes.py from the crate's source. Don't edit here: change the source and run it again. -->

<a href="https://segments.rs"><img src="https://segments.rs/logo.png" align="right" width="72" height="72" alt="segments.rs"></a>

# quic_stream

QUIC version 1's streams (RFC 9000 sections 2 to 4), sans IO: reassembly of received data, retransmission of sent data, flow control, final sizes, resets, and stream IDs within their limits.

Nothing here allocates. A stream's bytes live in a ring buffer the caller gives, with one bit per byte beside it: `Recv` marks which bytes have come, `Send` which have been sent and which acknowledged. Flow control keeps every byte inside the ring: a receiver never lets the peer send past the ring's end (its limit is at most the read position plus the ring's size), and a sender never writes more than the ring holds beyond what was acknowledged.

- Package: <https://segments.rs/s/quic_stream>
- Specs: [RFC 9000](https://qed.re/rfc/#9000)
- Targets: `//quic/stream:quic_stream`

## Use it

With [seg](https://segments.rs/learn/seg.md) (it comes with the [installer](https://segments.rs/install)), in your project's folder, where `MODULE.bazel` is:

```sh
seg add quic_stream
```

## See also

- [quic_packet](https://segments.rs/s/quic_packet) — QUIC packets (RFC 9000, RFC 9001)
- [http3](https://segments.rs/s/http3) — an HTTP/3 server (RFC 9114)
- [http3_head](https://segments.rs/s/http3_head) — the head of an HTTP/3 response
- [quic_frame](https://segments.rs/s/quic_frame) — QUIC frames (RFC 9000)
- [quic_recovery](https://segments.rs/s/quic_recovery) — QUIC loss recovery (RFC 9002)
- [quic_server](https://segments.rs/s/quic_server) — a QUIC server connection (RFC 9000)
- [quic_bbr](https://segments.rs/s/quic_bbr) — BBR congestion control (draft-ietf-ccwg-bbr)
- [quic_body](https://segments.rs/s/quic_body) — file data for QUIC streams
- [quic_client](https://segments.rs/s/quic_client) — a QUIC client connection (RFC 9000)
- [quic_conns](https://segments.rs/s/quic_conns) — QUIC connection lookup and timers
- [quic_pair](https://segments.rs/s/quic_pair) — a QUIC client and server test
- [quic_steer](https://segments.rs/s/quic_steer) — steering for several QUIC servers on one port
