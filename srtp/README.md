<!-- SPDX-FileCopyrightText: 2026 Andrii Co. -->
<!-- SPDX-License-Identifier: PolyForm-Small-Business-1.0.0 -->
<!-- Made by tools/segments/readmes.py from the crate's source. Don't edit here: change the source and run it again. -->

<a href="https://segments.rs"><img src="https://segments.rs/logo.png" align="right" width="72" height="72" alt="segments.rs"></a>

# srtp

SRTP and SRTCP (RFC 3711), with the AEAD AES-GCM profiles (RFC 7714), sans IO: the media protection that DTLS-SRTP (RFC 5764) keys.

Four profiles: SRTP_AES128_CM_HMAC_SHA1_80, which WebRTC requires (RFC 8827), and _32, SRTP_AEAD_AES_128_GCM and SRTP_AEAD_AES_256_GCM. - `Keys::derive` makes the session keys from a master key and salt with RFC 3711's KDF (section 4.3, the AES-CM PRF, a key derivation rate of 0), AES-256 for AEAD_AES_256_GCM (RFC 6188); the 12-byte salt of the GCM profiles is taken as the KDF's 14-byte salt with two zero bytes after it, as libsrtp does.

- Package: <https://segments.rs/s/srtp>
- Specs: [RFC 3711](https://qed.re/rfc/#3711), [RFC 7714](https://qed.re/rfc/#7714), [RFC 3550](https://qed.re/rfc/#3550), [RFC 5761](https://qed.re/rfc/#5761), [RFC 5764](https://qed.re/rfc/#5764), [RFC 6188](https://qed.re/rfc/#6188), [RFC 7983](https://qed.re/rfc/#7983), [RFC 8827](https://qed.re/rfc/#8827)
- Targets: `//srtp:srtp`

## Use it

With [seg](https://segments.rs/learn/seg.md) (it comes with the [installer](https://segments.rs/install)), in your project's folder, where `MODULE.bazel` is:

```sh
seg add srtp
```

## See also

- [replay_window](https://segments.rs/s/replay_window) — which packet numbers are new, for DTLS, SRTP and IPsec
- [aes](https://segments.rs/s/aes) — AES-GCM, AES-CBC and AES key wrap
- [sha1](https://segments.rs/s/sha1) — SHA-1 and HMAC-SHA1
- [dtls_client](https://segments.rs/s/dtls_client) — a DTLS 1.3 client (RFC 9147)
- [dtls_record](https://segments.rs/s/dtls_record) — the DTLS 1.3 record layer
- [dtls_server](https://segments.rs/s/dtls_server) — a DTLS 1.3 server (RFC 9147)
- [dtls_handshake](https://segments.rs/s/dtls_handshake) — DTLS 1.3 handshake transport
- [dtls_identity](https://segments.rs/s/dtls_identity) — DTLS 1.3 peer authentication
- [dtls_pair](https://segments.rs/s/dtls_pair) — a DTLS 1.3 client and server test
- [dtls_tunnel](https://segments.rs/s/dtls_tunnel) — IP tunnel frames over DTLS 1.3
- [rattle_dtls_echo](https://segments.rs/s/rattle_dtls_echo) — a DTLS 1.3 echo server
