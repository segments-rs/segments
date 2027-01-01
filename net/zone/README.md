<!-- SPDX-FileCopyrightText: 2026 Andrii Co. -->
<!-- SPDX-License-Identifier: PolyForm-Small-Business-1.0.0 -->
<!-- Made by tools/segments/readmes.py from the crate's source. Don't edit here: change the source and run it again. -->

<a href="https://segments.rs"><img src="https://segments.rs/logo.png" align="right" width="72" height="72" alt="segments.rs"></a>

# zone

Zone files, read as BIND 9.20 reads them (RFC 1035 section 5, RFC 2308's `$TTL`): one record at a time, with no IO and no heap.

A `Reader` takes a file's text, the origin and the zone's class. Each `next` gives a record (its owner, TTL, class, type and data in wire form), a `$INCLUDE` for the caller to open and read with `nested`, or the end. An error names its line and what is wrong.

- Package: <https://segments.rs/s/zone>
- Specs: [RFC 1035](https://qed.re/rfc/1035/), [RFC 2181](https://qed.re/rfc/#2181), [RFC 2308](https://qed.re/rfc/2308/), [RFC 5155](https://qed.re/rfc/5155/), [RFC 952](https://qed.re/rfc/952/), [RFC 973](https://qed.re/rfc/973/), [RFC 1034](https://qed.re/rfc/1034/), [RFC 1123](https://qed.re/rfc/1123/), [RFC 2782](https://qed.re/rfc/#2782), [RFC 2874](https://qed.re/rfc/#2874), [RFC 4034](https://qed.re/rfc/4034/), [RFC 4035](https://qed.re/rfc/4035/), [RFC 4592](https://qed.re/rfc/4592/), [RFC 5936](https://qed.re/rfc/#5936), [RFC 6672](https://qed.re/rfc/6672/), [RFC 8624](https://qed.re/rfc/#8624), [RFC 9276](https://qed.re/rfc/#9276), [RFC 9471](https://qed.re/rfc/#9471)
- Targets: `//net/zone:zone`

## Use it

With [seg](https://segments.rs/learn/seg.md) (it comes with the [installer](https://segments.rs/install)), in your project's folder, where `MODULE.bazel` is:

```sh
seg add zone
```

## See also

- [dnswire](https://segments.rs/s/dnswire) — DNS messages, parsed and printed
- [answer](https://segments.rs/s/answer) — an authoritative DNS server's answers
- [dnschain](https://segments.rs/s/dnschain) — the DNSSEC chain of trust from the root to an answer
- [dnssec](https://segments.rs/s/dnssec) — DNSSEC signatures and denial proofs
- [dnstrim](https://segments.rs/s/dnstrim) — the records of a DNS answer that its server may tell of
- [print_find](https://segments.rs/s/print_find) — finding network printers, mDNS and DNS-SD (RFC 6762, 6763)
- [dnscache](https://segments.rs/s/dnscache) — what a DNS resolver remembers, in a table that can't grow
- [zonesign](https://segments.rs/s/zonesign) — DNSSEC zone signing, NSEC and NSEC3
- [dns](https://segments.rs/s/dns) — a DNS stub resolver's messages
- [dnscheck](https://segments.rs/s/dnscheck) — a DNS zone health checker
- [dnsclient](https://segments.rs/s/dnsclient) — DNS queries over UDP and TCP
- [dnssign](https://segments.rs/s/dnssign) — DNSSEC signing, with every algorithm still allowed
