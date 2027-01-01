<!-- SPDX-FileCopyrightText: 2026 Andrii Co. -->
<!-- SPDX-License-Identifier: PolyForm-Small-Business-1.0.0 -->
<!-- Made by tools/segments/readmes.py from the crate's source. Don't edit here: change the source and run it again. -->

<a href="https://segments.rs"><img src="https://segments.rs/logo.png" align="right" width="72" height="72" alt="segments.rs"></a>

# answer

What an authoritative server answers.

`ask::read` takes a query apart, `look::look` says which records of the zone answer it, as a `Plan` that names them by their places, and `write` makes the message. No IO and no heap: the zone is loaded and finished before, and has had its `index` made. - **The lookup** is RFC 1034 section 4.3.2's, with RFC 4592's wildcards, RFC 6672's DNAME, and RFC 8482's one set for ANY.

- Package: <https://segments.rs/s/answer>
- Specs: [RFC 1034](https://qed.re/rfc/1034/), [RFC 1035](https://qed.re/rfc/1035/), [RFC 1995](https://qed.re/rfc/#1995), [RFC 1996](https://qed.re/rfc/#1996), [RFC 2308](https://qed.re/rfc/2308/), [RFC 4035](https://qed.re/rfc/4035/), [RFC 4592](https://qed.re/rfc/4592/), [RFC 6672](https://qed.re/rfc/6672/), [RFC 6891](https://qed.re/rfc/6891/), [RFC 8482](https://qed.re/rfc/#8482), [RFC 1982](https://qed.re/rfc/1982/), [RFC 3597](https://qed.re/rfc/3597/), [RFC 5155](https://qed.re/rfc/5155/), [RFC 5936](https://qed.re/rfc/#5936), [RFC 7873](https://qed.re/rfc/#7873), [RFC 9471](https://qed.re/rfc/#9471), [RFC 9824](https://qed.re/rfc/#9824)
- Targets: `//net/answer:answer`

## Use it

With [seg](https://segments.rs/learn/seg.md) (it comes with the [installer](https://segments.rs/install)), in your project's folder, where `MODULE.bazel` is:

```sh
seg add answer
```

## See also

- [dnssec](https://segments.rs/s/dnssec) — DNSSEC signatures and denial proofs
- [dnswire](https://segments.rs/s/dnswire) — DNS messages, parsed and printed
- [zone](https://segments.rs/s/zone) — a DNS zone file reader
- [dnswalk](https://segments.rs/s/dnswalk) — a DNS resolver's way from the root to an answer
- [host_table](https://segments.rs/s/host_table) — Internet host tables, HOSTS.TXT (RFC 952)
- [dnschain](https://segments.rs/s/dnschain) — the DNSSEC chain of trust from the root to an answer
- [dnstrim](https://segments.rs/s/dnstrim) — the records of a DNS answer that its server may tell of
- [print_find](https://segments.rs/s/print_find) — finding network printers, mDNS and DNS-SD (RFC 6762, 6763)
- [dnscache](https://segments.rs/s/dnscache) — what a DNS resolver remembers, in a table that can't grow
- [zone_rules](https://segments.rs/s/zone_rules) — whether both sides of a DNS delegation agree, and other rules for a zone
- [edns](https://segments.rs/s/edns) — the options of DNS messages: cookies, NSID, client subnet, extended errors
- [dnssites](https://segments.rs/s/dnssites) — which site a DNS server sends a client to
