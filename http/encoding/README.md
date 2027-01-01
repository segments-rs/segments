<!-- SPDX-FileCopyrightText: 2026 Andrii Co. -->
<!-- SPDX-License-Identifier: PolyForm-Small-Business-1.0.0 -->
<!-- Made by tools/segments/readmes.py from the crate's source. Don't edit here: change the source and run it again. -->

<a href="https://segments.rs"><img src="https://segments.rs/logo.png" align="right" width="72" height="72" alt="segments.rs"></a>

# content_encoding

Which content coding of a file a client gets (RFC 9110 section 12.5.3, RFC 9842).

The site is compressed ahead of time (`tools/segments/encode.py`): beside the text file `F` stands `.enc/F.enc`, which holds `F` in up to eight codings behind a table of `TABLE` bytes. `container_of` gives that file's path, and `choose` picks a coding from the table for a request. The contract of `choose` says that a coding is sent only to a client whose Accept-Encoding holds its name; one that needs the site's dictionary only to a client whose Available-Dictionary holds that dictionary's hash; and that the bytes sent lie within the file, whatever its table says.

- Package: <https://segments.rs/s/content_encoding>
- Specs: [RFC 9842](https://qed.re/rfc/#9842), [RFC 9110](https://qed.re/rfc/#9110)
- Targets: `//http/encoding:content_encoding`

## Use it

With [seg](https://segments.rs/learn/seg.md) (it comes with the [installer](https://segments.rs/install)), in your project's folder, where `MODULE.bazel` is:

```sh
seg add content_encoding
```

## See also

- [http_form](https://segments.rs/s/http_form) — form bodies, application/x-www-form-urlencoded
- [static_path](https://segments.rs/s/static_path) — request targets to safe file paths
- [canonical_link](https://segments.rs/s/canonical_link) — Link headers for pages
- [client_input](https://segments.rs/s/client_input) — Inputs and secrets for clients
- [client_messages](https://segments.rs/s/client_messages) — Protobuf messages one after another, for clients
- [cloud_secrets](https://segments.rs/s/cloud_secrets) — secrets from Google, AWS, OpenBao and Vault
- [file_cache](https://segments.rs/s/file_cache) — which files a server keeps in memory
- [host_route](https://segments.rs/s/host_route) — host name routing for a website
- [http2_server](https://segments.rs/s/http2_server) — an HTTP/2 server (RFC 9113)
- [http_head](https://segments.rs/s/http_head) — HTTP/1.1 request heads
- [http_range](https://segments.rs/s/http_range) — HTTP range requests
- [http_reader](https://segments.rs/s/http_reader) — HTTP/1.1 responses of any length (RFC 9112)
