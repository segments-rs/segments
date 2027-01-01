<!-- SPDX-FileCopyrightText: 2026 Andrii Co. -->
<!-- SPDX-License-Identifier: PolyForm-Small-Business-1.0.0 -->
<!-- Made by tools/segments/readmes.py from the crate's source. Don't edit here: change the source and run it again. -->

<a href="https://segments.rs"><img src="https://segments.rs/logo.png" align="right" width="72" height="72" alt="segments.rs"></a>

# dnschain

The DNSSEC chain of trust (RFC 4035 section 5): from the anchors down to a zone, and what an answer of that zone is worth.

It asks nobody: `Chain` says which DS or DNSKEY set it needs next, and takes the message that has it. A signature that can't be checked never makes a zone count as unsigned, since anybody can put such a one in. Only the zone above can say so, by signed records: that there is no DS, or that all are of algorithms that nobody here knows.

- Package: <https://segments.rs/s/dnschain>
- Specs: [RFC 1035](https://qed.re/rfc/1035/), [RFC 4033](https://qed.re/rfc/#4033), [RFC 4035](https://qed.re/rfc/4035/), [RFC 5155](https://qed.re/rfc/5155/), [RFC 6672](https://qed.re/rfc/6672/), [RFC 6840](https://qed.re/rfc/6840/)
- Targets: `//net/dnschain:dnschain`

## Use it

With [seg](https://segments.rs/learn/seg.md) (it comes with the [installer](https://segments.rs/install)), in your project's folder, where `MODULE.bazel` is:

```sh
seg add dnschain
```

## See also

- [dnssec](https://segments.rs/s/dnssec) — DNSSEC signatures and denial proofs
- [dnswire](https://segments.rs/s/dnswire) — DNS messages, parsed and printed
- [answer](https://segments.rs/s/answer) — an authoritative DNS server's answers
- [dnstrim](https://segments.rs/s/dnstrim) — the records of a DNS answer that its server may tell of
- [print_find](https://segments.rs/s/print_find) — finding network printers, mDNS and DNS-SD (RFC 6762, 6763)
- [zone](https://segments.rs/s/zone) — a DNS zone file reader
- [zone_rules](https://segments.rs/s/zone_rules) — whether both sides of a DNS delegation agree, and other rules for a zone
- [dnscheck](https://segments.rs/s/dnscheck) — a DNS zone health checker
- [dnswalk](https://segments.rs/s/dnswalk) — a DNS resolver's way from the root to an answer
- [zonetool](https://segments.rs/s/zonetool) — shared DNS zone checking
- [dnsproved](https://segments.rs/s/dnsproved) — DNS lookups that only believe what DNSSEC proves
- [dnssign](https://segments.rs/s/dnssign) — DNSSEC signing, with every algorithm still allowed
