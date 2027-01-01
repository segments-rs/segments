<!-- SPDX-FileCopyrightText: 2026 Andrii Co. -->
<!-- SPDX-License-Identifier: PolyForm-Small-Business-1.0.0 -->
<!-- Made by tools/segments/readmes.py from the crate's source. Don't edit here: change the source and run it again. -->

<a href="https://segments.rs"><img src="https://segments.rs/logo.png" align="right" width="72" height="72" alt="segments.rs"></a>

# rattle_web_acme

rattle_web_acme: renews Rattle Web's certificate by ACME (RFC 8555), all in Rattle.

A systemd timer runs it; each run checks the certificate in `tls/chain.der` and, when it has fewer than `renew_days` left or lacks one of the configured names, orders a new one for a new P-256 key and every name, answering each name's HTTP-01 challenge with a file under the webroot that the port-80 server serves. The new key and chain replace the old by rename, and the HTTPS server reads them from the next connection on. Its settings can come from whoever starts it, as descriptor 3: rexecd's `files`, or systemd's `OpenFile=`.

- Package: <https://segments.rs/s/rattle_web_acme>
- Specs: [RFC 5915](https://qed.re/rfc/#5915), [RFC 8555](https://qed.re/rfc/#8555), [RFC 9110](https://qed.re/rfc/#9110)
- Targets: `//acme/renew:rattle_web_acme`

## Run it

`seg` adds libraries only — how to run it is on [its page](https://segments.rs/s/rattle_web_acme).

## See also

- [acme_protocol](https://segments.rs/s/acme_protocol) — ACME messages (RFC 8555)
- [base64](https://segments.rs/s/base64) — Base64url and PEM decoding
- [json](https://segments.rs/s/json) — strict JSON, reading and writing (RFC 8259)
- [p256](https://segments.rs/s/p256) — P-256 ECDSA signing and ECDH
- [http_client](https://segments.rs/s/http_client) — an HTTP/1.1 client (RFC 9112)
- [dns](https://segments.rs/s/dns) — a DNS stub resolver's messages
- [tls_client](https://segments.rs/s/tls_client) — a TLS 1.3 client (RFC 8446)
- [tls_vouch](https://segments.rs/s/tls_vouch) — lets the trust bundle judge the server of a TLS connection
- [bundle](https://segments.rs/s/bundle) — which authorities to trust, for what, and which are blocked
- [carried](https://segments.rs/s/carried) — the trust bundle itself, for programs to carry
- [x509](https://segments.rs/s/x509) — X.509 certificate checking (RFC 5280)
- [mailsend](https://segments.rs/s/mailsend) — writes a mail, signs it with DKIM, and sends it
