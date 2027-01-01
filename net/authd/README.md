<!-- SPDX-FileCopyrightText: 2026 Andrii Co. -->
<!-- SPDX-License-Identifier: PolyForm-Small-Business-1.0.0 -->
<!-- Made by tools/segments/readmes.py from the crate's source. Don't edit here: change the source and run it again. -->

<a href="https://segments.rs"><img src="https://segments.rs/logo.png" align="right" width="72" height="72" alt="segments.rs"></a>

# authd

`authd`, an authoritative DNS server: `authd example.org=/srv/zones/example.org ...`.

It answers from zone files, over UDP and TCP, sends zones to the secondaries that may have them (AXFR), and tells them when it starts (NOTIFY). `//net/answer` decides what is answered. With `--secondary` it serves copies of another server's zones, which `//net/zonefetch` keeps.

- Package: <https://segments.rs/s/authd>
- Specs: [RFC 1034](https://qed.re/rfc/1034/), [RFC 1996](https://qed.re/rfc/#1996), [RFC 4035](https://qed.re/rfc/4035/), [RFC 7766](https://qed.re/rfc/#7766), [RFC 7871](https://qed.re/rfc/#7871), [RFC 7873](https://qed.re/rfc/#7873), [RFC 8914](https://qed.re/rfc/#8914), [RFC 9824](https://qed.re/rfc/#9824)
- Targets: `//net/authd:authd`

## Run it

`seg` adds libraries only — how to run it is on [its page](https://segments.rs/s/authd).

## See also

- [rate_limit](https://segments.rs/s/rate_limit) — a burst of calls, then one for each interval
- [args](https://segments.rs/s/args) — command-line argument parsing
- [zonetool](https://segments.rs/s/zonetool) — shared DNS zone checking
- [answer](https://segments.rs/s/answer) — an authoritative DNS server's answers
- [dnssec](https://segments.rs/s/dnssec) — DNSSEC signatures and denial proofs
- [dnssites](https://segments.rs/s/dnssites) — which site a DNS server sends a client to
- [dnswire](https://segments.rs/s/dnswire) — DNS messages, parsed and printed
- [edns](https://segments.rs/s/edns) — the options of DNS messages: cookies, NSID, client subnet, extended errors
- [tsig](https://segments.rs/s/tsig) — signed DNS messages (RFC 8945)
- [zone](https://segments.rs/s/zone) — a DNS zone file reader
- [zonecopy](https://segments.rs/s/zonecopy) — what a secondary DNS server decides about its copy of a zone
- [settings](https://segments.rs/s/settings) — the settings that rexecd gives a program, without a heap
