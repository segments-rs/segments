<!-- SPDX-FileCopyrightText: 2026 Andrii Co. -->
<!-- SPDX-License-Identifier: PolyForm-Small-Business-1.0.0 -->
<!-- Made by tools/segments/readmes.py from the crate's source. Don't edit here: change the source and run it again. -->

<a href="https://segments.rs"><img src="https://segments.rs/logo.png" align="right" width="72" height="72" alt="segments.rs"></a>

# printers

`printers find`: which printers there are on the local network, with the address that `ippprint` takes and the formats that each says it takes.

`printers status 192.0.2.7`: a printer's state, toner, paper and problems over SNMP, also of one that doesn't speak IPP. It only reads: there is no way to change a printer with this program. Neither protocol proves who answers.

- Package: <https://segments.rs/s/printers>
- Specs: [RFC 6762](https://qed.re/rfc/#6762)
- Targets: `//cli/printers:printers`

## Run it

`seg` adds libraries only — how to run it is on [its page](https://segments.rs/s/printers).

## See also

- [args](https://segments.rs/s/args) — command-line argument parsing
- [program](https://segments.rs/s/program) — names for descriptors and exit statuses
- [print_find](https://segments.rs/s/print_find) — finding network printers, mDNS and DNS-SD (RFC 6762, 6763)
- [print_job](https://segments.rs/s/print_job) — print jobs on a paper that the printer has (RFC 8011)
- [print_snmp](https://segments.rs/s/print_snmp) — printer status and supplies, SNMP v1 and v2c
- [ippprint](https://segments.rs/s/ippprint) — sends a PDF or a raster to a network printer, encrypted if it can
- [netset](https://segments.rs/s/netset) — network interfaces, addresses and routes, from a file
- [nslookup](https://segments.rs/s/nslookup) — a DNS lookup tool like BIND's nslookup
- [authd](https://segments.rs/s/authd) — an authoritative DNS server
- [checkzone](https://segments.rs/s/checkzone) — a DNS zone checker like named-checkzone
- [dnscheck](https://segments.rs/s/dnscheck) — a DNS zone health checker
- [envelope](https://segments.rs/s/envelope) — encrypts files for the owners of certificates, and opens them
