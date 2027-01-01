<!-- SPDX-FileCopyrightText: 2026 Andrii Co. -->
<!-- SPDX-License-Identifier: PolyForm-Small-Business-1.0.0 -->
<!-- Made by tools/segments/readmes.py from the crate's source. Don't edit here: change the source and run it again. -->

<a href="https://segments.rs"><img src="https://segments.rs/logo.png" align="right" width="72" height="72" alt="segments.rs"></a>

# dnswalk

How a resolver gets from the servers that it knows to an answer (RFC 1034 section 5.3.3): which zone's servers to ask, and what to do with a response.

`Walk` is one question on its way, and `Walk::take` is the RFC's step 4, with its letters: - (a) the response has the answer, or says that there is none; - (b) it refers to the servers of a zone that is closer to the name: ask those; - (c) the name is an alias: start again with the other name; - (d) the response is of no use: ask another server.

- Package: <https://segments.rs/s/dnswalk>
- Specs: [RFC 1034](https://qed.re/rfc/1034/)
- Targets: `//net/dnswalk:dnswalk`

## Use it

With [seg](https://segments.rs/learn/seg.md) (it comes with the [installer](https://segments.rs/install)), in your project's folder, where `MODULE.bazel` is:

```sh
seg add dnswalk
```

## See also

- [dnssec](https://segments.rs/s/dnssec) — DNSSEC signatures and denial proofs
- [dnstrim](https://segments.rs/s/dnstrim) — the records of a DNS answer that its server may tell of
- [dnswire](https://segments.rs/s/dnswire) — DNS messages, parsed and printed
- [answer](https://segments.rs/s/answer) — an authoritative DNS server's answers
- [host_table](https://segments.rs/s/host_table) — Internet host tables, HOSTS.TXT (RFC 952)
- [zone_rules](https://segments.rs/s/zone_rules) — whether both sides of a DNS delegation agree, and other rules for a zone
- [dnscache](https://segments.rs/s/dnscache) — what a DNS resolver remembers, in a table that can't grow
- [dnschain](https://segments.rs/s/dnschain) — the DNSSEC chain of trust from the root to an answer
- [dnscheck](https://segments.rs/s/dnscheck) — a DNS zone health checker
- [dns](https://segments.rs/s/dns) — a DNS stub resolver's messages
- [tsig](https://segments.rs/s/tsig) — signed DNS messages (RFC 8945)
- [zone](https://segments.rs/s/zone) — a DNS zone file reader
