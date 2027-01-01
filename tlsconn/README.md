<!-- SPDX-FileCopyrightText: 2026 Andrii Co. -->
<!-- SPDX-License-Identifier: PolyForm-Small-Business-1.0.0 -->
<!-- Made by tools/segments/readmes.py from the crate's source. Don't edit here: change the source and run it again. -->

<a href="https://segments.rs"><img src="https://segments.rs/logo.png" align="right" width="72" height="72" alt="segments.rs"></a>

# rattle_web_tls

The HTTPS shell: one process per TLS connection.

systemd accepts the connection (`Accept=yes`) and passes it as fd 0 and fd 1, with the document root as the working directory, and the private key and certificate chain as open files from fd 3 on (`OpenFile=`). An ML-DSA-87 key and its chain may come too, for a client that lists mldsa87 and not ECDSA (CNSA 2.0). A file holding one certificate that is neither key's is the pinned root of client certificates: with it, every client must present an ML-DSA-87 chain to that root (CNSA 2.0's mutual TLS).

- Package: <https://segments.rs/s/rattle_web_tls>
- Specs: [RFC 9110](https://qed.re/rfc/#9110), [RFC 9113](https://qed.re/rfc/#9113)
- Targets: `//tlsconn:rattle_web_tls`

## Run it

`seg` adds libraries only — how to run it is on [its page](https://segments.rs/s/rattle_web_tls).

## See also

- [mldsa](https://segments.rs/s/mldsa) — ML-DSA signatures (FIPS 204)
- [p256](https://segments.rs/s/p256) — P-256 ECDSA signing and ECDH
- [health_pb](https://segments.rs/s/health_pb) — gRPC health checking messages
- [reflection_pb](https://segments.rs/s/reflection_pb) — gRPC server reflection messages
- [reflection_v1alpha_pb](https://segments.rs/s/reflection_v1alpha_pb) — gRPC server reflection messages, older name
- [status_pb](https://segments.rs/s/status_pb) — the server status service's messages
- [grpc](https://segments.rs/s/grpc) — gRPC over HTTP/2 for servers
- [grpc_reflection](https://segments.rs/s/grpc_reflection) — server reflection, so that grpcurl needs no .proto file
- [grpc_web](https://segments.rs/s/grpc_web) — gRPC-Web, for pages in a browser
- [protobuf](https://segments.rs/s/protobuf) — the Protocol Buffers wire format
- [http_cache](https://segments.rs/s/http_cache) — Cache-Control and ETag
- [http_date](https://segments.rs/s/http_date) — HTTP dates (IMF-fixdate)
- [date_calc_format](https://segments.rs/s/date_calc_format) — calendar arithmetic and HTTP dates
- [content_encoding](https://segments.rs/s/content_encoding) — Accept-Encoding negotiation
- [http_head](https://segments.rs/s/http_head) — HTTP/1.1 request heads
- [canonical_link](https://segments.rs/s/canonical_link) — Link headers for pages
- [static_path](https://segments.rs/s/static_path) — request targets to safe file paths
- [http_range](https://segments.rs/s/http_range) — HTTP range requests
- [host_route](https://segments.rs/s/host_route) — host name routing for a website
- [web_settings](https://segments.rs/s/web_settings) — a site's names from typed settings, as redirect rules
- [log_visitor](https://segments.rs/s/log_visitor) — safe access log lines
- [hpack](https://segments.rs/s/hpack) — HTTP/2 header compression (RFC 7541)
- [http2_server](https://segments.rs/s/http2_server) — an HTTP/2 server (RFC 9113)
- [settings](https://segments.rs/s/settings) — the settings that rexecd gives a program, without a heap
- [tls_clients](https://segments.rs/s/tls_clients) — which clients a mutual-TLS server lets in
- [tls_keyholder](https://segments.rs/s/tls_keyholder) — TLS signatures from a process that has the key
- [tls_server](https://segments.rs/s/tls_server) — a TLS 1.3 server (RFC 8446)
