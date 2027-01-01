<!-- SPDX-FileCopyrightText: 2026 Andrii Co. -->
<!-- SPDX-License-Identifier: PolyForm-Small-Business-1.0.0 -->
<!-- Made by tools/segments/readmes.py from the crate's source. Don't edit here: change the source and run it again. -->

<a href="https://segments.rs"><img src="https://segments.rs/logo.png" align="right" width="72" height="72" alt="segments.rs"></a>

# ftp_wire

FTP (RFC 959) without IO: what its replies and commands say, with the corrections of RFC 1123 section 4.1.

- `Replies` takes a reply line by line, however many lines it has, and `outcome` says what the code means by its first digit alone. - `host_port` finds the address and the port in a server's answer to `PASV`, wherever they are in it, and `write_host_port` writes them. - `file_name` finds the name that `STOU` has given to a file, and `mark` a restart marker's two places.

- Package: <https://segments.rs/s/ftp_wire>
- Specs: [RFC 959](https://qed.re/rfc/#959), [RFC 1123](https://qed.re/rfc/1123/)
- Targets: `//net/ftp_wire:ftp_wire`

## Use it

With [seg](https://segments.rs/learn/seg.md) (it comes with the [installer](https://segments.rs/install)), in your project's folder, where `MODULE.bazel` is:

```sh
seg add ftp_wire
```

## See also

- [dhcp6_wire](https://segments.rs/s/dhcp6_wire) — DHCP messages for IPv6: read and write them, with their options
- [dhcp_wire](https://segments.rs/s/dhcp_wire) — DHCP messages for IPv4: read and write them, with their options
- [lldp_wire](https://segments.rs/s/lldp_wire) — LLDP frames: who is at the other end of a cable, and what it can do
- [ndp](https://segments.rs/s/ndp) — IPv6 neighbour discovery: ask for a card or a router, and answer
- [network_trie](https://segments.rs/s/network_trie) — the longest IP network that has an address, and how far around it that is so
- [ssh_config](https://segments.rs/s/ssh_config) — what ~/.ssh/config says of a host
- [arp](https://segments.rs/s/arp) — ARP messages: ask who has an IPv4 address, answer, and notice conflicts
- [coap](https://segments.rs/s/coap) — CoAP messages (RFC 7252)
- [dhcp6_client](https://segments.rs/s/dhcp6_client) — A DHCPv6 client: gets an IPv6 address or a prefix, and keeps it
- [dhcp_client](https://segments.rs/s/dhcp_client) — A DHCP client: gets an IPv4 address, renews it, and gives it back
- [git_wire](https://segments.rs/s/git_wire) — git's protocol for fetch and push
- [icmp](https://segments.rs/s/icmp) — ICMP for IPv4: errors, pings, time stamps and redirects
