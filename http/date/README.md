<!-- SPDX-FileCopyrightText: 2026 Andrii Co. -->
<!-- SPDX-License-Identifier: PolyForm-Small-Business-1.0.0 -->
<!-- Made by tools/segments/readmes.py from the crate's source. Don't edit here: change the source and run it again. -->

<a href="https://segments.rs"><img src="https://segments.rs/logo.png" align="right" width="72" height="72" alt="segments.rs"></a>

# http_date

HTTP dates in IMF-fixdate, as RFC 9110 section 5.6.7 has them: `Sun, 06 Nov 1994 08:49:37 GMT`.

Seconds count from 1970-01-01 in UTC and leap seconds don't exist, as in POSIX time. Years run from 1970 to 9999. The calendar walks year by year and month by month, which takes about 60 steps for a date now and keeps every step free of overflow.

- Package: <https://segments.rs/s/http_date>
- Specs: [RFC 9110](https://qed.re/rfc/#9110)
- Targets: `//http/date:http_date`

## Use it

With [seg](https://segments.rs/learn/seg.md) (it comes with the [installer](https://segments.rs/install)), in your project's folder, where `MODULE.bazel` is:

```sh
seg add http_date
```

## See also

- [date_calc_format](https://segments.rs/s/date_calc_format) — calendar arithmetic and HTTP dates
- [http_parse](https://segments.rs/s/http_parse) — an HTTP/1.1 request parser
- [client_policy](https://segments.rs/s/client_policy) — Redirect rules for clients
- [client_url](https://segments.rs/s/client_url) — URLs for clients (RFC 3986)
- [hpack](https://segments.rs/s/hpack) — HTTP/2 header compression (RFC 7541)
- [http2_client](https://segments.rs/s/http2_client) — an HTTP/2 client connection (RFC 9113)
- [http2_server](https://segments.rs/s/http2_server) — an HTTP/2 server (RFC 9113)
- [http3](https://segments.rs/s/http3) — an HTTP/3 server (RFC 9114)
- [http3_head](https://segments.rs/s/http3_head) — the head of an HTTP/3 response
- [http_cache](https://segments.rs/s/http_cache) — Cache-Control and ETag
- [http_client](https://segments.rs/s/http_client) — an HTTP/1.1 client (RFC 9112)
- [http_form](https://segments.rs/s/http_form) — form bodies, application/x-www-form-urlencoded
