<!-- SPDX-FileCopyrightText: 2026 Andrii Co. -->
<!-- SPDX-License-Identifier: PolyForm-Small-Business-1.0.0 -->
<!-- Made by tools/segments/readmes.py from the crate's source. Don't edit here: change the source and run it again. -->

<a href="https://segments.rs"><img src="https://segments.rs/logo.png" align="right" width="72" height="72" alt="segments.rs"></a>

# dig

`dig`, in Rattle: asks a DNS server one question and prints the answer as BIND's dig prints it, section by section (`//net/dnswire`), from options read by `//cli/args`.

The server is `@server` (an address, or a name looked up first), or else the first `nameserver` in /etc/resolv.conf. The question goes over UDP with EDNS, and again over TCP if the answer comes back truncated, or over TCP from the start with `+tcp`. An answer counts only if its id and question match.

- Package: <https://segments.rs/s/dig>
- Specs: [RFC 1995](https://qed.re/rfc/#1995), [RFC 5936](https://qed.re/rfc/#5936)
- Targets: `//net/dig:dig`

## Run it

`seg` adds libraries only — how to run it is on [its page](https://segments.rs/s/dig).

## See also

- [args](https://segments.rs/s/args) — command-line argument parsing
- [dnsclient](https://segments.rs/s/dnsclient) — DNS queries over UDP and TCP
- [dnswire](https://segments.rs/s/dnswire) — DNS messages, parsed and printed
- [tsig](https://segments.rs/s/tsig) — signed DNS messages (RFC 8945)
- [authd](https://segments.rs/s/authd) — an authoritative DNS server
- [dnscheck](https://segments.rs/s/dnscheck) — a DNS zone health checker
- [nslookup](https://segments.rs/s/nslookup) — a DNS lookup tool like BIND's nslookup
- [segnet](https://segments.rs/s/segnet) — sets up the networking bundle, as a tour or for a real name, and asks its servers
- [signzone](https://segments.rs/s/signzone) — a DNSSEC zone signer
- [asn1dump](https://segments.rs/s/asn1dump) — an ASN.1 viewer for certificates, signatures and keys
- [certinfo](https://segments.rs/s/certinfo) — a viewer and checker for certificates and time stamps
- [checkzone](https://segments.rs/s/checkzone) — a DNS zone checker like named-checkzone
