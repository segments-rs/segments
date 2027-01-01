<!-- SPDX-FileCopyrightText: 2026 Andrii Co. -->
<!-- SPDX-License-Identifier: PolyForm-Small-Business-1.0.0 -->
<!-- Made by tools/segments/readmes.py from the crate's source. Don't edit here: change the source and run it again. -->

<a href="https://segments.rs"><img src="https://segments.rs/logo.png" align="right" width="72" height="72" alt="segments.rs"></a>

# quic_conns

A QUIC server's connections, found and timed (docs/QUIC_SCALE.md, S1), so that the work a datagram brings is its own connection's and the timers that are due, never a visit to every connection.

- `siphash24`: SipHash-2-4 (Aumasson and Bernstein, 2012), a keyed hash. Connection IDs that clients choose go through it with a key the server drew, so no client can aim its IDs at one part of the index. - The index: open addressing with linear probing over a slice of `Entry` the caller gives, from a key's hash (a connection ID, or a client's chosen ID with its address) to a connection's number; keys aren't kept, so the caller checks each connection offered against its own state (docs/QUIC_SCALE.md, S5).

- Package: <https://segments.rs/s/quic_conns>
- Targets: `//quic/conns:quic_conns`

## Use it

With [seg](https://segments.rs/learn/seg.md) (it comes with the [installer](https://segments.rs/install)), in your project's folder, where `MODULE.bazel` is:

```sh
seg add quic_conns
```

## See also

- [quic_steer](https://segments.rs/s/quic_steer) — steering for several QUIC servers on one port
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
