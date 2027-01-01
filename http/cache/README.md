<!-- SPDX-FileCopyrightText: 2026 Andrii Co. -->
<!-- SPDX-License-Identifier: PolyForm-Small-Business-1.0.0 -->
<!-- Made by tools/segments/readmes.py from the crate's source. Don't edit here: change the source and run it again. -->

<a href="https://segments.rs"><img src="https://segments.rs/logo.png" align="right" width="72" height="72" alt="segments.rs"></a>

# http_cache

What lets a browser or a crawler keep a response, and ask cheaply whether it is still good.

`tag` makes a file's strong entity tag from when it last changed, to the nanosecond, and its size. That is sound while a file is only ever replaced by one with its own time, as `deploy/segments-rs/publish.sh` does; it needs no read of the file, and both servers give the same one. `matches` says whether an If-None-Match names it, and is proved to be `specs.matches`: a wrong yes would leave a reader with an old page.

- Package: <https://segments.rs/s/http_cache>
- Specs: [RFC 9110](https://qed.re/rfc/#9110), [RFC 9111](https://qed.re/rfc/#9111)
- Targets: `//http/cache:http_cache`

## Use it

With [seg](https://segments.rs/learn/seg.md) (it comes with the [installer](https://segments.rs/install)), in your project's folder, where `MODULE.bazel` is:

```sh
seg add http_cache
```

## See also

- [byte_search](https://segments.rs/s/byte_search) — finds bytes in other bytes
- [client_input](https://segments.rs/s/client_input) — Inputs and secrets for clients
- [client_policy](https://segments.rs/s/client_policy) — Redirect rules for clients
- [client_range](https://segments.rs/s/client_range) — Byte ranges for clients (RFC 9110)
- [http_head](https://segments.rs/s/http_head) — HTTP/1.1 request heads
- [http_parse](https://segments.rs/s/http_parse) — an HTTP/1.1 request parser
- [http_range](https://segments.rs/s/http_range) — HTTP range requests
- [http_client](https://segments.rs/s/http_client) — an HTTP/1.1 client (RFC 9112)
- [canonical_link](https://segments.rs/s/canonical_link) — Link headers for pages
- [client_https](https://segments.rs/s/client_https) — HTTPS requests and DNS queries from a program
- [client_output](https://segments.rs/s/client_output) — Exit codes and safe terminal output for clients
- [file_cache](https://segments.rs/s/file_cache) — which files a server keeps in memory
