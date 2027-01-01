<!-- SPDX-FileCopyrightText: 2026 Andrii Co. -->
<!-- SPDX-License-Identifier: PolyForm-Small-Business-1.0.0 -->
<!-- Made by tools/segments/readmes.py from the crate's source. Don't edit here: change the source and run it again. -->

<a href="https://segments.rs"><img src="https://segments.rs/logo.png" align="right" width="72" height="72" alt="segments.rs"></a>

# rexec_node

rexec-node: what the other machines of a cluster talk to (rexec/README.md).

rexecd runs one for each connection. It takes only clients whose certificates lead to a pinned root and whose names its settings allow, speaks gRPC with them, and passes each message on to its rexecd, which decides. It holds no rights of its own: it can read its connection and that one channel, and open nothing.

- Package: <https://segments.rs/s/rexec_node>
- Targets: `//rexec/node:rexec_node`

## Run it

`seg` adds libraries only — how to run it is on [its page](https://segments.rs/s/rexec_node).

## See also

- [mldsa](https://segments.rs/s/mldsa) — ML-DSA signatures (FIPS 204)
- [grpc](https://segments.rs/s/grpc) — gRPC over HTTP/2 for servers
- [hpack](https://segments.rs/s/hpack) — HTTP/2 header compression (RFC 7541)
- [http2_server](https://segments.rs/s/http2_server) — an HTTP/2 server (RFC 9113)
- [protobuf](https://segments.rs/s/protobuf) — the Protocol Buffers wire format
- [settings](https://segments.rs/s/settings) — the settings that rexecd gives a program, without a heap
- [tls_clients](https://segments.rs/s/tls_clients) — which clients a mutual-TLS server lets in
- [tls_server](https://segments.rs/s/tls_server) — a TLS 1.3 server (RFC 8446)
- [rexec_lead](https://segments.rs/s/rexec_lead) — rolls a program out over the machines of a cluster
- [iptfsd](https://segments.rs/s/iptfsd) — a tunnel that hides how much goes through it, and when
- [netprobed](https://segments.rs/s/netprobed) — ping, traceroute and more over gRPC, for clients with a certificate
- [ntsked](https://segments.rs/s/ntsked) — a key exchange server for Network Time Security
