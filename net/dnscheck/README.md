<!-- SPDX-FileCopyrightText: 2026 Andrii Co. -->
<!-- SPDX-License-Identifier: PolyForm-Small-Business-1.0.0 -->
<!-- Made by tools/segments/readmes.py from the crate's source. Don't edit here: change the source and run it again. -->

<a href="https://segments.rs"><img src="https://segments.rs/logo.png" align="right" width="72" height="72" alt="segments.rs"></a>

# dnscheck

`dnscheck ZONE` says whether a zone is healthy as the world sees it: its delegation, each of its name servers over UDP and TCP, and its DNSSEC chain from the root, verified by `//net/dnssec`.

It asks the servers themselves, from the root down. The system's resolver, or the one given with `-s`, only tells it the addresses of name servers that have no glue. One line is written for each finding, with the RFC that it goes by.

- Package: <https://segments.rs/s/dnscheck>
- Specs: [RFC 2182](https://qed.re/rfc/#2182), [RFC 1034](https://qed.re/rfc/1034/), [RFC 2181](https://qed.re/rfc/#2181), [RFC 4034](https://qed.re/rfc/4034/), [RFC 4035](https://qed.re/rfc/4035/), [RFC 6781](https://qed.re/rfc/#6781), [RFC 6891](https://qed.re/rfc/6891/), [RFC 7766](https://qed.re/rfc/#7766), [RFC 9276](https://qed.re/rfc/#9276), [RFC 9499](https://qed.re/rfc/#9499), [RFC 9904](https://qed.re/rfc/#9904), [RFC 9905](https://qed.re/rfc/#9905), [RFC 9906](https://qed.re/rfc/#9906)
- Targets: `//net/dnscheck:dnscheck`

## Run it

`seg` adds libraries only — how to run it is on [its page](https://segments.rs/s/dnscheck).

## See also

- [args](https://segments.rs/s/args) — command-line argument parsing
- [dnschain](https://segments.rs/s/dnschain) — the DNSSEC chain of trust from the root to an answer
- [dnsclient](https://segments.rs/s/dnsclient) — DNS queries over UDP and TCP
- [dnssec](https://segments.rs/s/dnssec) — DNSSEC signatures and denial proofs
- [dnswire](https://segments.rs/s/dnswire) — DNS messages, parsed and printed
- [signzone](https://segments.rs/s/signzone) — a DNSSEC zone signer
- [authd](https://segments.rs/s/authd) — an authoritative DNS server
- [checkzone](https://segments.rs/s/checkzone) — a DNS zone checker like named-checkzone
- [dnswalk](https://segments.rs/s/dnswalk) — a DNS resolver's way from the root to an answer
- [host_table](https://segments.rs/s/host_table) — Internet host tables, HOSTS.TXT (RFC 952)
- [ntpcheck](https://segments.rs/s/ntpcheck) — checks a clock against secure time servers
- [sitewatch](https://segments.rs/s/sitewatch) — says which sites of a service are up
