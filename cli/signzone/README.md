<!-- SPDX-FileCopyrightText: 2026 Andrii Co. -->
<!-- SPDX-License-Identifier: PolyForm-Small-Business-1.0.0 -->
<!-- Made by tools/segments/readmes.py from the crate's source. Don't edit here: change the source and run it again. -->

<a href="https://segments.rs"><img src="https://segments.rs/logo.png" align="right" width="72" height="72" alt="segments.rs"></a>

# signzone

`signzone`: signs a zone file with DNSSEC, offline.

It reads and checks the zone as `checkzone` does, signs it and writes it as `compilezone` does, then prints the DS records that the parent zone needs. A key is a file, given with its algorithm (`--key`), any that a zone may still use: `dnssign` lists them, and what bytes a key of each has. An RSA key is in PKCS#8 or PKCS#1, as text or not.

- Package: <https://segments.rs/s/signzone>
- Specs: [RFC 1982](https://qed.re/rfc/1982/), [RFC 6781](https://qed.re/rfc/#6781), [RFC 7344](https://qed.re/rfc/#7344), [RFC 8901](https://qed.re/rfc/#8901), [RFC 9276](https://qed.re/rfc/#9276), [RFC 9904](https://qed.re/rfc/#9904), [RFC 9905](https://qed.re/rfc/#9905), [RFC 9906](https://qed.re/rfc/#9906)
- Targets: `//cli/signzone:signzone`

## Run it

`seg` adds libraries only — how to run it is on [its page](https://segments.rs/s/signzone).

## See also

- [args](https://segments.rs/s/args) — command-line argument parsing
- [zonetool](https://segments.rs/s/zonetool) — shared DNS zone checking
- [pem](https://segments.rs/s/pem) — PEM reading and writing (RFC 7468)
- [pkcs8](https://segments.rs/s/pkcs8) — private keys in PKCS#8
- [dnssec](https://segments.rs/s/dnssec) — DNSSEC signatures and denial proofs
- [dnssign](https://segments.rs/s/dnssign) — DNSSEC signing, with every algorithm still allowed
- [dnswire](https://segments.rs/s/dnswire) — DNS messages, parsed and printed
- [zone](https://segments.rs/s/zone) — a DNS zone file reader
- [zonesign](https://segments.rs/s/zonesign) — DNSSEC zone signing, NSEC and NSEC3
- [dnscheck](https://segments.rs/s/dnscheck) — a DNS zone health checker
- [authd](https://segments.rs/s/authd) — an authoritative DNS server
- [checkzone](https://segments.rs/s/checkzone) — a DNS zone checker like named-checkzone
