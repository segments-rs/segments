<!-- SPDX-FileCopyrightText: 2026 Andrii Co. -->
<!-- SPDX-License-Identifier: PolyForm-Small-Business-1.0.0 -->
<!-- Made by tools/segments/readmes.py from the crate's source. Don't edit here: change the source and run it again. -->

<a href="https://segments.rs"><img src="https://segments.rs/logo.png" align="right" width="72" height="72" alt="segments.rs"></a>

# rattle_web_h3

The site over HTTP/3: one long-running process on one UDP socket, with QUIC version 1, TLS 1.3, HTTP/3 and QPACK (`//quic/server`, `//http3`) written in Rattle and no foreign code.

It serves the document root as the HTTPS program does: GET and HEAD, the same path mapping (`static_path::map`) and `openat2` beneath the root, the same media types, dates, If-Modified-Since and security headers; other methods get 405. systemd binds the socket (`ListenDatagram=`, `Accept=no`) and passes it as fd 0 (`StandardInput=socket`), with the document root as the working directory, and the private key and certificate chain as open files from fd 3 on (`OpenFile=`).

- Package: <https://segments.rs/s/rattle_web_h3>
- Specs: [RFC 8470](https://qed.re/rfc/#8470), [RFC 9110](https://qed.re/rfc/#9110), [RFC 9114](https://qed.re/rfc/#9114)
- Targets: `//quic/web:rattle_web_h3`

## Run it

`seg` adds libraries only — how to run it is on [its page](https://segments.rs/s/rattle_web_h3).

## See also

- [p256](https://segments.rs/s/p256) — P-256 ECDSA signing and ECDH
- [http_cache](https://segments.rs/s/http_cache) — Cache-Control and ETag
- [http_date](https://segments.rs/s/http_date) — HTTP dates (IMF-fixdate)
- [content_encoding](https://segments.rs/s/content_encoding) — Accept-Encoding negotiation
- [file_cache](https://segments.rs/s/file_cache) — which files a server keeps in memory
- [canonical_link](https://segments.rs/s/canonical_link) — Link headers for pages
- [static_path](https://segments.rs/s/static_path) — request targets to safe file paths
- [http_range](https://segments.rs/s/http_range) — HTTP range requests
- [host_route](https://segments.rs/s/host_route) — host name routing for a website
- [web_settings](https://segments.rs/s/web_settings) — a site's names from typed settings, as redirect rules
- [log_visitor](https://segments.rs/s/log_visitor) — safe access log lines
- [hpack](https://segments.rs/s/hpack) — HTTP/2 header compression (RFC 7541)
- [http3](https://segments.rs/s/http3) — an HTTP/3 server (RFC 9114)
- [http3_head](https://segments.rs/s/http3_head) — the head of an HTTP/3 response
- [quic_body](https://segments.rs/s/quic_body) — file data for QUIC streams
- [quic_conns](https://segments.rs/s/quic_conns) — QUIC connection lookup and timers
- [quic_recovery](https://segments.rs/s/quic_recovery) — QUIC loss recovery (RFC 9002)
- [quic_server](https://segments.rs/s/quic_server) — a QUIC server connection (RFC 9000)
- [quic_steer](https://segments.rs/s/quic_steer) — steering for several QUIC servers on one port
- [settings](https://segments.rs/s/settings) — the settings that rexecd gives a program, without a heap
- [tls_keyholder](https://segments.rs/s/tls_keyholder) — TLS signatures from a process that has the key
