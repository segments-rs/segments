<!-- SPDX-FileCopyrightText: 2026 Andrii Co. -->
<!-- SPDX-License-Identifier: PolyForm-Small-Business-1.0.0 -->
<!-- Made by tools/segments/readmes.py from the crate's source. Don't edit here: change the source and run it again. -->

<a href="https://segments.rs"><img src="https://segments.rs/logo.png" align="right" width="72" height="72" alt="segments.rs"></a>

# netset

netset gives network interfaces their addresses, takes them up and makes routes, as its settings say, and ends.

It talks to the kernel itself, over netlink (`rtnetlink`), so `ip` isn't needed. It makes no interface: rexecd makes one for a tunnel, since that takes an ioctl. rexecd also starts netset, with `opens: NETWORK`, and gives it these descriptors and the one right that it needs, CAP_NET_ADMIN, whichever user it runs as.

- Package: <https://segments.rs/s/netset>
- Targets: `//net/netset:netset`

## Run it

`seg` adds libraries only — how to run it is on [its page](https://segments.rs/s/netset).

## See also

- [args](https://segments.rs/s/args) — command-line argument parsing
- [rtnetlink](https://segments.rs/s/rtnetlink) — what Linux says of its network, and how to change it
- [settings](https://segments.rs/s/settings) — the settings that rexecd gives a program, without a heap
- [network_trie](https://segments.rs/s/network_trie) — the longest IP network that has an address, and how far around it that is so
- [dhcp_client](https://segments.rs/s/dhcp_client) — A DHCP client: gets an IPv4 address, renews it, and gives it back
- [ipv4_options](https://segments.rs/s/ipv4_options) — the options of IPv4's header: routes, time stamps, security
- [networks](https://segments.rs/s/networks) — whether an address is in a network, and which networks are local
- [nslookup](https://segments.rs/s/nslookup) — a DNS lookup tool like BIND's nslookup
- [printers](https://segments.rs/s/printers) — finds the printers on a network, and shows how one is
- [tftp_wire](https://segments.rs/s/tftp_wire) — TFTP packets, and which block comes next (RFC 1350, RFC 1123)
- [aggfrag](https://segments.rs/s/aggfrag) — packets joined, cut and padded to one size, for IP-TFS (RFC 9347)
- [arp](https://segments.rs/s/arp) — ARP messages: ask who has an IPv4 address, answer, and notice conflicts
