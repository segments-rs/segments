<!-- SPDX-FileCopyrightText: 2026 Andrii Co. -->
<!-- SPDX-License-Identifier: PolyForm-Small-Business-1.0.0 -->
<!-- Made by tools/segments/readmes.py from the crate's source. Don't edit here: change the source and run it again. -->

<a href="https://segments.rs"><img src="https://segments.rs/logo.png" align="right" width="72" height="72" alt="segments.rs"></a>

# telnet_wire

Telnet (RFC 854) without IO: its bytes and the negotiation of options, with the corrections of RFC 1123 section 3.

- `Reader` takes a connection's bytes one by one, and says what each one is: data, a command, or part of an option's own data. - `write`, `offer`, `inside` and `SYNCH` make the bytes that go out. - `Side` negotiates an option.

- Package: <https://segments.rs/s/telnet_wire>
- Specs: [RFC 854](https://qed.re/rfc/#854), [RFC 1123](https://qed.re/rfc/1123/)
- Targets: `//net/telnet_wire:telnet_wire`

## Use it

With [seg](https://segments.rs/learn/seg.md) (it comes with the [installer](https://segments.rs/install)), in your project's folder, where `MODULE.bazel` is:

```sh
seg add telnet_wire
```

## See also

- [coap](https://segments.rs/s/coap) — CoAP messages (RFC 7252)
- [dhcp6_wire](https://segments.rs/s/dhcp6_wire) — DHCP messages for IPv6: read and write them, with their options
- [dhcp_wire](https://segments.rs/s/dhcp_wire) — DHCP messages for IPv4: read and write them, with their options
- [ipv4_options](https://segments.rs/s/ipv4_options) — the options of IPv4's header: routes, time stamps, security
- [tcp_wire](https://segments.rs/s/tcp_wire) — TCP segments and their options, for tunnels and raw sockets
- [conntrack](https://segments.rs/s/conntrack) — connection tracking for a firewall, over TCP, UDP and ICMP
- [dcbx](https://segments.rs/s/dcbx) — DCBX: both ends of a link agree on what stops, for RoCE and storage
- [ethernet](https://segments.rs/s/ethernet) — Ethernet frames: headers, VLAN tags, padding and the check at the end
- [ftp_wire](https://segments.rs/s/ftp_wire) — FTP replies and commands (RFC 959, RFC 1123)
- [git_wire](https://segments.rs/s/git_wire) — git's protocol for fetch and push
- [icmp](https://segments.rs/s/icmp) — ICMP for IPv4: errors, pings, time stamps and redirects
- [lldp_wire](https://segments.rs/s/lldp_wire) — LLDP frames: who is at the other end of a cable, and what it can do
