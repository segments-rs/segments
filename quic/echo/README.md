<!-- SPDX-FileCopyrightText: 2026 Andrii Co. -->
<!-- SPDX-License-Identifier: PolyForm-Small-Business-1.0.0 -->
<!-- Made by tools/segments/readmes.py from the crate's source. Don't edit here: change the source and run it again. -->

<a href="https://segments.rs"><img src="https://segments.rs/logo.png" align="right" width="72" height="72" alt="segments.rs"></a>

# rattle_quic_echo

A QUIC echo server: one long-running process on one UDP socket, with QUIC versions 1 and 2 and TLS 1.3 (`//quic/server`) written in Rattle and no foreign code.

It echoes every bidirectional stream a client opens and every DATAGRAM frame, under ALPN `rattle-echo`. systemd binds the socket (`ListenDatagram=`, `Accept=no`) and passes it as fd 0 (`StandardInput=socket`), and the private key and certificate chain as open files from fd 3 on (`OpenFile=`). A datagram that names no connection goes to `quic_server::screen`, which keeps nothing: Version Negotiation for another version, a Retry when more than half the table is in use, an admission, or nothing; a reply is never longer than the datagram it answers.

- Package: <https://segments.rs/s/rattle_quic_echo>
- Specs: [RFC 9221](https://qed.re/rfc/#9221)
- Targets: `//quic/echo:rattle_quic_echo`

## Run it

`seg` adds libraries only — how to run it is on [its page](https://segments.rs/s/rattle_quic_echo).

## See also

- [p256](https://segments.rs/s/p256) — P-256 ECDSA signing and ECDH
- [quic_recovery](https://segments.rs/s/quic_recovery) — QUIC loss recovery (RFC 9002)
- [quic_server](https://segments.rs/s/quic_server) — a QUIC server connection (RFC 9000)
- [quic_pair](https://segments.rs/s/quic_pair) — a QUIC client and server test
- [rattle_dtls_echo](https://segments.rs/s/rattle_dtls_echo) — a DTLS 1.3 echo server
- [dstudemo](https://segments.rs/s/dstudemo) — Ukraine's signatures and encryption, shown
- [rattle_web_h3](https://segments.rs/s/rattle_web_h3) — an HTTP/3 web server
- [acme_probe](https://segments.rs/s/acme_probe) — an ACME network probe
- [authd](https://segments.rs/s/authd) — an authoritative DNS server
- [http3](https://segments.rs/s/http3) — an HTTP/3 server (RFC 9114)
- [imapd](https://segments.rs/s/imapd) — an IMAP4rev1 server
- [keyholderd](https://segments.rs/s/keyholderd) — signs for TLS servers, which then have no key
