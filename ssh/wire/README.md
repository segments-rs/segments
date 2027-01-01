<!-- SPDX-FileCopyrightText: 2026 Andrii Co. -->
<!-- SPDX-License-Identifier: PolyForm-Small-Business-1.0.0 -->
<!-- Made by tools/segments/readmes.py from the crate's source. Don't edit here: change the source and run it again. -->

<a href="https://segments.rs"><img src="https://segments.rs/logo.png" align="right" width="72" height="72" alt="segments.rs"></a>

# ssh_wire

SSH's data types as bytes (RFC 4251 section 5), its message numbers, and its lists of names.

The other crates in `ssh/`, for clients and for servers, are built on it. A reader takes one value from the front of the bytes and gives the value and what follows it. What is proved is exact: the bytes are the value's encoding and then the rest, so a reader never looks past the end, and never takes one thing for another.

- Package: <https://segments.rs/s/ssh_wire>
- Specs: [RFC 4251](https://qed.re/rfc/#4251), [RFC 4253](https://qed.re/rfc/#4253), [RFC 5656](https://qed.re/rfc/#5656), [RFC 8308](https://qed.re/rfc/#8308), [RFC 8731](https://qed.re/rfc/#8731)
- Targets: `//ssh/wire:ssh_wire`

## Use it

With [seg](https://segments.rs/learn/seg.md) (it comes with the [installer](https://segments.rs/install)), in your project's folder, where `MODULE.bazel` is:

```sh
seg add ssh_wire
```

## See also

- [dhcp6_wire](https://segments.rs/s/dhcp6_wire) — DHCP messages for IPv6: read and write them, with their options
- [dhcp_wire](https://segments.rs/s/dhcp_wire) — DHCP messages for IPv4: read and write them, with their options
- [mqtt_wire](https://segments.rs/s/mqtt_wire) — MQTT's packets, versions 3.1.1 and 5.0
- [coap](https://segments.rs/s/coap) — CoAP messages (RFC 7252)
- [ftp_wire](https://segments.rs/s/ftp_wire) — FTP replies and commands (RFC 959, RFC 1123)
- [icmp](https://segments.rs/s/icmp) — ICMP for IPv4: errors, pings, time stamps and redirects
- [lldp_wire](https://segments.rs/s/lldp_wire) — LLDP frames: who is at the other end of a cable, and what it can do
- [ssh_config](https://segments.rs/s/ssh_config) — what ~/.ssh/config says of a host
- [ssh_identity](https://segments.rs/s/ssh_identity) — SSH private keys and ssh-agent
- [ssh_server](https://segments.rs/s/ssh_server) — an SSH server that lets listed keys run lines
- [conntrack](https://segments.rs/s/conntrack) — connection tracking for a firewall, over TCP, UDP and ICMP
- [dcbx](https://segments.rs/s/dcbx) — DCBX: both ends of a link agree on what stops, for RoCE and storage
