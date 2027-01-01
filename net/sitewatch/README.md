<!-- SPDX-FileCopyrightText: 2026 Andrii Co. -->
<!-- SPDX-License-Identifier: PolyForm-Small-Business-1.0.0 -->
<!-- Made by tools/segments/readmes.py from the crate's source. Don't edit here: change the source and run it again. -->

<a href="https://segments.rs"><img src="https://segments.rs/logo.png" align="right" width="72" height="72" alt="segments.rs"></a>

# sitewatch

`sitewatch` checks a service at each of its sites, and keeps a small note on which of them are up.

`authd --health` reads the note, and sends clients to the sites that are. - **A check** is an HTTPS request to a site's own address, for the service's name: the certificate has to be right, the status 200, and the body has to have a text. See `ask`.

- Package: <https://segments.rs/s/sitewatch>
- Targets: `//net/sitewatch:sitewatch`

## Run it

`seg` adds libraries only — how to run it is on [its page](https://segments.rs/s/sitewatch).

## See also

- [args](https://segments.rs/s/args) — command-line argument parsing
- [keep](https://segments.rs/s/keep) — puts a new file in an old one's place in one step
- [zonetool](https://segments.rs/s/zonetool) — shared DNS zone checking
- [pem](https://segments.rs/s/pem) — PEM reading and writing (RFC 7468)
- [http_reader](https://segments.rs/s/http_reader) — HTTP/1.1 responses of any length (RFC 9112)
- [dnsclient](https://segments.rs/s/dnsclient) — DNS queries over UDP and TCP
- [dnssites](https://segments.rs/s/dnssites) — which site a DNS server sends a client to
- [tls_client](https://segments.rs/s/tls_client) — a TLS 1.3 client (RFC 8446)
- [dnscheck](https://segments.rs/s/dnscheck) — a DNS zone health checker
- [checkzone](https://segments.rs/s/checkzone) — a DNS zone checker like named-checkzone
- [ntpcheck](https://segments.rs/s/ntpcheck) — checks a clock against secure time servers
- [zonecopy](https://segments.rs/s/zonecopy) — what a secondary DNS server decides about its copy of a zone
