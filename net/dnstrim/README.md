<!-- SPDX-FileCopyrightText: 2026 Andrii Co. -->
<!-- SPDX-License-Identifier: PolyForm-Small-Business-1.0.0 -->
<!-- Made by tools/segments/readmes.py from the crate's source. Don't edit here: change the source and run it again. -->

<a href="https://segments.rs"><img src="https://segments.rs/logo.png" align="right" width="72" height="72" alt="segments.rs"></a>

# dnstrim

What a resolver may take from an answer.

A server can put any record into any message, so `trim` keeps only those that this server may tell of, and that have to do with the question (RFC 2181 section 5.4.1, RFC 5452 section 6).

- Package: <https://segments.rs/s/dnstrim>
- Specs: [RFC 1035](https://qed.re/rfc/1035/), [RFC 2308](https://qed.re/rfc/2308/), [RFC 4034](https://qed.re/rfc/4034/), [RFC 2181](https://qed.re/rfc/#2181), [RFC 5452](https://qed.re/rfc/#5452)
- Targets: `//net/dnstrim:dnstrim`

## Use it

With [seg](https://segments.rs/learn/seg.md) (it comes with the [installer](https://segments.rs/install)), in your project's folder, where `MODULE.bazel` is:

```sh
seg add dnstrim
```

## See also

- [dnssec](https://segments.rs/s/dnssec) — DNSSEC signatures and denial proofs
- [dnswire](https://segments.rs/s/dnswire) — DNS messages, parsed and printed
- [answer](https://segments.rs/s/answer) — an authoritative DNS server's answers
- [dnschain](https://segments.rs/s/dnschain) — the DNSSEC chain of trust from the root to an answer
- [print_find](https://segments.rs/s/print_find) — finding network printers, mDNS and DNS-SD (RFC 6762, 6763)
- [zone](https://segments.rs/s/zone) — a DNS zone file reader
- [dnscache](https://segments.rs/s/dnscache) — what a DNS resolver remembers, in a table that can't grow
- [dnssign](https://segments.rs/s/dnssign) — DNSSEC signing, with every algorithm still allowed
- [zonesign](https://segments.rs/s/zonesign) — DNSSEC zone signing, NSEC and NSEC3
- [dns](https://segments.rs/s/dns) — a DNS stub resolver's messages
- [dnssites](https://segments.rs/s/dnssites) — which site a DNS server sends a client to
- [dnswalk](https://segments.rs/s/dnswalk) — a DNS resolver's way from the root to an answer
