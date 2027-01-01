<!-- SPDX-FileCopyrightText: 2026 Andrii Co. -->
<!-- SPDX-License-Identifier: PolyForm-Small-Business-1.0.0 -->
<!-- Made by tools/segments/readmes.py from the crate's source. Don't edit here: change the source and run it again. -->

<a href="https://segments.rs"><img src="https://segments.rs/logo.png" align="right" width="72" height="72" alt="segments.rs"></a>

# ssh_config

Reads what `~/.ssh/config` says of a host, as ssh_config(5) describes it: its real name, its port, the user, the user's keys, and the hosts to jump over.

The caller gives it the file line by line, since `Include` asks for other files, and this crate opens none. As in ssh, the first value counts, but for `IdentityFile`, whose values add up. Other keywords mean nothing here.

- Package: <https://segments.rs/s/ssh_config>
- Targets: `//ssh/config:ssh_config`

## Use it

With [seg](https://segments.rs/learn/seg.md) (it comes with the [installer](https://segments.rs/install)), in your project's folder, where `MODULE.bazel` is:

```sh
seg add ssh_config
```

## See also

- [ftp_wire](https://segments.rs/s/ftp_wire) — FTP replies and commands (RFC 959, RFC 1123)
- [host_lookup](https://segments.rs/s/host_lookup) — search lists, host aliases and preferred networks (RFC 1123)
- [dhcp6_wire](https://segments.rs/s/dhcp6_wire) — DHCP messages for IPv6: read and write them, with their options
- [dhcp_wire](https://segments.rs/s/dhcp_wire) — DHCP messages for IPv4: read and write them, with their options
- [lldp_wire](https://segments.rs/s/lldp_wire) — LLDP frames: who is at the other end of a cable, and what it can do
- [ndp](https://segments.rs/s/ndp) — IPv6 neighbour discovery: ask for a card or a router, and answer
- [netprobe](https://segments.rs/s/netprobe) — ping, traceroute, path MTU and more in one command
- [roce_wire](https://segments.rs/s/roce_wire) — RoCE v2 packets: RDMA over UDP, with headers and invariant check
- [ssh_dial](https://segments.rs/s/ssh_dial) — connections to SSH hosts, also over other hosts
- [ssh_identity](https://segments.rs/s/ssh_identity) — SSH private keys and ssh-agent
- [ssh_keys](https://segments.rs/s/ssh_keys) — SSH host keys, known_hosts and SSHFP
- [ssh_wire](https://segments.rs/s/ssh_wire) — SSH's strings and numbers
