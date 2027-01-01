<!-- SPDX-FileCopyrightText: 2026 Andrii Co. -->
<!-- SPDX-License-Identifier: PolyForm-Small-Business-1.0.0 -->
<!-- Made by tools/segments/readmes.py from the crate's source. Don't edit here: change the source and run it again. -->

<a href="https://segments.rs"><img src="https://segments.rs/logo.png" align="right" width="72" height="72" alt="segments.rs"></a>

# dtls_pair

Rattle's DTLS 1.3 client (`dtls/client`) and server (`dtls/server`, behind its stateless `screen`) talk to each other in memory, over a network that may lose every Nth datagram or hand them over in reverse, while the clock moves on.

Each run handshakes, echoes data, updates keys both ways and closes. The crate holds only its tests.

- Package: <https://segments.rs/s/dtls_pair>
- Targets: `//dtls/pair:dtls_pair`

## Use it

With [seg](https://segments.rs/learn/seg.md) (it comes with the [installer](https://segments.rs/install)), in your project's folder, where `MODULE.bazel` is:

```sh
seg add dtls_pair
```

## See also

- [dtls_client](https://segments.rs/s/dtls_client) — a DTLS 1.3 client (RFC 9147)
- [dtls_server](https://segments.rs/s/dtls_server) — a DTLS 1.3 server (RFC 9147)
- [srtp](https://segments.rs/s/srtp) — SRTP and SRTCP (RFC 3711)
- [coap](https://segments.rs/s/coap) — CoAP messages (RFC 7252)
- [dtls_tunnel](https://segments.rs/s/dtls_tunnel) — IP tunnel frames over DTLS 1.3
- [rattle_dtls_echo](https://segments.rs/s/rattle_dtls_echo) — a DTLS 1.3 echo server
- [dtls_handshake](https://segments.rs/s/dtls_handshake) — DTLS 1.3 handshake transport
- [dtls_identity](https://segments.rs/s/dtls_identity) — DTLS 1.3 peer authentication
- [dtls_record](https://segments.rs/s/dtls_record) — the DTLS 1.3 record layer
