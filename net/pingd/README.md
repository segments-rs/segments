<!-- SPDX-FileCopyrightText: 2026 Andrii Co. -->
<!-- SPDX-License-Identifier: PolyForm-Small-Business-1.0.0 -->
<!-- Made by tools/segments/readmes.py from the crate's source. Don't edit here: change the source and run it again. -->

<a href="https://segments.rs"><img src="https://segments.rs/logo.png" align="right" width="72" height="72" alt="segments.rs"></a>

# pingd

pingd answers pings: the echo requests of ICMP (RFC 792) and ICMPv6 (RFC 4443).

It needs no rights. Its raw socket is open when it starts, as fd 0, and `rexecd` opens it (rexec/README.md): Linux answers pings itself, so that each would get two answers. `net.ipv4.icmp_echo_ignore_all=1` and `net.ipv6.icmp.echo_ignore_all=1` end that, for all of the machine's addresses.

- Package: <https://segments.rs/s/pingd>
- Specs: [RFC 791](https://qed.re/rfc/791/), [RFC 792](https://qed.re/rfc/792/), [RFC 4443](https://qed.re/rfc/#4443)
- Targets: `//net/pingd:pingd`

## Run it

`seg` adds libraries only — how to run it is on [its page](https://segments.rs/s/pingd).

## See also

- [ipwire](https://segments.rs/s/ipwire) — IP, ICMP, UDP and TCP headers and checksums, for ping and traceroute
- [ipv4_fragments](https://segments.rs/s/ipv4_fragments) — IPv4 datagrams cut into fragments and put together again
- [ipv4_options](https://segments.rs/s/ipv4_options) — the options of IPv4's header: routes, time stamps, security
- [arp](https://segments.rs/s/arp) — ARP messages: ask who has an IPv4 address, answer, and notice conflicts
- [icmp](https://segments.rs/s/icmp) — ICMP for IPv4: errors, pings, time stamps and redirects
- [ftp_wire](https://segments.rs/s/ftp_wire) — FTP replies and commands (RFC 959, RFC 1123)
- [ndp](https://segments.rs/s/ndp) — IPv6 neighbour discovery: ask for a card or a router, and answer
- [network_trie](https://segments.rs/s/network_trie) — the longest IP network that has an address, and how far around it that is so
- [prober](https://segments.rs/s/prober) — sends the probes of ping and traceroute, and hears the answers
- [aggfrag](https://segments.rs/s/aggfrag) — packets joined, cut and padded to one size, for IP-TFS (RFC 9347)
- [coap](https://segments.rs/s/coap) — CoAP messages (RFC 7252)
- [conntrack](https://segments.rs/s/conntrack) — connection tracking for a firewall, over TCP, UDP and ICMP
