<!-- SPDX-FileCopyrightText: 2026 Andrii Co. -->
<!-- SPDX-License-Identifier: PolyForm-Small-Business-1.0.0 -->
<!-- Made by tools/segments/readmes.py from the crate's source. Don't edit here: change the source and run it again. -->

<a href="https://segments.rs"><img src="https://segments.rs/logo.png" align="right" width="72" height="72" alt="segments.rs"></a>

# zone_rules

Rules that a zone's records should keep to, so that whoever reads the zone, and whichever server it asks, sees the same.

RFC 973 has them: - A name with a CNAME has nothing else: `beside_alias`. DNSSEC's own records may be there. - Records of one name and type have the same TTL: `other_ttl`.

- Package: <https://segments.rs/s/zone_rules>
- Specs: [RFC 973](https://qed.re/rfc/973/), [RFC 4035](https://qed.re/rfc/4035/)
- Targets: `//net/zone_rules:zone_rules`

## Use it

With [seg](https://segments.rs/learn/seg.md) (it comes with the [installer](https://segments.rs/install)), in your project's folder, where `MODULE.bazel` is:

```sh
seg add zone_rules
```

## See also

- [dnswire](https://segments.rs/s/dnswire) — DNS messages, parsed and printed
- [zone](https://segments.rs/s/zone) — a DNS zone file reader
- [answer](https://segments.rs/s/answer) — an authoritative DNS server's answers
- [dnschain](https://segments.rs/s/dnschain) — the DNSSEC chain of trust from the root to an answer
- [dnssec](https://segments.rs/s/dnssec) — DNSSEC signatures and denial proofs
- [dnswalk](https://segments.rs/s/dnswalk) — a DNS resolver's way from the root to an answer
- [dnscheck](https://segments.rs/s/dnscheck) — a DNS zone health checker
- [svcb](https://segments.rs/s/svcb) — SVCB and HTTPS records for a client: where to connect
- [dns](https://segments.rs/s/dns) — a DNS stub resolver's messages
- [dnstrim](https://segments.rs/s/dnstrim) — the records of a DNS answer that its server may tell of
- [zonesign](https://segments.rs/s/zonesign) — DNSSEC zone signing, NSEC and NSEC3
- [dnsproved](https://segments.rs/s/dnsproved) — DNS lookups that only believe what DNSSEC proves
