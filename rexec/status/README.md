<!-- SPDX-FileCopyrightText: 2026 Andrii Co. -->
<!-- SPDX-License-Identifier: PolyForm-Small-Business-1.0.0 -->
<!-- Made by tools/segments/readmes.py from the crate's source. Don't edit here: change the source and run it again. -->

<a href="https://segments.rs"><img src="https://segments.rs/logo.png" align="right" width="72" height="72" alt="segments.rs"></a>

# rexec_status

rexec-status: shows what a machine's services do, from the history that rexec-meter writes, to a browser and over gRPC (rexec/README.md).

rexecd runs one for each connection. A client shows a certificate, or a password, which rexecd's configuration should allow from local networks only. It can read its connection and the files that it was given, write to the connection and its log, and open nothing.

- Package: <https://segments.rs/s/rexec_status>
- Specs: [RFC 7617](https://qed.re/rfc/#7617)
- Targets: `//rexec/status:rexec_status`

## Run it

`seg` adds libraries only — how to run it is on [its page](https://segments.rs/s/rexec_status).

## See also

- [base64](https://segments.rs/s/base64) — Base64url and PEM decoding
- [hashes](https://segments.rs/s/hashes) — SHA-1, SHA-2 and SHA-3 by name, with HMAC
- [mldsa](https://segments.rs/s/mldsa) — ML-DSA signatures (FIPS 204)
- [pbkdf](https://segments.rs/s/pbkdf) — PBKDF2 and PKCS#12 password keys
- [grpc](https://segments.rs/s/grpc) — gRPC over HTTP/2 for servers
- [http_date](https://segments.rs/s/http_date) — HTTP dates (IMF-fixdate)
- [hpack](https://segments.rs/s/hpack) — HTTP/2 header compression (RFC 7541)
- [http2_server](https://segments.rs/s/http2_server) — an HTTP/2 server (RFC 9113)
- [protobuf](https://segments.rs/s/protobuf) — the Protocol Buffers wire format
- [history](https://segments.rs/s/history) — what services did in 31 days, in a file that never grows
- [settings](https://segments.rs/s/settings) — the settings that rexecd gives a program, without a heap
- [tls_clients](https://segments.rs/s/tls_clients) — which clients a mutual-TLS server lets in
- [tls_server](https://segments.rs/s/tls_server) — a TLS 1.3 server (RFC 8446)
