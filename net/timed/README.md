<!-- SPDX-FileCopyrightText: 2026 Andrii Co. -->
<!-- SPDX-License-Identifier: PolyForm-Small-Business-1.0.0 -->
<!-- Made by tools/segments/readmes.py from the crate's source. Don't edit here: change the source and run it again. -->

<a href="https://segments.rs"><img src="https://segments.rs/logo.png" align="right" width="72" height="72" alt="segments.rs"></a>

# timed

timed answers the question for the time: a server for NTP version 4 (RFC 5905) with Network Time Security (RFC 8915), one long-running process on one UDP socket.

It serves this machine's clock, which something else has to keep right, such as chrony: `timed` only reads it. If the kernel says that the clock isn't synchronized, the answers say so too. Otherwise they carry the largest error that the kernel gives, so a client's bounds hold.

- Package: <https://segments.rs/s/timed>
- Specs: [RFC 5905](https://qed.re/rfc/#5905), [RFC 8915](https://qed.re/rfc/#8915)
- Targets: `//net/timed:timed`

## Run it

`seg` adds libraries only — how to run it is on [its page](https://segments.rs/s/timed).

## See also

- [ntp](https://segments.rs/s/ntp) — NTP packets, offsets and which clocks agree (RFC 5905)
- [nts](https://segments.rs/s/nts) — Network Time Security's messages (RFC 8915)
- [settings](https://segments.rs/s/settings) — the settings that rexecd gives a program, without a heap
- [ntpclient](https://segments.rs/s/ntpclient) — the time from servers, with Network Time Security
- [netprobed](https://segments.rs/s/netprobed) — ping, traceroute and more over gRPC, for clients with a certificate
- [ntsked](https://segments.rs/s/ntsked) — a key exchange server for Network Time Security
- [rattle_web_tls](https://segments.rs/s/rattle_web_tls) — an HTTPS web server
- [ntpcheck](https://segments.rs/s/ntpcheck) — checks a clock against secure time servers
- [rattle_web](https://segments.rs/s/rattle_web) — a threaded static file server
- [rattle_web_conn](https://segments.rs/s/rattle_web_conn) — a static HTTP server
- [rexec_status](https://segments.rs/s/rexec_status) — shows a machine's services, in a browser and over gRPC
- [iptfsd](https://segments.rs/s/iptfsd) — a tunnel that hides how much goes through it, and when
