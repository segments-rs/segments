<!-- SPDX-FileCopyrightText: 2026 Andrii Co. -->
<!-- SPDX-License-Identifier: PolyForm-Small-Business-1.0.0 -->
<!-- Made by tools/segments/readmes.py from the crate's source. Don't edit here: change the source and run it again. -->

<a href="https://segments.rs"><img src="https://segments.rs/logo.png" align="right" width="72" height="72" alt="segments.rs"></a>

# acme_probe

A probe of the ACME program's network path, all in Rattle: read the resolver from /etc/resolv.conf, look up the ACME server's address over UDP, connect over TCP, speak TLS 1.3 (`//tls/client`, the chain checked to a pinned GTS root), GET the ACME directory, and print its body.

`main` carries a whole-program allowlist (`specs.allowed`): it may not panic, spawn, map pages, or make a call the list leaves out.

- Package: <https://segments.rs/s/acme_probe>
- Targets: `//acme/probe:acme_probe`

## Run it

`seg` adds libraries only — how to run it is on [its page](https://segments.rs/s/acme_probe).

## See also

- [http_client](https://segments.rs/s/http_client) — an HTTP/1.1 client (RFC 9112)
- [dns](https://segments.rs/s/dns) — a DNS stub resolver's messages
- [tls_client](https://segments.rs/s/tls_client) — a TLS 1.3 client (RFC 8446)
- [acme_protocol](https://segments.rs/s/acme_protocol) — ACME messages (RFC 8555)
- [dnscheck](https://segments.rs/s/dnscheck) — a DNS zone health checker
- [trustlists](https://segments.rs/s/trustlists) — checks countries' official lists and keeps the newest good ones
- [asn1dump](https://segments.rs/s/asn1dump) — an ASN.1 viewer for certificates, signatures and keys
- [authd](https://segments.rs/s/authd) — an authoritative DNS server
- [certinfo](https://segments.rs/s/certinfo) — a viewer and checker for certificates and time stamps
- [checksig](https://segments.rs/s/checksig) — a checker of RSA, ECDSA and EdDSA signatures
- [checkzone](https://segments.rs/s/checkzone) — a DNS zone checker like named-checkzone
- [envelope](https://segments.rs/s/envelope) — encrypts files for the owners of certificates, and opens them
