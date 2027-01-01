<!-- SPDX-FileCopyrightText: 2026 Andrii Co. -->
<!-- SPDX-License-Identifier: PolyForm-Small-Business-1.0.0 -->
<!-- Made by tools/segments/readmes.py from the crate's source. Don't edit here: change the source and run it again. -->

<a href="https://segments.rs"><img src="https://segments.rs/logo.png" align="right" width="72" height="72" alt="segments.rs"></a>

# zonevary

`zonevary`: a variant of a zone for each site, which `authd --near` answers from by the client's network.

- **`make`** puts each site's own sets in the place of the zone's. All variants have the same names, types and TTLs. `signzone` then signs each, with the same key, dates and serial number.

- Package: <https://segments.rs/s/zonevary>
- Targets: `//cli/zonevary:zonevary`

## Run it

`seg` adds libraries only — how to run it is on [its page](https://segments.rs/s/zonevary).

## See also

- [args](https://segments.rs/s/args) — command-line argument parsing
- [keep](https://segments.rs/s/keep) — puts a new file in an old one's place in one step
- [zonetool](https://segments.rs/s/zonetool) — shared DNS zone checking
- [dnssec](https://segments.rs/s/dnssec) — DNSSEC signatures and denial proofs
- [dnssites](https://segments.rs/s/dnssites) — which site a DNS server sends a client to
- [dnswire](https://segments.rs/s/dnswire) — DNS messages, parsed and printed
- [zone](https://segments.rs/s/zone) — a DNS zone file reader
- [zonecopy](https://segments.rs/s/zonecopy) — what a secondary DNS server decides about its copy of a zone
- [zonesign](https://segments.rs/s/zonesign) — DNSSEC zone signing, NSEC and NSEC3
- [dnsproved](https://segments.rs/s/dnsproved) — DNS lookups that only believe what DNSSEC proves
- [dnscache](https://segments.rs/s/dnscache) — what a DNS resolver remembers, in a table that can't grow
- [dnscheck](https://segments.rs/s/dnscheck) — a DNS zone health checker
