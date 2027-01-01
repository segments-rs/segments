<!-- SPDX-FileCopyrightText: 2026 Andrii Co. -->
<!-- SPDX-License-Identifier: PolyForm-Small-Business-1.0.0 -->
<!-- Made by tools/segments/readmes.py from the crate's source. Don't edit here: change the source and run it again. -->

<a href="https://segments.rs"><img src="https://segments.rs/logo.png" align="right" width="72" height="72" alt="segments.rs"></a>

# segnet

`segnet`, the command of the Segments Networking Bundle: it writes the bundle's tour, sets up a real name, and asks the servers of either as a client would.

- `segnet tour FOLDER` writes the tour: one machine as the server of example.test, with its DNS, its web site and its mail, all on 127.0.0.1 and on ports above 1024, under `rexecd`. Its keys are known to everybody. - `segnet init NAME --address A` writes the same for a real name on a real address, for DNS and the web site: the configuration, a zone, a first page, and a key for the zone that it makes from the system's random bytes.

- Package: <https://segments.rs/s/segnet>
- Targets: `//cli/segnet:segnet`

## Run it

`seg` adds libraries only — how to run it is on [its page](https://segments.rs/s/segnet).

## See also

- [args](https://segments.rs/s/args) — command-line argument parsing
- [files](https://segments.rs/s/files) — whole-file input and output for programs
- [zonetool](https://segments.rs/s/zonetool) — shared DNS zone checking
- [grpc_client](https://segments.rs/s/grpc_client) — unary gRPC calls for clients
- [http_date](https://segments.rs/s/http_date) — HTTP dates (IMF-fixdate)
- [http_reader](https://segments.rs/s/http_reader) — HTTP/1.1 responses of any length (RFC 9112)
- [hpack](https://segments.rs/s/hpack) — HTTP/2 header compression (RFC 7541)
- [http3](https://segments.rs/s/http3) — an HTTP/3 server (RFC 9114)
- [imap](https://segments.rs/s/imap) — IMAP4rev1 messages (RFC 3501)
- [pop3](https://segments.rs/s/pop3) — POP3 messages (RFC 1939)
- [smtp](https://segments.rs/s/smtp) — SMTP and ESMTP messages (RFC 5321)
- [store](https://segments.rs/s/store) — Maildir paths, the users file and the queue
- [dnschain](https://segments.rs/s/dnschain) — the DNSSEC chain of trust from the root to an answer
- [dnsclient](https://segments.rs/s/dnsclient) — DNS queries over UDP and TCP
- [dnssec](https://segments.rs/s/dnssec) — DNSSEC signatures and denial proofs
- [dnssign](https://segments.rs/s/dnssign) — DNSSEC signing, with every algorithm still allowed
- [dnswire](https://segments.rs/s/dnswire) — DNS messages, parsed and printed
- [zone](https://segments.rs/s/zone) — a DNS zone file reader
- [zonecopy](https://segments.rs/s/zonecopy) — what a secondary DNS server decides about its copy of a zone
- [zonesign](https://segments.rs/s/zonesign) — DNSSEC zone signing, NSEC and NSEC3
- [protobuf](https://segments.rs/s/protobuf) — the Protocol Buffers wire format
- [protobuf_text](https://segments.rs/s/protobuf_text) — the Protocol Buffers text format, read, written and edited
- [quic_client](https://segments.rs/s/quic_client) — a QUIC client connection (RFC 9000)
- [quic_packet](https://segments.rs/s/quic_packet) — QUIC packets (RFC 9000, RFC 9001)
- [tls_client](https://segments.rs/s/tls_client) — a TLS 1.3 client (RFC 8446)
- [tls_vouch](https://segments.rs/s/tls_vouch) — lets the trust bundle judge the server of a TLS connection
- [bundle](https://segments.rs/s/bundle) — which authorities to trust, for what, and which are blocked
- [carried](https://segments.rs/s/carried) — the trust bundle itself, for programs to carry
