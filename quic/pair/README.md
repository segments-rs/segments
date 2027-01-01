<!-- SPDX-FileCopyrightText: 2026 Andrii Co. -->
<!-- SPDX-License-Identifier: PolyForm-Small-Business-1.0.0 -->
<!-- Made by tools/segments/readmes.py from the crate's source. Don't edit here: change the source and run it again. -->

<a href="https://segments.rs"><img src="https://segments.rs/logo.png" align="right" width="72" height="72" alt="segments.rs"></a>

# quic_pair

Rattle's QUIC client (`quic/client`) and server (`quic/server`, behind its stateless `screen`) talk to each other in memory, over a network that may lose datagrams or hand them over in reverse, while the clock moves on.

Each run handshakes, echoes two streams larger than every window, and closes. The crate holds only its tests.

- Package: <https://segments.rs/s/quic_pair>
- Targets: `//quic/pair:quic_pair`

## Use it

With [seg](https://segments.rs/learn/seg.md) (it comes with the [installer](https://segments.rs/install)), in your project's folder, where `MODULE.bazel` is:

```sh
seg add quic_pair
```

## See also

- [quic_client](https://segments.rs/s/quic_client) — a QUIC client connection (RFC 9000)
- [quic_packet](https://segments.rs/s/quic_packet) — QUIC packets (RFC 9000, RFC 9001)
- [quic_recovery](https://segments.rs/s/quic_recovery) — QUIC loss recovery (RFC 9002)
- [quic_server](https://segments.rs/s/quic_server) — a QUIC server connection (RFC 9000)
- [rattle_quic_echo](https://segments.rs/s/rattle_quic_echo) — a QUIC echo server
- [quic_conns](https://segments.rs/s/quic_conns) — QUIC connection lookup and timers
- [quic_steer](https://segments.rs/s/quic_steer) — steering for several QUIC servers on one port
- [rattle_web_h3](https://segments.rs/s/rattle_web_h3) — an HTTP/3 web server
- [http3](https://segments.rs/s/http3) — an HTTP/3 server (RFC 9114)
- [quic_body](https://segments.rs/s/quic_body) — file data for QUIC streams
- [quic_frame](https://segments.rs/s/quic_frame) — QUIC frames (RFC 9000)
- [http3_head](https://segments.rs/s/http3_head) — the head of an HTTP/3 response
