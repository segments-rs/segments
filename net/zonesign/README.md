<!-- SPDX-FileCopyrightText: 2026 Andrii Co. -->
<!-- SPDX-License-Identifier: PolyForm-Small-Business-1.0.0 -->
<!-- Made by tools/segments/readmes.py from the crate's source. Don't edit here: change the source and run it again. -->

<a href="https://segments.rs"><img src="https://segments.rs/logo.png" align="right" width="72" height="72" alt="segments.rs"></a>

# zonesign

A whole zone signed: its DNSKEY records, an NSEC (RFC 4034) or NSEC3 (RFC 5155) record for each name, and an RRSIG over each set that is the zone's own.

For a signer that runs offline: no IO, and running out of memory is an error. - **Nothing is left out:** each record is at a name that gets a denial record, or hidden below a delegation or a DNAME (`names`), and the bitmaps list just the types that are there (`bitmap`). Both are proved.

- Package: <https://segments.rs/s/zonesign>
- Specs: [RFC 4034](https://qed.re/rfc/4034/), [RFC 1982](https://qed.re/rfc/1982/), [RFC 4035](https://qed.re/rfc/4035/), [RFC 5155](https://qed.re/rfc/5155/), [RFC 7344](https://qed.re/rfc/#7344), [RFC 8901](https://qed.re/rfc/#8901), [RFC 8976](https://qed.re/rfc/#8976), [RFC 9077](https://qed.re/rfc/#9077), [RFC 9276](https://qed.re/rfc/#9276)
- Targets: `//net/zonesign:zonesign`

## Use it

With [seg](https://segments.rs/learn/seg.md) (it comes with the [installer](https://segments.rs/install)), in your project's folder, where `MODULE.bazel` is:

```sh
seg add zonesign
```

## See also

- [dnssec](https://segments.rs/s/dnssec) — DNSSEC signatures and denial proofs
- [dnssign](https://segments.rs/s/dnssign) — DNSSEC signing, with every algorithm still allowed
- [dnswire](https://segments.rs/s/dnswire) — DNS messages, parsed and printed
- [zone](https://segments.rs/s/zone) — a DNS zone file reader
- [dnstrim](https://segments.rs/s/dnstrim) — the records of a DNS answer that its server may tell of
- [tsig](https://segments.rs/s/tsig) — signed DNS messages (RFC 8945)
- [answer](https://segments.rs/s/answer) — an authoritative DNS server's answers
- [dns](https://segments.rs/s/dns) — a DNS stub resolver's messages
- [dnscheck](https://segments.rs/s/dnscheck) — a DNS zone health checker
- [dnswalk](https://segments.rs/s/dnswalk) — a DNS resolver's way from the root to an answer
- [zone_rules](https://segments.rs/s/zone_rules) — whether both sides of a DNS delegation agree, and other rules for a zone
- [zonecopy](https://segments.rs/s/zonecopy) — what a secondary DNS server decides about its copy of a zone
