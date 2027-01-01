<!-- SPDX-FileCopyrightText: 2026 Andrii Co. -->
<!-- SPDX-License-Identifier: PolyForm-Small-Business-1.0.0 -->
<!-- Made by tools/segments/readmes.py from the crate's source. Don't edit here: change the source and run it again. -->

<a href="https://segments.rs"><img src="https://segments.rs/logo.png" align="right" width="72" height="72" alt="segments.rs"></a>

# ssh_dial

What SSH clients share that needs IO: it finds the way to a host as the user and `~/.ssh/config` say (`route`), connects, also over other hosts (`ProxyJump`), checks the key of each host on the way, signs in at each with the user's keys, and runs one command, one service such as `sftp`, or one connection to a further host there.

Then it says, one thing at a time, what comes of it (`Connection::next`). Over a jump host, the connection to the next host runs inside the first one, encrypted from end to end: the jump host sees neither what is sent nor any key, and can't pretend to be the next host, whose key is checked here too. A line that dies is noticed: a silent server is asked whether it is still there.

- Package: <https://segments.rs/s/ssh_dial>
- Specs: [RFC 4253](https://qed.re/rfc/#4253)
- Targets: `//ssh/dial:ssh_dial`

## Use it

With [seg](https://segments.rs/learn/seg.md) (it comes with the [installer](https://segments.rs/install)), in your project's folder, where `MODULE.bazel` is:

```sh
seg add ssh_dial
```

## See also

- [args](https://segments.rs/s/args) — command-line argument parsing
- [files](https://segments.rs/s/files) — whole-file input and output for programs
- [client_output](https://segments.rs/s/client_output) — Exit codes and safe terminal output for clients
- [dnsclient](https://segments.rs/s/dnsclient) — DNS queries over UDP and TCP
- [dnsproved](https://segments.rs/s/dnsproved) — DNS lookups that only believe what DNSSEC proves
- [dnssec](https://segments.rs/s/dnssec) — DNSSEC signatures and denial proofs
- [dnswire](https://segments.rs/s/dnswire) — DNS messages, parsed and printed
- [ssh_client](https://segments.rs/s/ssh_client) — an SSH client that runs commands and reaches further hosts
- [ssh_config](https://segments.rs/s/ssh_config) — what ~/.ssh/config says of a host
- [ssh_identity](https://segments.rs/s/ssh_identity) — SSH private keys and ssh-agent
- [ssh_keys](https://segments.rs/s/ssh_keys) — SSH host keys, known_hosts and SSHFP
- [ssh_transport](https://segments.rs/s/ssh_transport) — SSH's key exchange and transport
- [ssh_wire](https://segments.rs/s/ssh_wire) — SSH's strings and numbers
