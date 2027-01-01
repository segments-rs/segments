<!-- SPDX-FileCopyrightText: 2026 Andrii Co. -->
<!-- SPDX-License-Identifier: PolyForm-Small-Business-1.0.0 -->
<!-- Made by tools/segments/readmes.py from the crate's source. Don't edit here: change the source and run it again. -->

<a href="https://segments.rs"><img src="https://segments.rs/logo.png" align="right" width="72" height="72" alt="segments.rs"></a>

# dtls_tunnel

The frames of an IP tunnel between two hosts over DTLS 1.3 (use D: both roles, connection IDs, mutual authentication), sans IO.

This framing is this project's own: one frame per DTLS application record, its first byte the type. - DATA (0): one IP packet, IPv4 or IPv6, whose own length fields must agree with the record's (a packet cut or padded is refused, so nothing malformed reaches the host's stack). - KEEPALIVE (1) and KEEPALIVE_REPLY (2): 8 bytes of nonce, echoed; with NAT bindings that time out, they keep the path open, and they tell a dead peer from a quiet one (`Liveness`).

- Package: <https://segments.rs/s/dtls_tunnel>
- Targets: `//dtls/tunnel:dtls_tunnel`

## Use it

With [seg](https://segments.rs/learn/seg.md) (it comes with the [installer](https://segments.rs/install)), in your project's folder, where `MODULE.bazel` is:

```sh
seg add dtls_tunnel
```

## See also

- [dtls_handshake](https://segments.rs/s/dtls_handshake) — DTLS 1.3 handshake transport
- [dtls_client](https://segments.rs/s/dtls_client) — a DTLS 1.3 client (RFC 9147)
- [dtls_identity](https://segments.rs/s/dtls_identity) — DTLS 1.3 peer authentication
- [dtls_pair](https://segments.rs/s/dtls_pair) — a DTLS 1.3 client and server test
- [dtls_record](https://segments.rs/s/dtls_record) — the DTLS 1.3 record layer
- [dtls_server](https://segments.rs/s/dtls_server) — a DTLS 1.3 server (RFC 9147)
- [rattle_dtls_echo](https://segments.rs/s/rattle_dtls_echo) — a DTLS 1.3 echo server
- [srtp](https://segments.rs/s/srtp) — SRTP and SRTCP (RFC 3711)
