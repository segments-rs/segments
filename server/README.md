<!-- SPDX-FileCopyrightText: 2026 Andrii Co. -->
<!-- SPDX-License-Identifier: PolyForm-Small-Business-1.0.0 -->
<!-- Made by tools/segments/readmes.py from the crate's source. Don't edit here: change the source and run it again. -->

<a href="https://segments.rs"><img src="https://segments.rs/logo.png" align="right" width="72" height="72" alt="segments.rs"></a>

# rattle_web

The M2 shell: a threaded static file server.

systemd passes the listening socket as fd 3 and sets the working directory to the document root. Each accepted connection gets a thread with a small stack. A request head is read into a 16 KiB buffer and checked by `http_head::scan`, the target is mapped by `static_path::map`, and the file is opened with `openat2` beneath the root, without symbolic links.

- Package: <https://segments.rs/s/rattle_web>
- Targets: `//server:rattle_web`

## Run it

`seg` adds libraries only — how to run it is on [its page](https://segments.rs/s/rattle_web).

## See also

- [http_head](https://segments.rs/s/http_head) — HTTP/1.1 request heads
- [static_path](https://segments.rs/s/static_path) — request targets to safe file paths
- [rattle_web_conn](https://segments.rs/s/rattle_web_conn) — a static HTTP server
- [rattle_web_tls](https://segments.rs/s/rattle_web_tls) — an HTTPS web server
- [timed](https://segments.rs/s/timed) — an NTP server with Network Time Security
- [netprobed](https://segments.rs/s/netprobed) — ping, traceroute and more over gRPC, for clients with a certificate
- [ntsked](https://segments.rs/s/ntsked) — a key exchange server for Network Time Security
- [rexec_status](https://segments.rs/s/rexec_status) — shows a machine's services, in a browser and over gRPC
- [settings](https://segments.rs/s/settings) — the settings that rexecd gives a program, without a heap
- [iptfsd](https://segments.rs/s/iptfsd) — a tunnel that hides how much goes through it, and when
- [pingd](https://segments.rs/s/pingd) — answers pings, on a raw socket that it is given
- [rexec_lead](https://segments.rs/s/rexec_lead) — rolls a program out over the machines of a cluster
