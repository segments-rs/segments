<!-- SPDX-FileCopyrightText: 2026 Andrii Co. -->
<!-- SPDX-License-Identifier: PolyForm-Small-Business-1.0.0 -->
<!-- Made by tools/segments/readmes.py from the crate's source. Don't edit here: change the source and run it again. -->

<a href="https://segments.rs"><img src="https://segments.rs/logo.png" align="right" width="72" height="72" alt="segments.rs"></a>

# rexec_lead

rexec-lead: shows what the machines of a cluster run, and gives them a new program one after the other (rexec/README.md).

Before anything changes, every machine has to answer and serve well, and gets the program, which changes nothing yet. Then `rollout`, which is proved, says whose turn it is. A machine counts as done once its service has run the new program and been ready for a while.

- Package: <https://segments.rs/s/rexec_lead>
- Targets: `//rexec/lead:rexec_lead`

## Run it

`seg` adds libraries only — how to run it is on [its page](https://segments.rs/s/rexec_lead).

## See also

- [args](https://segments.rs/s/args) — command-line argument parsing
- [sha256](https://segments.rs/s/sha256) — SHA-256, HMAC and HKDF
- [grpc_call](https://segments.rs/s/grpc_call) — gRPC calls of all four kinds for clients
- [protobuf](https://segments.rs/s/protobuf) — the Protocol Buffers wire format
- [protobuf_text](https://segments.rs/s/protobuf_text) — the Protocol Buffers text format, read, written and edited
- [rollout](https://segments.rs/s/rollout) — a new version for one machine after the other
- [tls_client](https://segments.rs/s/tls_client) — a TLS 1.3 client (RFC 8446)
- [rexec_node](https://segments.rs/s/rexec_node) — answers the other machines of a rexec cluster
- [settings](https://segments.rs/s/settings) — the settings that rexecd gives a program, without a heap
- [iptfsd](https://segments.rs/s/iptfsd) — a tunnel that hides how much goes through it, and when
- [netprobed](https://segments.rs/s/netprobed) — ping, traceroute and more over gRPC, for clients with a certificate
- [ntsked](https://segments.rs/s/ntsked) — a key exchange server for Network Time Security
