<!-- SPDX-FileCopyrightText: 2026 Andrii Co. -->
<!-- SPDX-License-Identifier: PolyForm-Small-Business-1.0.0 -->
<!-- Made by tools/segments/readmes.py from the crate's source. Don't edit here: change the source and run it again. -->

<a href="https://segments.rs"><img src="https://segments.rs/logo.png" align="right" width="72" height="72" alt="segments.rs"></a>

# client_policy

What a client does when a server answers with a redirect (RFC 9110 section 15.4): whether it goes on, to which URL, with which method, and whether credentials may go along.

It does no IO: the caller sends the requests. A `Trail` belongs to one request of the user's, and goes through all of its redirects. Proved of each one that `follow` allows: from an https URL it leads to an https URL, and from any other to http or https, never to `file:` or the like.

- Package: <https://segments.rs/s/client_policy>
- Specs: [RFC 9110](https://qed.re/rfc/#9110)
- Targets: `//client/policy:client_policy`

## Use it

With [seg](https://segments.rs/learn/seg.md) (it comes with the [installer](https://segments.rs/install)), in your project's folder, where `MODULE.bazel` is:

```sh
seg add client_policy
```

## See also

- [client_url](https://segments.rs/s/client_url) — URLs for clients (RFC 3986)
- [client_input](https://segments.rs/s/client_input) — Inputs and secrets for clients
- [client_range](https://segments.rs/s/client_range) — Byte ranges for clients (RFC 9110)
- [http_cache](https://segments.rs/s/http_cache) — Cache-Control and ETag
- [http_head](https://segments.rs/s/http_head) — HTTP/1.1 request heads
- [http_parse](https://segments.rs/s/http_parse) — an HTTP/1.1 request parser
- [http_range](https://segments.rs/s/http_range) — HTTP range requests
- [host_route](https://segments.rs/s/host_route) — host name routing for a website
- [date_calc_format](https://segments.rs/s/date_calc_format) — calendar arithmetic and HTTP dates
- [svcb](https://segments.rs/s/svcb) — SVCB and HTTPS records for a client: where to connect
- [client_output](https://segments.rs/s/client_output) — Exit codes and safe terminal output for clients
- [file_cache](https://segments.rs/s/file_cache) — which files a server keeps in memory
