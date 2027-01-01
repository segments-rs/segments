<!-- SPDX-FileCopyrightText: 2026 Andrii Co. -->
<!-- SPDX-License-Identifier: PolyForm-Small-Business-1.0.0 -->
<!-- Made by tools/segments/readmes.py from the crate's source. Don't edit here: change the source and run it again. -->

<a href="https://segments.rs"><img src="https://segments.rs/logo.png" align="right" width="72" height="72" alt="segments.rs"></a>

# tls_clients

Which clients a server lets in that asks for certificates.

That the authority signed the certificate is checked elsewhere (`x509::verify_client_cnsa`), and isn't enough: the authority signs one for every service, and a stolen key's certificate stays signed. - **By name:** the rules are lines `allow=NAME`. A client gets in if a dNSName in its certificate's subjectAltName is NAME, in any case and whole: no wildcard counts, on either side.

- Package: <https://segments.rs/s/tls_clients>
- Targets: `//tls/clients:tls_clients`

## Use it

With [seg](https://segments.rs/learn/seg.md) (it comes with the [installer](https://segments.rs/install)), in your project's folder, where `MODULE.bazel` is:

```sh
seg add tls_clients
```

## See also

- [der](https://segments.rs/s/der) — ASN.1 DER reading and writing (X.690)
- [mldsa](https://segments.rs/s/mldsa) — ML-DSA signatures (FIPS 204)
- [http_head](https://segments.rs/s/http_head) — HTTP/1.1 request heads
- [certificate](https://segments.rs/s/certificate) — X.509 certificates for document signatures (RFC 5280)
- [crl](https://segments.rs/s/crl) — certificate revocation lists (RFC 5280)
- [tls_client](https://segments.rs/s/tls_client) — a TLS 1.3 client (RFC 8446)
- [tls_vouch](https://segments.rs/s/tls_vouch) — lets the trust bundle judge the server of a TLS connection
- [keyholderd](https://segments.rs/s/keyholderd) — signs for TLS servers, which then have no key
- [tls_identity](https://segments.rs/s/tls_identity) — TLS keys and certificate chains from PEM files
- [tls_keyholder](https://segments.rs/s/tls_keyholder) — TLS signatures from a process that has the key
- [tls_schedule](https://segments.rs/s/tls_schedule) — the TLS 1.3 key schedule
- [tls_server](https://segments.rs/s/tls_server) — a TLS 1.3 server (RFC 8446)
