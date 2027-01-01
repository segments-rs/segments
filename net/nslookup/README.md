<!-- SPDX-FileCopyrightText: 2026 Andrii Co. -->
<!-- SPDX-License-Identifier: PolyForm-Small-Business-1.0.0 -->
<!-- Made by tools/segments/readmes.py from the crate's source. Don't edit here: change the source and run it again. -->

<a href="https://segments.rs"><img src="https://segments.rs/logo.png" align="right" width="72" height="72" alt="segments.rs"></a>

# nslookup

`nslookup`, in Rattle, non-interactive: `nslookup [-option ...] NAME [SERVER]` asks a DNS server about a name and prints the answer as BIND's nslookup prints it (`//net/dnswire`), from options read by `//cli/args`.

With no `-type`, it asks for A and then AAAA. A NAME that is an IPv4 or IPv6 address asks for its PTR record. The server is SERVER (an address, or a name looked up first), or else the first `nameserver` in /etc/resolv.conf.

- Package: <https://segments.rs/s/nslookup>
- Targets: `//net/nslookup:nslookup`

## Run it

`seg` adds libraries only — how to run it is on [its page](https://segments.rs/s/nslookup).

## See also

- [args](https://segments.rs/s/args) — command-line argument parsing
- [dnsclient](https://segments.rs/s/dnsclient) — DNS queries over UDP and TCP
- [dnswire](https://segments.rs/s/dnswire) — DNS messages, parsed and printed
- [authd](https://segments.rs/s/authd) — an authoritative DNS server
- [dig](https://segments.rs/s/dig) — a DNS lookup tool like BIND's dig
- [dnscheck](https://segments.rs/s/dnscheck) — a DNS zone health checker
- [netprobe](https://segments.rs/s/netprobe) — ping, traceroute, path MTU and more in one command
- [netset](https://segments.rs/s/netset) — network interfaces, addresses and routes, from a file
- [printers](https://segments.rs/s/printers) — finds the printers on a network, and shows how one is
- [segnet](https://segments.rs/s/segnet) — sets up the networking bundle, as a tour or for a real name, and asks its servers
- [asn1dump](https://segments.rs/s/asn1dump) — an ASN.1 viewer for certificates, signatures and keys
- [certinfo](https://segments.rs/s/certinfo) — a viewer and checker for certificates and time stamps
