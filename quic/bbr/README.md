<!-- SPDX-FileCopyrightText: 2026 Andrii Co. -->
<!-- SPDX-License-Identifier: PolyForm-Small-Business-1.0.0 -->
<!-- Made by tools/segments/readmes.py from the crate's source. Don't edit here: change the source and run it again. -->

<a href="https://segments.rs"><img src="https://segments.rs/logo.png" align="right" width="72" height="72" alt="segments.rs"></a>

# quic_bbr

BBR version 3 (draft-ietf-ccwg-bbr-07), sans IO: how much a connection may have in flight (`cwnd`) and how fast it may send, from a model of the path: its rate and its round trip.

`//quic/recovery` calls it (docs/QUIC_SPEED.md, F3). The functions are the draft's, named as there. Times are microseconds, rates bytes a second.

- Package: <https://segments.rs/s/quic_bbr>
- Specs: [RFC 9002](https://qed.re/rfc/#9002)
- Targets: `//quic/bbr:quic_bbr`

## Use it

With [seg](https://segments.rs/learn/seg.md) (it comes with the [installer](https://segments.rs/install)), in your project's folder, where `MODULE.bazel` is:

```sh
seg add quic_bbr
```

## See also

- [quic_recovery](https://segments.rs/s/quic_recovery) — QUIC loss recovery (RFC 9002)
- [quic_stream](https://segments.rs/s/quic_stream) — QUIC streams (RFC 9000)
- [http3](https://segments.rs/s/http3) — an HTTP/3 server (RFC 9114)
- [http3_head](https://segments.rs/s/http3_head) — the head of an HTTP/3 response
- [quic_body](https://segments.rs/s/quic_body) — file data for QUIC streams
- [quic_client](https://segments.rs/s/quic_client) — a QUIC client connection (RFC 9000)
- [quic_conns](https://segments.rs/s/quic_conns) — QUIC connection lookup and timers
- [quic_frame](https://segments.rs/s/quic_frame) — QUIC frames (RFC 9000)
- [quic_packet](https://segments.rs/s/quic_packet) — QUIC packets (RFC 9000, RFC 9001)
- [quic_pair](https://segments.rs/s/quic_pair) — a QUIC client and server test
- [quic_server](https://segments.rs/s/quic_server) — a QUIC server connection (RFC 9000)
- [quic_steer](https://segments.rs/s/quic_steer) — steering for several QUIC servers on one port
