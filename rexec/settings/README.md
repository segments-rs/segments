<!-- SPDX-FileCopyrightText: 2026 Andrii Co. -->
<!-- SPDX-License-Identifier: PolyForm-Small-Business-1.0.0 -->
<!-- Made by tools/segments/readmes.py from the crate's source. Don't edit here: change the source and run it again. -->

<a href="https://segments.rs"><img src="https://segments.rs/logo.png" align="right" width="72" height="72" alt="segments.rs"></a>

# settings

A program's own settings, as rexecd gives them to it: an `Any` in protobuf's text format, in a file that exists only in memory.

Its descriptor comes after the sockets and before the other files, so in a process for one connection it is 3. rexecd has read what a person wrote and checked it by the schema. What it passes on always has one form, with each field on a line of its own, the fields in the order of their numbers, and no comments: This reads that form alone, needs no schema and no heap, and so suits a program that may not have one.

- Package: <https://segments.rs/s/settings>
- Targets: `//rexec/settings:settings`

## Use it

With [seg](https://segments.rs/learn/seg.md) (it comes with the [installer](https://segments.rs/install)), in your project's folder, where `MODULE.bazel` is:

```sh
seg add settings
```

## See also

- [rattle_web](https://segments.rs/s/rattle_web) — a threaded static file server
- [rexec_lead](https://segments.rs/s/rexec_lead) — rolls a program out over the machines of a cluster
- [iptfsd](https://segments.rs/s/iptfsd) — a tunnel that hides how much goes through it, and when
- [netprobed](https://segments.rs/s/netprobed) — ping, traceroute and more over gRPC, for clients with a certificate
- [ntsked](https://segments.rs/s/ntsked) — a key exchange server for Network Time Security
- [pingd](https://segments.rs/s/pingd) — answers pings, on a raw socket that it is given
- [rattle_web_conn](https://segments.rs/s/rattle_web_conn) — a static HTTP server
- [rattle_web_tls](https://segments.rs/s/rattle_web_tls) — an HTTPS web server
- [rexec_meter](https://segments.rs/s/rexec_meter) — counts what each service of a machine does
- [rexec_node](https://segments.rs/s/rexec_node) — answers the other machines of a rexec cluster
- [rexec_status](https://segments.rs/s/rexec_status) — shows a machine's services, in a browser and over gRPC
- [timed](https://segments.rs/s/timed) — an NTP server with Network Time Security
