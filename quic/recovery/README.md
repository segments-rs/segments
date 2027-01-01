<!-- SPDX-FileCopyrightText: 2026 Andrii Co. -->
<!-- SPDX-License-Identifier: PolyForm-Small-Business-1.0.0 -->
<!-- Made by tools/segments/readmes.py from the crate's source. Don't edit here: change the source and run it again. -->

<a href="https://segments.rs"><img src="https://segments.rs/logo.png" align="right" width="72" height="72" alt="segments.rs"></a>

# quic_recovery

QUIC version 1's loss detection and congestion control (RFC 9002), sans IO, for a server, following the pseudocode of its Appendices A and B: RTT estimates, loss by packet threshold (3) and time threshold (9/8 of the RTT, at least 1 ms), the probe timeout and its backoff, recovery periods and persistent congestion.

What to send and how fast is BBR's to say (`//quic/bbr`). Times are microseconds from any start. RFC 9002 leaves these to the implementation, and this crate chooses: - Integer arithmetic: each 7/8, 3/4 and 9/8 is a multiplication, then a division rounding down.

- Package: <https://segments.rs/s/quic_recovery>
- Specs: [RFC 9000](https://qed.re/rfc/#9000), [RFC 9002](https://qed.re/rfc/#9002), [RFC 9368](https://qed.re/rfc/#9368)
- Targets: `//quic/recovery:quic_recovery`

## Use it

With [seg](https://segments.rs/learn/seg.md) (it comes with the [installer](https://segments.rs/install)), in your project's folder, where `MODULE.bazel` is:

```sh
seg add quic_recovery
```

## See also

- [quic_bbr](https://segments.rs/s/quic_bbr) — BBR congestion control (draft-ietf-ccwg-bbr)
- [http3](https://segments.rs/s/http3) — an HTTP/3 server (RFC 9114)
- [http3_head](https://segments.rs/s/http3_head) — the head of an HTTP/3 response
- [quic_frame](https://segments.rs/s/quic_frame) — QUIC frames (RFC 9000)
- [quic_packet](https://segments.rs/s/quic_packet) — QUIC packets (RFC 9000, RFC 9001)
- [quic_server](https://segments.rs/s/quic_server) — a QUIC server connection (RFC 9000)
- [quic_stream](https://segments.rs/s/quic_stream) — QUIC streams (RFC 9000)
- [quic_body](https://segments.rs/s/quic_body) — file data for QUIC streams
- [quic_client](https://segments.rs/s/quic_client) — a QUIC client connection (RFC 9000)
- [quic_conns](https://segments.rs/s/quic_conns) — QUIC connection lookup and timers
- [quic_pair](https://segments.rs/s/quic_pair) — a QUIC client and server test
- [quic_steer](https://segments.rs/s/quic_steer) — steering for several QUIC servers on one port
