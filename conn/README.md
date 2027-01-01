<!-- SPDX-FileCopyrightText: 2026 Andrii Co. -->
<!-- SPDX-License-Identifier: PolyForm-Small-Business-1.0.0 -->
<!-- Made by tools/segments/readmes.py from the crate's source. Don't edit here: change the source and run it again. -->

<a href="https://segments.rs"><img src="https://segments.rs/logo.png" align="right" width="72" height="72" alt="segments.rs"></a>

# rattle_web_conn

The M3 shell: one process per connection.

systemd accepts the connection (`Accept=yes`) and passes it as fd 0 and fd 1, with the document root as the working directory. The process serves that one connection, single-threaded, and exits. Every function that does IO has `io` clauses rather than being unconfined, so `main` can carry a whole-program allowlist (`specs.allowed`): `read`, `write` to fd 1 only, `pread64`, `openat2`, `fstat`, `close` and three socket options (the two timeouts and TCP_NODELAY).

- Package: <https://segments.rs/s/rattle_web_conn>
- Targets: `//conn:rattle_web_conn`

## Run it

`seg` adds libraries only — how to run it is on [its page](https://segments.rs/s/rattle_web_conn).

## See also

- [http_date](https://segments.rs/s/http_date) — HTTP dates (IMF-fixdate)
- [date_calc_format](https://segments.rs/s/date_calc_format) — calendar arithmetic and HTTP dates
- [http_head](https://segments.rs/s/http_head) — HTTP/1.1 request heads
- [static_path](https://segments.rs/s/static_path) — request targets to safe file paths
- [http_range](https://segments.rs/s/http_range) — HTTP range requests
- [rattle_web](https://segments.rs/s/rattle_web) — a threaded static file server
- [rattle_web_tls](https://segments.rs/s/rattle_web_tls) — an HTTPS web server
- [timed](https://segments.rs/s/timed) — an NTP server with Network Time Security
- [netprobed](https://segments.rs/s/netprobed) — ping, traceroute and more over gRPC, for clients with a certificate
- [ntsked](https://segments.rs/s/ntsked) — a key exchange server for Network Time Security
- [rexec_status](https://segments.rs/s/rexec_status) — shows a machine's services, in a browser and over gRPC
- [iptfsd](https://segments.rs/s/iptfsd) — a tunnel that hides how much goes through it, and when
