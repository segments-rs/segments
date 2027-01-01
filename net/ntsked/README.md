<!-- SPDX-FileCopyrightText: 2026 Andrii Co. -->
<!-- SPDX-License-Identifier: PolyForm-Small-Business-1.0.0 -->
<!-- Made by tools/segments/readmes.py from the crate's source. Don't edit here: change the source and run it again. -->

<a href="https://segments.rs"><img src="https://segments.rs/logo.png" align="right" width="72" height="72" alt="segments.rs"></a>

# ntsked

ntsked is the key exchange server of Network Time Security (RFC 8915 section 4): over TLS 1.3 it agrees on two keys with a client, and gives it eight cookies that it can ask `timed` for the time with.

systemd accepts the connection on port 4460 (`Accept=yes`) and passes it as fd 0 and fd 1, and from fd 3 on, as open files (`OpenFile=`), the private key (P-256, in DER), the certificate chain (DER), and the keys that seal cookies, which `ntskeys` makes. A fourth file may say `port 11123` if the time server isn't at port 123. The order doesn't matter: each file shows what it is.

- Package: <https://segments.rs/s/ntsked>
- Specs: [RFC 8915](https://qed.re/rfc/#8915)
- Targets: `//net/ntsked:ntsked`

## Run it

`seg` adds libraries only — how to run it is on [its page](https://segments.rs/s/ntsked).

## See also

- [byte_search](https://segments.rs/s/byte_search) — finds bytes in other bytes
- [p256](https://segments.rs/s/p256) — P-256 ECDSA signing and ECDH
- [nts](https://segments.rs/s/nts) — Network Time Security's messages (RFC 8915)
- [tls_server](https://segments.rs/s/tls_server) — a TLS 1.3 server (RFC 8446)
- [ntpclient](https://segments.rs/s/ntpclient) — the time from servers, with Network Time Security
- [timed](https://segments.rs/s/timed) — an NTP server with Network Time Security
- [netprobed](https://segments.rs/s/netprobed) — ping, traceroute and more over gRPC, for clients with a certificate
- [ntp](https://segments.rs/s/ntp) — NTP packets, offsets and which clocks agree (RFC 5905)
- [ntskeys](https://segments.rs/s/ntskeys) — new keys for a time server's cookies
- [rattle_web_tls](https://segments.rs/s/rattle_web_tls) — an HTTPS web server
- [iptfsd](https://segments.rs/s/iptfsd) — a tunnel that hides how much goes through it, and when
- [ntpcheck](https://segments.rs/s/ntpcheck) — checks a clock against secure time servers
