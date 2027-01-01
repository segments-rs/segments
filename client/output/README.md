<!-- SPDX-FileCopyrightText: 2026 Andrii Co. -->
<!-- SPDX-License-Identifier: PolyForm-Small-Business-1.0.0 -->
<!-- Made by tools/segments/readmes.py from the crate's source. Don't edit here: change the source and run it again. -->

<a href="https://segments.rs"><img src="https://segments.rs/logo.png" align="right" width="72" height="72" alt="segments.rs"></a>

# client_output

How a client ends, and what a terminal may see of a server's bytes.

An `Outcome` has an exit code for scripts, with curl's number wherever curl has one, and says whether to try again. `Screen` shows text on a terminal and makes everything that a terminal would obey visible instead, so a response can't move the cursor, change the window's title or hide text. What is proved: the exit code is 0 only if all was done; whatever bytes a server sends, `Screen` writes only whole characters of UTF-8, none of them a control character but the tab and the line feed, and none that turns the direction of text; and a report is JSON.

- Package: <https://segments.rs/s/client_output>
- Specs: [RFC 3629](https://qed.re/rfc/#3629)
- Targets: `//client/output:client_output`

## Use it

With [seg](https://segments.rs/learn/seg.md) (it comes with the [installer](https://segments.rs/install)), in your project's folder, where `MODULE.bazel` is:

```sh
seg add client_output
```

## See also

- [json](https://segments.rs/s/json) — strict JSON, reading and writing (RFC 8259)
- [client_policy](https://segments.rs/s/client_policy) — Redirect rules for clients
- [date_calc_format](https://segments.rs/s/date_calc_format) — calendar arithmetic and HTTP dates
- [http_cache](https://segments.rs/s/http_cache) — Cache-Control and ETag
- [http_form](https://segments.rs/s/http_form) — form bodies, application/x-www-form-urlencoded
- [log_visitor](https://segments.rs/s/log_visitor) — safe access log lines
- [static_path](https://segments.rs/s/static_path) — request targets to safe file paths
- [aws_sigv4](https://segments.rs/s/aws_sigv4) — signing requests to AWS, Signature Version 4
- [canonical_link](https://segments.rs/s/canonical_link) — Link headers for pages
- [client_dns](https://segments.rs/s/client_dns) — DNS lookups by URL (RFC 4501)
- [client_https](https://segments.rs/s/client_https) — HTTPS requests and DNS queries from a program
- [client_input](https://segments.rs/s/client_input) — Inputs and secrets for clients
