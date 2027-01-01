<!-- SPDX-FileCopyrightText: 2026 Andrii Co. -->
<!-- SPDX-License-Identifier: PolyForm-Small-Business-1.0.0 -->
<!-- Made by tools/segments/readmes.py from the crate's source. Don't edit here: change the source and run it again. -->

<a href="https://segments.rs"><img src="https://segments.rs/logo.png" align="right" width="72" height="72" alt="segments.rs"></a>

# tls_identity

A server's private keys and certificate chain, from the PEM files that other tools write to the DER that our servers read.

| Block | What becomes of it | |---|---| | `PRIVATE KEY`, `EC PRIVATE KEY`, `RSA PRIVATE KEY` | One of `keys` | | `CERTIFICATE` | The next part of `chain`, in the order of the file | | `EC PARAMETERS` | Skipped: OpenSSL writes it before a key that says the same | | `ENCRYPTED PRIVATE KEY`, and any other | The whole file is refused | So a key and its chain may be in one file or in two. Text around the blocks is skipped, as certbot and others write some.

- Package: <https://segments.rs/s/tls_identity>
- Targets: `//tls/identity:tls_identity`

## Use it

With [seg](https://segments.rs/learn/seg.md) (it comes with the [installer](https://segments.rs/install)), in your project's folder, where `MODULE.bazel` is:

```sh
seg add tls_identity
```

## See also

- [der](https://segments.rs/s/der) — ASN.1 DER reading and writing (X.690)
- [pem](https://segments.rs/s/pem) — PEM reading and writing (RFC 7468)
- [byte_search](https://segments.rs/s/byte_search) — finds bytes in other bytes
- [keyholderd](https://segments.rs/s/keyholderd) — signs for TLS servers, which then have no key
- [tls_client](https://segments.rs/s/tls_client) — a TLS 1.3 client (RFC 8446)
- [tls_vouch](https://segments.rs/s/tls_vouch) — lets the trust bundle judge the server of a TLS connection
- [tls_clients](https://segments.rs/s/tls_clients) — which clients a mutual-TLS server lets in
- [tls_keyholder](https://segments.rs/s/tls_keyholder) — TLS signatures from a process that has the key
- [tls_server](https://segments.rs/s/tls_server) — a TLS 1.3 server (RFC 8446)
- [tls_schedule](https://segments.rs/s/tls_schedule) — the TLS 1.3 key schedule
- [tls_wire](https://segments.rs/s/tls_wire) — TLS 1.3 handshake messages
