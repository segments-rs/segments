<!-- SPDX-FileCopyrightText: 2026 Andrii Co. -->
<!-- SPDX-License-Identifier: PolyForm-Small-Business-1.0.0 -->
<!-- Made by tools/segments/readmes.py from the crate's source. Don't edit here: change the source and run it again. -->

<a href="https://segments.rs"><img src="https://segments.rs/logo.png" align="right" width="72" height="72" alt="segments.rs"></a>

# dtls_identity

How a DTLS 1.3 peer proves who it is (RFC 8446 sections 4.4.2 and 4.4.3, as RFC 9147 keeps them): the peer's Certificate message checked by `x509` to a trust anchor, for a name, or, for a raw public key (RFC 7250), as the one P-256 SubjectPublicKeyInfo it carries; and the content a CertificateVerify signs, which differs between server and client only in its context string.

- Package: <https://segments.rs/s/dtls_identity>
- Specs: [RFC 7250](https://qed.re/rfc/#7250), [RFC 8446](https://qed.re/rfc/#8446), [RFC 9147](https://qed.re/rfc/#9147)
- Targets: `//dtls/identity:dtls_identity`

## Use it

With [seg](https://segments.rs/learn/seg.md) (it comes with the [installer](https://segments.rs/install)), in your project's folder, where `MODULE.bazel` is:

```sh
seg add dtls_identity
```

## See also

- [x509](https://segments.rs/s/x509) — X.509 certificate checking (RFC 5280)
- [dtls_client](https://segments.rs/s/dtls_client) — a DTLS 1.3 client (RFC 9147)
- [dtls_handshake](https://segments.rs/s/dtls_handshake) — DTLS 1.3 handshake transport
- [dtls_pair](https://segments.rs/s/dtls_pair) — a DTLS 1.3 client and server test
- [dtls_record](https://segments.rs/s/dtls_record) — the DTLS 1.3 record layer
- [dtls_server](https://segments.rs/s/dtls_server) — a DTLS 1.3 server (RFC 9147)
- [dtls_tunnel](https://segments.rs/s/dtls_tunnel) — IP tunnel frames over DTLS 1.3
- [rattle_dtls_echo](https://segments.rs/s/rattle_dtls_echo) — a DTLS 1.3 echo server
- [srtp](https://segments.rs/s/srtp) — SRTP and SRTCP (RFC 3711)
