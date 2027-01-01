<!-- SPDX-FileCopyrightText: 2026 Andrii Co. -->
<!-- SPDX-License-Identifier: PolyForm-Small-Business-1.0.0 -->
<!-- Made by tools/segments/readmes.py from the crate's source. Don't edit here: change the source and run it again. -->

<a href="https://segments.rs"><img src="https://segments.rs/logo.png" align="right" width="72" height="72" alt="segments.rs"></a>

# file_cache

The book of a server's files in memory: which file each entry holds, how many responses are sending it, and which one to drop when room is needed (docs/QUIC_MEMORY.md, M1).

The bytes are the caller's, kept beside the table: this crate says when they may be used and when they may go. - A file is known by its `Key`: device, inode, size, modification and change time, as `fstat` gives them. A file that was replaced or written to has another key, so what is held of the old one is never sent for the new one.

- Package: <https://segments.rs/s/file_cache>
- Targets: `//http/filecache:file_cache`

## Use it

With [seg](https://segments.rs/learn/seg.md) (it comes with the [installer](https://segments.rs/install)), in your project's folder, where `MODULE.bazel` is:

```sh
seg add file_cache
```

## See also

- [static_path](https://segments.rs/s/static_path) — request targets to safe file paths
- [client_https](https://segments.rs/s/client_https) — HTTPS requests and DNS queries from a program
- [client_input](https://segments.rs/s/client_input) — Inputs and secrets for clients
- [client_messages](https://segments.rs/s/client_messages) — Protobuf messages one after another, for clients
- [client_policy](https://segments.rs/s/client_policy) — Redirect rules for clients
- [client_range](https://segments.rs/s/client_range) — Byte ranges for clients (RFC 9110)
- [content_encoding](https://segments.rs/s/content_encoding) — Accept-Encoding negotiation
- [date_calc_format](https://segments.rs/s/date_calc_format) — calendar arithmetic and HTTP dates
- [git_https](https://segments.rs/s/git_https) — git fetch and push over HTTPS
- [http2_server](https://segments.rs/s/http2_server) — an HTTP/2 server (RFC 9113)
- [http3](https://segments.rs/s/http3) — an HTTP/3 server (RFC 9114)
- [http_cache](https://segments.rs/s/http_cache) — Cache-Control and ETag
