<!-- SPDX-FileCopyrightText: 2026 Andrii Co. -->
<!-- SPDX-License-Identifier: PolyForm-Small-Business-1.0.0 -->
<!-- Made by tools/segments/readmes.py from the crate's source. Don't edit here: change the source and run it again. -->

<a href="https://segments.rs"><img src="https://segments.rs/logo.png" align="right" width="72" height="72" alt="segments.rs"></a>

# web_settings

What the settings of our web servers have in common: a site's names (`Names` in proto/re/qed/servers/v1/settings.proto), written as the rules that `//http/route` knows.

So a server has the names in one form, whether they came from a file or from rexecd.

- Package: <https://segments.rs/s/web_settings>
- Targets: `//http/settings:web_settings`

## Use it

With [seg](https://segments.rs/learn/seg.md) (it comes with the [installer](https://segments.rs/install)), in your project's folder, where `MODULE.bazel` is:

```sh
seg add web_settings
```

## See also

- [host_route](https://segments.rs/s/host_route) — host name routing for a website
- [settings](https://segments.rs/s/settings) — the settings that rexecd gives a program, without a heap
- [http_head](https://segments.rs/s/http_head) — HTTP/1.1 request heads
- [svcb](https://segments.rs/s/svcb) — SVCB and HTTPS records for a client: where to connect
- [client_policy](https://segments.rs/s/client_policy) — Redirect rules for clients
- [client_url](https://segments.rs/s/client_url) — URLs for clients (RFC 3986)
- [file_cache](https://segments.rs/s/file_cache) — which files a server keeps in memory
- [git_https](https://segments.rs/s/git_https) — git fetch and push over HTTPS
- [http2_server](https://segments.rs/s/http2_server) — an HTTP/2 server (RFC 9113)
- [http3](https://segments.rs/s/http3) — an HTTP/3 server (RFC 9114)
- [http_client](https://segments.rs/s/http_client) — an HTTP/1.1 client (RFC 9112)
- [http_form](https://segments.rs/s/http_form) — form bodies, application/x-www-form-urlencoded
