<!-- SPDX-FileCopyrightText: 2026 Andrii Co. -->
<!-- SPDX-License-Identifier: PolyForm-Small-Business-1.0.0 -->
<!-- Made by tools/segments/readmes.py from the crate's source. Don't edit here: change the source and run it again. -->

<a href="https://segments.rs"><img src="https://segments.rs/logo.png" align="right" width="72" height="72" alt="segments.rs"></a>

# dnswire

DNS messages for tools that show them to people: a query of any type and class, with EDNS (RFC 6891); the header, questions and records of an answer, in every section; and their text, laid out as BIND's dig lays it out, so `dig` built on this reads the same.

Every read of a message goes through `get`, names are followed at most 128 pointers deep and each pointer must go backwards, so no message, however made, can index out of bounds, overflow or loop. A record that a known type can't be read from is written in the generic form of RFC 3597 (`\# 4 0A000001`) instead.

- Package: <https://segments.rs/s/dnswire>
- Specs: [RFC 1035](https://qed.re/rfc/1035/), [RFC 1876](https://qed.re/rfc/#1876), [RFC 3597](https://qed.re/rfc/3597/), [RFC 4034](https://qed.re/rfc/4034/), [RFC 4343](https://qed.re/rfc/4343/), [RFC 4398](https://qed.re/rfc/#4398), [RFC 6840](https://qed.re/rfc/6840/), [RFC 8777](https://qed.re/rfc/#8777), [RFC 8945](https://qed.re/rfc/8945/), [RFC 9460](https://qed.re/rfc/9460/), [RFC 9758](https://qed.re/rfc/#9758), [RFC 1123](https://qed.re/rfc/1123/), [RFC 1982](https://qed.re/rfc/1982/), [RFC 1995](https://qed.re/rfc/#1995), [RFC 2535](https://qed.re/rfc/#2535), [RFC 2874](https://qed.re/rfc/#2874), [RFC 3123](https://qed.re/rfc/#3123), [RFC 3403](https://qed.re/rfc/#3403), [RFC 4025](https://qed.re/rfc/#4025), [RFC 4291](https://qed.re/rfc/#4291), [RFC 4648](https://qed.re/rfc/#4648), [RFC 5936](https://qed.re/rfc/#5936), [RFC 5952](https://qed.re/rfc/#5952), [RFC 6742](https://qed.re/rfc/#6742), [RFC 6891](https://qed.re/rfc/6891/), [RFC 7043](https://qed.re/rfc/#7043), [RFC 7477](https://qed.re/rfc/#7477), [RFC 7553](https://qed.re/rfc/#7553), [RFC 8005](https://qed.re/rfc/#8005), [RFC 8659](https://qed.re/rfc/#8659), [RFC 8914](https://qed.re/rfc/#8914), [RFC 8976](https://qed.re/rfc/#8976), [RFC 9461](https://qed.re/rfc/#9461), [RFC 9859](https://qed.re/rfc/#9859), [RFC 9953](https://qed.re/rfc/#9953), [RFC 10088](https://qed.re/rfc/#10088)
- Targets: `//net/dnswire:dnswire`

## Use it

With [seg](https://segments.rs/learn/seg.md) (it comes with the [installer](https://segments.rs/install)), in your project's folder, where `MODULE.bazel` is:

```sh
seg add dnswire
```

## See also

- [answer](https://segments.rs/s/answer) — an authoritative DNS server's answers
- [dnschain](https://segments.rs/s/dnschain) — the DNSSEC chain of trust from the root to an answer
- [dnssec](https://segments.rs/s/dnssec) — DNSSEC signatures and denial proofs
- [dnstrim](https://segments.rs/s/dnstrim) — the records of a DNS answer that its server may tell of
- [print_find](https://segments.rs/s/print_find) — finding network printers, mDNS and DNS-SD (RFC 6762, 6763)
- [zone](https://segments.rs/s/zone) — a DNS zone file reader
- [dnssign](https://segments.rs/s/dnssign) — DNSSEC signing, with every algorithm still allowed
- [zonesign](https://segments.rs/s/zonesign) — DNSSEC zone signing, NSEC and NSEC3
- [tsig](https://segments.rs/s/tsig) — signed DNS messages (RFC 8945)
- [svcb](https://segments.rs/s/svcb) — SVCB and HTTPS records for a client: where to connect
- [dns](https://segments.rs/s/dns) — a DNS stub resolver's messages
- [dnsclient](https://segments.rs/s/dnsclient) — DNS queries over UDP and TCP
