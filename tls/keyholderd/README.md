<!-- SPDX-FileCopyrightText: 2026 Andrii Co. -->
<!-- SPDX-License-Identifier: PolyForm-Small-Business-1.0.0 -->
<!-- Made by tools/segments/readmes.py from the crate's source. Don't edit here: change the source and run it again. -->

<a href="https://segments.rs"><img src="https://segments.rs/logo.png" align="right" width="72" height="72" alt="segments.rs"></a>

# keyholderd

keyholderd holds the private keys of TLS servers, and signs their handshakes, so that no server has a key.

A server that faces the network is the program most likely to be broken into, and with its key gone, whoever has it can play the site until the certificate ends. Here the servers ask for each signature instead (`tls_keyholder` says how), and all that an intruder gets is what the server itself could do: answer for its site, for as long as they are in it. It is given everything open: a listening Unix socket of kind SOCK_SEQPACKET as fd 0, and the keys, in DER, as files from fd 3 on.

- Package: <https://segments.rs/s/keyholderd>
- Targets: `//tls/keyholderd:keyholderd`

## Run it

`seg` adds libraries only — how to run it is on [its page](https://segments.rs/s/keyholderd).

## See also

- [mldsa](https://segments.rs/s/mldsa) — ML-DSA signatures (FIPS 204)
- [p256](https://segments.rs/s/p256) — P-256 ECDSA signing and ECDH
- [tls_keyholder](https://segments.rs/s/tls_keyholder) — TLS signatures from a process that has the key
- [secretfetch](https://segments.rs/s/secretfetch) — fetches a server's keys from a cloud's secret manager
- [envelope](https://segments.rs/s/envelope) — encrypts files for the owners of certificates, and opens them
- [keyinfo](https://segments.rs/s/keyinfo) — a viewer for key files
- [rattle_web_h3](https://segments.rs/s/rattle_web_h3) — an HTTP/3 web server
- [sign](https://segments.rs/s/sign) — a signer for documents, .p7s
- [tls_client](https://segments.rs/s/tls_client) — a TLS 1.3 client (RFC 8446)
- [tls_identity](https://segments.rs/s/tls_identity) — TLS keys and certificate chains from PEM files
- [tls_server](https://segments.rs/s/tls_server) — a TLS 1.3 server (RFC 8446)
- [tls_vouch](https://segments.rs/s/tls_vouch) — lets the trust bundle judge the server of a TLS connection
