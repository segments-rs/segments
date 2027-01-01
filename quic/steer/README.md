<!-- SPDX-FileCopyrightText: 2026 Andrii Co. -->
<!-- SPDX-License-Identifier: PolyForm-Small-Business-1.0.0 -->
<!-- Made by tools/segments/readmes.py from the crate's source. Don't edit here: change the source and run it again. -->

<a href="https://segments.rs"><img src="https://segments.rs/logo.png" align="right" width="72" height="72" alt="segments.rs"></a>

# quic_steer

Which of several QUIC servers on one UDP port has a connection, told from its connection ID alone, sans IO.

The rule is one: the ID's first byte, modulo the number of servers, is the server's number. Linux applies it to each datagram with a filter on the port's sockets (`deploy/segments-rs/h3-workers.py`), and each server chooses its IDs by it (`own`, proved), so a client keeps its server when it moves to another address, and its first packets, sent again, reach the same one. A client's first ID is random, which spreads connections evenly.

- Package: <https://segments.rs/s/quic_steer>
- Specs: [RFC 8999](https://qed.re/rfc/#8999)
- Targets: `//quic/steer:quic_steer`

## Use it

With [seg](https://segments.rs/learn/seg.md) (it comes with the [installer](https://segments.rs/install)), in your project's folder, where `MODULE.bazel` is:

```sh
seg add quic_steer
```

## See also

- [quic_conns](https://segments.rs/s/quic_conns) — QUIC connection lookup and timers
- [quic_client](https://segments.rs/s/quic_client) — a QUIC client connection (RFC 9000)
- [quic_pair](https://segments.rs/s/quic_pair) — a QUIC client and server test
- [quic_server](https://segments.rs/s/quic_server) — a QUIC server connection (RFC 9000)
- [quic_body](https://segments.rs/s/quic_body) — file data for QUIC streams
- [quic_frame](https://segments.rs/s/quic_frame) — QUIC frames (RFC 9000)
- [quic_packet](https://segments.rs/s/quic_packet) — QUIC packets (RFC 9000, RFC 9001)
- [rattle_quic_echo](https://segments.rs/s/rattle_quic_echo) — a QUIC echo server
- [rattle_web_h3](https://segments.rs/s/rattle_web_h3) — an HTTP/3 web server
- [http3](https://segments.rs/s/http3) — an HTTP/3 server (RFC 9114)
- [http3_head](https://segments.rs/s/http3_head) — the head of an HTTP/3 response
- [quic_bbr](https://segments.rs/s/quic_bbr) — BBR congestion control (draft-ietf-ccwg-bbr)
