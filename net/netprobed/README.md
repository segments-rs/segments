<!-- SPDX-FileCopyrightText: 2026 Andrii Co. -->
<!-- SPDX-License-Identifier: PolyForm-Small-Business-1.0.0 -->
<!-- Made by tools/segments/readmes.py from the crate's source. Don't edit here: change the source and run it again. -->

<a href="https://segments.rs"><img src="https://segments.rs/logo.png" align="right" width="72" height="72" alt="segments.rs"></a>

# netprobed

netprobed answers questions about the network over gRPC (proto/re/qed/netprobe/v1): whether a host answers, over which routers packets go there, how large they may be, how long a TCP connection takes, and what a name's addresses are.

rexecd runs one for each connection (rexec/README.md), and gives it raw sockets, its settings, an ML-DSA-87 key and a certificate. It takes only clients whose certificates lead to a pinned root and whose names its settings allow, and probes no local network unless they say so. A job ends when its client goes.

- Package: <https://segments.rs/s/netprobed>
- Targets: `//net/netprobed:netprobed`

## Run it

`seg` adds libraries only — how to run it is on [its page](https://segments.rs/s/netprobed).

## See also

- [args](https://segments.rs/s/args) — command-line argument parsing
- [mldsa](https://segments.rs/s/mldsa) — ML-DSA signatures (FIPS 204)
- [grpc](https://segments.rs/s/grpc) — gRPC over HTTP/2 for servers
- [hpack](https://segments.rs/s/hpack) — HTTP/2 header compression (RFC 7541)
- [http2_server](https://segments.rs/s/http2_server) — an HTTP/2 server (RFC 9113)
- [dnsclient](https://segments.rs/s/dnsclient) — DNS queries over UDP and TCP
- [dnswire](https://segments.rs/s/dnswire) — DNS messages, parsed and printed
- [prober](https://segments.rs/s/prober) — sends the probes of ping and traceroute, and hears the answers
- [probing](https://segments.rs/s/probing) — what ping and traceroute send, and which packet answers it
- [protobuf](https://segments.rs/s/protobuf) — the Protocol Buffers wire format
- [settings](https://segments.rs/s/settings) — the settings that rexecd gives a program, without a heap
- [tls_clients](https://segments.rs/s/tls_clients) — which clients a mutual-TLS server lets in
- [tls_server](https://segments.rs/s/tls_server) — a TLS 1.3 server (RFC 8446)
