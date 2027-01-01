<!-- SPDX-FileCopyrightText: 2026 Andrii Co. -->
<!-- SPDX-License-Identifier: PolyForm-Small-Business-1.0.0 -->
<!-- Made by tools/segments/readmes.py from the crate's source. Don't edit here: change the source and run it again. -->

<a href="https://segments.rs"><img src="https://segments.rs/logo.png" align="right" width="72" height="72" alt="segments.rs"></a>

# rattle_dtls_echo

A DTLS 1.3 echo server: one long-running process on one UDP socket, with DTLS 1.3 (`//dtls/server`) written in Rattle and no foreign code.

systemd binds the socket (`ListenDatagram=`, `Accept=no`) and passes it as fd 0 (`StandardInput=socket`), and the private key and certificate chain as open files from fd 3 on (`OpenFile=`). A datagram from an address with no connection goes to `dtls_server::screen`, which keeps nothing: a ClientHello without a valid cookie gets a HelloRetryRequest with one, sent only if it is at most three times the datagram that asked for it (the anti-amplification limit of RFC 9147 section 5.1); one with a valid cookie gets a connection. Application data comes back as it came, one record for each.

- Package: <https://segments.rs/s/rattle_dtls_echo>
- Specs: [RFC 7252](https://qed.re/rfc/#7252), [RFC 9146](https://qed.re/rfc/#9146), [RFC 9147](https://qed.re/rfc/#9147)
- Targets: `//dtls/echo:rattle_dtls_echo`

## Run it

`seg` adds libraries only — how to run it is on [its page](https://segments.rs/s/rattle_dtls_echo).

## See also

- [coap](https://segments.rs/s/coap) — CoAP messages (RFC 7252)
- [p256](https://segments.rs/s/p256) — P-256 ECDSA signing and ECDH
- [dtls_server](https://segments.rs/s/dtls_server) — a DTLS 1.3 server (RFC 9147)
- [dtls_pair](https://segments.rs/s/dtls_pair) — a DTLS 1.3 client and server test
- [rattle_quic_echo](https://segments.rs/s/rattle_quic_echo) — a QUIC echo server
- [dstudemo](https://segments.rs/s/dstudemo) — Ukraine's signatures and encryption, shown
- [acme_probe](https://segments.rs/s/acme_probe) — an ACME network probe
- [authd](https://segments.rs/s/authd) — an authoritative DNS server
- [dtls_client](https://segments.rs/s/dtls_client) — a DTLS 1.3 client (RFC 9147)
- [dtls_handshake](https://segments.rs/s/dtls_handshake) — DTLS 1.3 handshake transport
- [dtls_identity](https://segments.rs/s/dtls_identity) — DTLS 1.3 peer authentication
- [dtls_record](https://segments.rs/s/dtls_record) — the DTLS 1.3 record layer
