<!-- SPDX-FileCopyrightText: 2026 Andrii Co. -->
<!-- SPDX-License-Identifier: PolyForm-Small-Business-1.0.0 -->
<!-- Made by tools/segments/readmes.py from the crate's source. Don't edit here: change the source and run it again. -->

<a href="https://segments.rs"><img src="https://segments.rs/logo.png" align="right" width="72" height="72" alt="segments.rs"></a>

# quic_body

A stream's data when it is a file: no copy of it is kept, only how far it has gone and which parts were lost, to be read from the file again (docs/QUIC_SPEED.md, F2).

The packets that carried it are in recovery's records, and each of those ends once, acknowledged or lost. So a byte below `next` is in a record outstanding (`flying` counts them), in a lost range, or acknowledged, and all of it has arrived when nothing is left to send, no range is lost and nothing is flying. The lost ranges are kept sorted and apart, RANGES at most.

- Package: <https://segments.rs/s/quic_body>
- Targets: `//quic/body:quic_body`

## Use it

With [seg](https://segments.rs/learn/seg.md) (it comes with the [installer](https://segments.rs/install)), in your project's folder, where `MODULE.bazel` is:

```sh
seg add quic_body
```

## See also

- [quic_stream](https://segments.rs/s/quic_stream) — QUIC streams (RFC 9000)
- [quic_client](https://segments.rs/s/quic_client) — a QUIC client connection (RFC 9000)
- [quic_conns](https://segments.rs/s/quic_conns) — QUIC connection lookup and timers
- [quic_frame](https://segments.rs/s/quic_frame) — QUIC frames (RFC 9000)
- [quic_packet](https://segments.rs/s/quic_packet) — QUIC packets (RFC 9000, RFC 9001)
- [quic_pair](https://segments.rs/s/quic_pair) — a QUIC client and server test
- [quic_recovery](https://segments.rs/s/quic_recovery) — QUIC loss recovery (RFC 9002)
- [quic_server](https://segments.rs/s/quic_server) — a QUIC server connection (RFC 9000)
- [quic_steer](https://segments.rs/s/quic_steer) — steering for several QUIC servers on one port
- [rattle_quic_echo](https://segments.rs/s/rattle_quic_echo) — a QUIC echo server
- [rattle_web_h3](https://segments.rs/s/rattle_web_h3) — an HTTP/3 web server
- [http3](https://segments.rs/s/http3) — an HTTP/3 server (RFC 9114)
