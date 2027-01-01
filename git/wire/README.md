<!-- SPDX-FileCopyrightText: 2026 Andrii Co. -->
<!-- SPDX-License-Identifier: PolyForm-Small-Business-1.0.0 -->
<!-- Made by tools/segments/readmes.py from the crate's source. Don't edit here: change the source and run it again. -->

<a href="https://segments.rs"><img src="https://segments.rs/logo.png" align="right" width="72" height="72" alt="segments.rs"></a>

# git_wire

What git says to a server and hears from it: the list of names, a pack to fetch and a pack to push.

The same bytes go through HTTPS and through SSH. To fetch, ask for the names ([`ask::names`], read by [`names::read`]), then for a pack with the objects that you want ([`ask::pack`], read by [`answer::pack`]). To push, take the names from the server's greeting ([`names::greeting`]), send your pack ([`ask::push`]) and read the report ([`answer::report`]).

- Package: <https://segments.rs/s/git_wire>
- Targets: `//git/wire:git_wire`

## Use it

With [seg](https://segments.rs/learn/seg.md) (it comes with the [installer](https://segments.rs/install)), in your project's folder, where `MODULE.bazel` is:

```sh
seg add git_wire
```

## See also

- [git_object](https://segments.rs/s/git_object) — git objects: ids, folders, commits and tags
- [git_refs](https://segments.rs/s/git_refs) — git's branches, tags and configuration files
- [coap](https://segments.rs/s/coap) — CoAP messages (RFC 7252)
- [ftp_wire](https://segments.rs/s/ftp_wire) — FTP replies and commands (RFC 959, RFC 1123)
- [git_ssh](https://segments.rs/s/git_ssh) — git fetch and push over SSH
- [rsync_wire](https://segments.rs/s/rsync_wire) — rsync protocol 27 checksum sets on the wire
- [sshcopy](https://segments.rs/s/sshcopy) — copies files to and from another computer over SSH
- [conntrack](https://segments.rs/s/conntrack) — connection tracking for a firewall, over TCP, UDP and ICMP
- [dcbx](https://segments.rs/s/dcbx) — DCBX: both ends of a link agree on what stops, for RoCE and storage
- [dhcp6_wire](https://segments.rs/s/dhcp6_wire) — DHCP messages for IPv6: read and write them, with their options
- [dhcp_wire](https://segments.rs/s/dhcp_wire) — DHCP messages for IPv4: read and write them, with their options
- [ethernet](https://segments.rs/s/ethernet) — Ethernet frames: headers, VLAN tags, padding and the check at the end
