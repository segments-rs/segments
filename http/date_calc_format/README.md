<!-- SPDX-FileCopyrightText: 2026 Andrii Co. -->
<!-- SPDX-License-Identifier: PolyForm-Small-Business-1.0.0 -->
<!-- Made by tools/segments/readmes.py from the crate's source. Don't edit here: change the source and run it again. -->

<a href="https://segments.rs"><img src="https://segments.rs/logo.png" align="right" width="72" height="72" alt="segments.rs"></a>

# date_calc_format

Calendar arithmetic and IMF-fixdate formatting, with a cache for the current second: `format` renders any second since 1970, `increment` bumps the clock of a rendered date, and `update` reuses the last text within the same second or advances it on rollover.

Seconds count from 1970-01-01 in UTC and leap seconds don't exist, as in POSIX time. Years run from 1970 to 9999. Day arithmetic — `days_from_civil`, adding and subtracting days, months and years — lives in `calendar_days`.

- Package: <https://segments.rs/s/date_calc_format>
- Targets: `//http/date_calc_format:date_calc_format`

## Use it

With [seg](https://segments.rs/learn/seg.md) (it comes with the [installer](https://segments.rs/install)), in your project's folder, where `MODULE.bazel` is:

```sh
seg add date_calc_format
```

## See also

- [http_date](https://segments.rs/s/http_date) — HTTP dates (IMF-fixdate)
- [client_policy](https://segments.rs/s/client_policy) — Redirect rules for clients
- [http3_head](https://segments.rs/s/http3_head) — the head of an HTTP/3 response
- [http_head](https://segments.rs/s/http_head) — HTTP/1.1 request heads
- [canonical_link](https://segments.rs/s/canonical_link) — Link headers for pages
- [client_output](https://segments.rs/s/client_output) — Exit codes and safe terminal output for clients
- [file_cache](https://segments.rs/s/file_cache) — which files a server keeps in memory
- [hpack](https://segments.rs/s/hpack) — HTTP/2 header compression (RFC 7541)
- [http2_client](https://segments.rs/s/http2_client) — an HTTP/2 client connection (RFC 9113)
- [http2_server](https://segments.rs/s/http2_server) — an HTTP/2 server (RFC 9113)
- [http3](https://segments.rs/s/http3) — an HTTP/3 server (RFC 9114)
- [http_client](https://segments.rs/s/http_client) — an HTTP/1.1 client (RFC 9112)
