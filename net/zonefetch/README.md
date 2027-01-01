<!-- SPDX-FileCopyrightText: 2026 Andrii Co. -->
<!-- SPDX-License-Identifier: PolyForm-Small-Business-1.0.0 -->
<!-- Made by tools/segments/readmes.py from the crate's source. Don't edit here: change the source and run it again. -->

<a href="https://segments.rs"><img src="https://segments.rs/logo.png" align="right" width="72" height="72" alt="segments.rs"></a>

# zonefetch

`zonefetch`, which keeps a secondary DNS server's copies of zones: `zonefetch --primary 192.0.2.53 example.org=/srv/copies/example.org`.

It asks the zone's primary for the serial number when the SOA record says so, and at once when told to; fetches the zone if there is a newer one (AXFR, RFC 5936); and puts it in the old one's place. `authd --secondary` serves the copies, and passes on the primary's NOTIFY. So the program that answers the world can't connect to anything, and the one that can answers nobody.

- Package: <https://segments.rs/s/zonefetch>
- Specs: [RFC 5936](https://qed.re/rfc/#5936), [RFC 8945](https://qed.re/rfc/8945/)
- Targets: `//net/zonefetch:zonefetch`

## Run it

`seg` adds libraries only — how to run it is on [its page](https://segments.rs/s/zonefetch).

## See also

- [args](https://segments.rs/s/args) — command-line argument parsing
- [zonetool](https://segments.rs/s/zonetool) — shared DNS zone checking
- [dnsclient](https://segments.rs/s/dnsclient) — DNS queries over UDP and TCP
- [dnssec](https://segments.rs/s/dnssec) — DNSSEC signatures and denial proofs
- [dnswire](https://segments.rs/s/dnswire) — DNS messages, parsed and printed
- [tsig](https://segments.rs/s/tsig) — signed DNS messages (RFC 8945)
- [zone](https://segments.rs/s/zone) — a DNS zone file reader
- [zonecopy](https://segments.rs/s/zonecopy) — what a secondary DNS server decides about its copy of a zone
- [authd](https://segments.rs/s/authd) — an authoritative DNS server
- [answer](https://segments.rs/s/answer) — an authoritative DNS server's answers
- [checkzone](https://segments.rs/s/checkzone) — a DNS zone checker like named-checkzone
- [compilezone](https://segments.rs/s/compilezone) — a DNS zone compiler like named-compilezone
