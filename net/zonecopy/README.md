<!-- SPDX-FileCopyrightText: 2026 Andrii Co. -->
<!-- SPDX-License-Identifier: PolyForm-Small-Business-1.0.0 -->
<!-- Made by tools/segments/readmes.py from the crate's source. Don't edit here: change the source and run it again. -->

<a href="https://segments.rs"><img src="https://segments.rs/logo.png" align="right" width="72" height="72" alt="segments.rs"></a>

# zonecopy

What a secondary DNS server decides about its copy of a zone (RFC 1034 section 4.3.5): whether the primary has a newer one, when to ask it again, and until when the copy may be served.

And the note that is kept beside a copy, which says when the primary last confirmed it. No IO. Proved: `newer` is RFC 1982's order of serial numbers, `fresh` says yes until the SOA record's expiry has passed and never after it, and a wait is never shorter than `WAIT_LEAST` or longer than `WAIT_MOST`, whatever the zone says.

- Package: <https://segments.rs/s/zonecopy>
- Specs: [RFC 1982](https://qed.re/rfc/1982/), [RFC 1034](https://qed.re/rfc/1034/), [RFC 1035](https://qed.re/rfc/1035/)
- Targets: `//net/zonecopy:zonecopy`

## Use it

With [seg](https://segments.rs/learn/seg.md) (it comes with the [installer](https://segments.rs/install)), in your project's folder, where `MODULE.bazel` is:

```sh
seg add zonecopy
```

## See also

- [sequence_number](https://segments.rs/s/sequence_number) — numbers that start again at 0 (RFC 1982)
- [dnswire](https://segments.rs/s/dnswire) — DNS messages, parsed and printed
- [zone](https://segments.rs/s/zone) — a DNS zone file reader
- [dnssec](https://segments.rs/s/dnssec) — DNSSEC signatures and denial proofs
- [answer](https://segments.rs/s/answer) — an authoritative DNS server's answers
- [dnscheck](https://segments.rs/s/dnscheck) — a DNS zone health checker
- [dnswalk](https://segments.rs/s/dnswalk) — a DNS resolver's way from the root to an answer
- [sitewatch](https://segments.rs/s/sitewatch) — says which sites of a service are up
- [tsig](https://segments.rs/s/tsig) — signed DNS messages (RFC 8945)
- [zonefetch](https://segments.rs/s/zonefetch) — keeps a secondary DNS server's zones up to date
- [zonesign](https://segments.rs/s/zonesign) — DNSSEC zone signing, NSEC and NSEC3
- [dns](https://segments.rs/s/dns) — a DNS stub resolver's messages
