<!-- SPDX-FileCopyrightText: 2026 Andrii Co. -->
<!-- SPDX-License-Identifier: PolyForm-Small-Business-1.0.0 -->
<!-- Made by tools/segments/readmes.py from the crate's source. Don't edit here: change the source and run it again. -->

<a href="https://segments.rs"><img src="https://segments.rs/logo.png" align="right" width="72" height="72" alt="segments.rs"></a>

# dnsproved

Looks up DNS records and proves them by DNSSEC, whatever resolver the messages come from.

It does no IO: a `Lookup` says what to ask, takes the message that came, and in the end says what the answer is worth. A resolver's own word, the AD bit, counts for nothing here, so neither the resolver nor the network in between has to be trusted. What is proved: the end is `Worth::Secure` only if the answer's records are signed by keys of their zone, and those keys are vouched for from the root's anchors down, zone by zone.

- Package: <https://segments.rs/s/dnsproved>
- Targets: `//net/dnsproved:dnsproved`

## Use it

With [seg](https://segments.rs/learn/seg.md) (it comes with the [installer](https://segments.rs/install)), in your project's folder, where `MODULE.bazel` is:

```sh
seg add dnsproved
```

## See also

- [dnschain](https://segments.rs/s/dnschain) — the DNSSEC chain of trust from the root to an answer
- [dnssec](https://segments.rs/s/dnssec) — DNSSEC signatures and denial proofs
- [dnswire](https://segments.rs/s/dnswire) — DNS messages, parsed and printed
- [zonevary](https://segments.rs/s/zonevary) — a DNS zone's variant for each site
- [dnscache](https://segments.rs/s/dnscache) — what a DNS resolver remembers, in a table that can't grow
- [dnscheck](https://segments.rs/s/dnscheck) — a DNS zone health checker
- [dnssign](https://segments.rs/s/dnssign) — DNSSEC signing, with every algorithm still allowed
- [dnssites](https://segments.rs/s/dnssites) — which site a DNS server sends a client to
- [tsig](https://segments.rs/s/tsig) — signed DNS messages (RFC 8945)
- [answer](https://segments.rs/s/answer) — an authoritative DNS server's answers
- [dns](https://segments.rs/s/dns) — a DNS stub resolver's messages
- [dnsclient](https://segments.rs/s/dnsclient) — DNS queries over UDP and TCP
