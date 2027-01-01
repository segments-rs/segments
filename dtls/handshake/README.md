<!-- SPDX-FileCopyrightText: 2026 Andrii Co. -->
<!-- SPDX-License-Identifier: PolyForm-Small-Business-1.0.0 -->
<!-- Made by tools/segments/readmes.py from the crate's source. Don't edit here: change the source and run it again. -->

<a href="https://segments.rs"><img src="https://segments.rs/logo.png" align="right" width="72" height="72" alt="segments.rs"></a>

# dtls_handshake

DTLS 1.3's handshake transport (RFC 9147 sections 5 and 7), sans IO: how handshake messages cross a network that loses, reorders and duplicates datagrams.

- A handshake message travels as fragments, each with a 12-byte header (section 5.2): type, length, message_seq, fragment_offset and fragment_length. `write_fragment` writes one; `Reassembly` takes fragments of the next expected message in any order, overlapping or repeated, and gives the whole message with a TLS-1.3-style 4-byte header, which is what the transcript hashes (section 5.2). - The peer acknowledges records with ACKs (content type 26, section 7): a list of (epoch, sequence number).

- Package: <https://segments.rs/s/dtls_handshake>
- Specs: [RFC 9147](https://qed.re/rfc/#9147)
- Targets: `//dtls/handshake:dtls_handshake`

## Use it

With [seg](https://segments.rs/learn/seg.md) (it comes with the [installer](https://segments.rs/install)), in your project's folder, where `MODULE.bazel` is:

```sh
seg add dtls_handshake
```

## See also

- [sha256](https://segments.rs/s/sha256) — SHA-256, HMAC and HKDF
- [dtls_client](https://segments.rs/s/dtls_client) — a DTLS 1.3 client (RFC 9147)
- [dtls_record](https://segments.rs/s/dtls_record) — the DTLS 1.3 record layer
- [dtls_server](https://segments.rs/s/dtls_server) — a DTLS 1.3 server (RFC 9147)
- [dtls_tunnel](https://segments.rs/s/dtls_tunnel) — IP tunnel frames over DTLS 1.3
- [dtls_identity](https://segments.rs/s/dtls_identity) — DTLS 1.3 peer authentication
- [dtls_pair](https://segments.rs/s/dtls_pair) — a DTLS 1.3 client and server test
- [rattle_dtls_echo](https://segments.rs/s/rattle_dtls_echo) — a DTLS 1.3 echo server
- [srtp](https://segments.rs/s/srtp) — SRTP and SRTCP (RFC 3711)
