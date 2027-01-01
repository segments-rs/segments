<!-- SPDX-FileCopyrightText: 2026 Andrii Co. -->
<!-- SPDX-License-Identifier: PolyForm-Small-Business-1.0.0 -->
<!-- Made by tools/segments/readmes.py from the crate's source. Don't edit here: change the source and run it again. -->

<a href="https://segments.rs"><img src="https://segments.rs/logo.png" align="right" width="72" height="72" alt="segments.rs"></a>

# rexec_meter

rexec-meter: counts once a second what each service of a machine does, and writes it to their history (rexec/README.md).

rexecd tells it of the processes, and the kernel of the TCP connections. It opens nothing and has no rights of its own: what it uses, rexecd gave it.

- Package: <https://segments.rs/s/rexec_meter>
- Targets: `//rexec/meter:rexec_meter`

## Run it

`seg` adds libraries only — how to run it is on [its page](https://segments.rs/s/rexec_meter).

## See also

- [sock_diag](https://segments.rs/s/sock_diag) — the kernel's figures of each TCP connection
- [protobuf](https://segments.rs/s/protobuf) — the Protocol Buffers wire format
- [history](https://segments.rs/s/history) — what services did in 31 days, in a file that never grows
- [iptfsd](https://segments.rs/s/iptfsd) — a tunnel that hides how much goes through it, and when
- [rexec_status](https://segments.rs/s/rexec_status) — shows a machine's services, in a browser and over gRPC
- [netprobed](https://segments.rs/s/netprobed) — ping, traceroute and more over gRPC, for clients with a certificate
- [ntsked](https://segments.rs/s/ntsked) — a key exchange server for Network Time Security
- [pingd](https://segments.rs/s/pingd) — answers pings, on a raw socket that it is given
- [rattle_web](https://segments.rs/s/rattle_web) — a threaded static file server
- [rattle_web_conn](https://segments.rs/s/rattle_web_conn) — a static HTTP server
- [rattle_web_tls](https://segments.rs/s/rattle_web_tls) — an HTTPS web server
- [rexec_lead](https://segments.rs/s/rexec_lead) — rolls a program out over the machines of a cluster
