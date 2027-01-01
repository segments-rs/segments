<!-- SPDX-FileCopyrightText: 2026 Andrii Co. -->
<!-- SPDX-License-Identifier: PolyForm-Small-Business-1.0.0 -->
<!-- Made by tools/segments/readmes.py from the crate's source. Don't edit here: change the source and run it again. -->

<a href="https://segments.rs"><img src="https://segments.rs/logo.png" align="right" width="72" height="72" alt="segments.rs"></a>

# static_path

The request-target to a relative path under the document root.

`map` decodes the path of an origin-form target and then checks what it decoded, so a check can't be dodged by an escape such as `%2e%2e`. Its contract says that every path it returns is a list of safe segments: none empty, `.` or `..`, and none holding a control, DEL, `/` or `\`. Opening the result with `openat2` and `RESOLVE_BENEATH` is the kernel's backstop for symbolic links, which no proof here covers.

- Package: <https://segments.rs/s/static_path>
- Targets: `//http/path:static_path`

## Use it

With [seg](https://segments.rs/learn/seg.md) (it comes with the [installer](https://segments.rs/install)), in your project's folder, where `MODULE.bazel` is:

```sh
seg add static_path
```

## See also

- [client_input](https://segments.rs/s/client_input) — Inputs and secrets for clients
- [client_url](https://segments.rs/s/client_url) — URLs for clients (RFC 3986)
- [content_encoding](https://segments.rs/s/content_encoding) — Accept-Encoding negotiation
- [file_cache](https://segments.rs/s/file_cache) — which files a server keeps in memory
- [http_client](https://segments.rs/s/http_client) — an HTTP/1.1 client (RFC 9112)
- [http_form](https://segments.rs/s/http_form) — form bodies, application/x-www-form-urlencoded
- [http_range](https://segments.rs/s/http_range) — HTTP range requests
- [canonical_link](https://segments.rs/s/canonical_link) — Link headers for pages
- [client_dns](https://segments.rs/s/client_dns) — DNS lookups by URL (RFC 4501)
- [client_https](https://segments.rs/s/client_https) — HTTPS requests and DNS queries from a program
- [client_messages](https://segments.rs/s/client_messages) — Protobuf messages one after another, for clients
- [client_output](https://segments.rs/s/client_output) — Exit codes and safe terminal output for clients
