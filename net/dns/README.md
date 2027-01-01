<!-- SPDX-FileCopyrightText: 2026 Andrii Co. -->
<!-- SPDX-License-Identifier: PolyForm-Small-Business-1.0.0 -->
<!-- Made by tools/segments/readmes.py from the crate's source. Don't edit here: change the source and run it again. -->

<a href="https://segments.rs"><img src="https://segments.rs/logo.png" align="right" width="72" height="72" alt="segments.rs"></a>

# dns

A DNS stub's two halves (RFC 1035): a query for a name's A or AAAA records, and the addresses in the answer, following any CNAME chain in it.

The resolver is trusted for nothing that matters: TLS checks the server it leads to. Every read goes through `get`, and compressed names are followed at most 32 pointers deep, so no answer, however made, can index out of bounds, overflow, or loop.

- Package: <https://segments.rs/s/dns>
- Specs: [RFC 1035](https://qed.re/rfc/1035/)
- Targets: `//net/dns:dns`

## Use it

With [seg](https://segments.rs/learn/seg.md) (it comes with the [installer](https://segments.rs/install)), in your project's folder, where `MODULE.bazel` is:

```sh
seg add dns
```

## See also

- [dnswire](https://segments.rs/s/dnswire) — DNS messages, parsed and printed
- [host_table](https://segments.rs/s/host_table) — Internet host tables, HOSTS.TXT (RFC 952)
- [dnscheck](https://segments.rs/s/dnscheck) — a DNS zone health checker
- [dnsclient](https://segments.rs/s/dnsclient) — DNS queries over UDP and TCP
- [dnssign](https://segments.rs/s/dnssign) — DNSSEC signing, with every algorithm still allowed
- [dnstrim](https://segments.rs/s/dnstrim) — the records of a DNS answer that its server may tell of
- [dnswalk](https://segments.rs/s/dnswalk) — a DNS resolver's way from the root to an answer
- [svcb](https://segments.rs/s/svcb) — SVCB and HTTPS records for a client: where to connect
- [zone](https://segments.rs/s/zone) — a DNS zone file reader
- [zone_rules](https://segments.rs/s/zone_rules) — whether both sides of a DNS delegation agree, and other rules for a zone
- [zonesign](https://segments.rs/s/zonesign) — DNSSEC zone signing, NSEC and NSEC3
- [answer](https://segments.rs/s/answer) — an authoritative DNS server's answers
