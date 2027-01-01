<!-- SPDX-FileCopyrightText: 2026 Andrii Co. -->
<!-- SPDX-License-Identifier: PolyForm-Small-Business-1.0.0 -->
<!-- Made by tools/segments/readmes.py from the crate's source. Don't edit here: change the source and run it again. -->

<a href="https://segments.rs"><img src="https://segments.rs/logo.png" align="right" width="72" height="72" alt="segments.rs"></a>

# dnscache

What a resolver remembers: record sets, denials and failures, each until its end.

The table is the caller's, so it never grows: a new entry takes the place of an old one. The contracts say it as a history. `specs.Known ps entries` means that each entry holds what one of the calls `ps` of `put` was given.

- Package: <https://segments.rs/s/dnscache>
- Specs: [RFC 2181](https://qed.re/rfc/#2181), [RFC 2308](https://qed.re/rfc/2308/), [RFC 4034](https://qed.re/rfc/4034/), [RFC 4035](https://qed.re/rfc/4035/), [RFC 8914](https://qed.re/rfc/#8914), [RFC 9520](https://qed.re/rfc/#9520)
- Targets: `//net/dnscache:dnscache`

## Use it

With [seg](https://segments.rs/learn/seg.md) (it comes with the [installer](https://segments.rs/install)), in your project's folder, where `MODULE.bazel` is:

```sh
seg add dnscache
```

## See also

- [dnssec](https://segments.rs/s/dnssec) — DNSSEC signatures and denial proofs
- [dnswire](https://segments.rs/s/dnswire) — DNS messages, parsed and printed
- [zone](https://segments.rs/s/zone) — a DNS zone file reader
- [answer](https://segments.rs/s/answer) — an authoritative DNS server's answers
- [dnstrim](https://segments.rs/s/dnstrim) — the records of a DNS answer that its server may tell of
- [dnswalk](https://segments.rs/s/dnswalk) — a DNS resolver's way from the root to an answer
- [dnsproved](https://segments.rs/s/dnsproved) — DNS lookups that only believe what DNSSEC proves
- [zonevary](https://segments.rs/s/zonevary) — a DNS zone's variant for each site
- [dns](https://segments.rs/s/dns) — a DNS stub resolver's messages
- [dnscheck](https://segments.rs/s/dnscheck) — a DNS zone health checker
- [dnsclient](https://segments.rs/s/dnsclient) — DNS queries over UDP and TCP
- [dnssign](https://segments.rs/s/dnssign) — DNSSEC signing, with every algorithm still allowed
