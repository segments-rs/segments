<!-- SPDX-FileCopyrightText: 2026 Andrii Co. -->
<!-- SPDX-License-Identifier: PolyForm-Small-Business-1.0.0 -->
<!-- Made by tools/segments/readmes.py from the crate's source. Don't edit here: change the source and run it again. -->

<a href="https://segments.rs"><img src="https://segments.rs/logo.png" align="right" width="72" height="72" alt="segments.rs"></a>

# dnsclient

The IO that dig and nslookup share: UDP and TCP exchanges with a DNS server, reported as BIND reports them; the system's resolver from /etc/resolv.conf; a server's name looked up; the clocks; and writing out.

Each function that does IO keeps within `specs.allowed`: reading /etc/resolv.conf, sockets, their timeouts, reading and writing, and the clocks. A program's own allowlist has to include those.

- Package: <https://segments.rs/s/dnsclient>
- Specs: [RFC 1035](https://qed.re/rfc/1035/), [RFC 7766](https://qed.re/rfc/#7766)
- Targets: `//net/dnsclient:dnsclient`

## Use it

With [seg](https://segments.rs/learn/seg.md) (it comes with the [installer](https://segments.rs/install)), in your project's folder, where `MODULE.bazel` is:

```sh
seg add dnsclient
```

## See also

- [args](https://segments.rs/s/args) — command-line argument parsing
- [dnswire](https://segments.rs/s/dnswire) — DNS messages, parsed and printed
- [answer](https://segments.rs/s/answer) — an authoritative DNS server's answers
- [dns](https://segments.rs/s/dns) — a DNS stub resolver's messages
- [dnssites](https://segments.rs/s/dnssites) — which site a DNS server sends a client to
- [svcb](https://segments.rs/s/svcb) — SVCB and HTTPS records for a client: where to connect
- [zone](https://segments.rs/s/zone) — a DNS zone file reader
- [zonefetch](https://segments.rs/s/zonefetch) — keeps a secondary DNS server's zones up to date
- [dnscache](https://segments.rs/s/dnscache) — what a DNS resolver remembers, in a table that can't grow
- [dnscheck](https://segments.rs/s/dnscheck) — a DNS zone health checker
- [dnsproved](https://segments.rs/s/dnsproved) — DNS lookups that only believe what DNSSEC proves
- [dnssign](https://segments.rs/s/dnssign) — DNSSEC signing, with every algorithm still allowed
