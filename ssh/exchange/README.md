<!-- SPDX-FileCopyrightText: 2026 Andrii Co. -->
<!-- SPDX-License-Identifier: PolyForm-Small-Business-1.0.0 -->
<!-- Made by tools/segments/readmes.py from the crate's source. Don't edit here: change the source and run it again. -->

<a href="https://segments.rs"><img src="https://segments.rs/logo.png" align="right" width="72" height="72" alt="segments.rs"></a>

# ssh_exchange

What both sides of SSH's key exchange do (RFC 4253 section 7): the lists of algorithms and the choice from them, the shared secret, and the keys that come from it.

`ssh_transport` is the client's side on top of it, and `ssh_server_transport` the server's. | | | |---|---| | Key exchange | `mlkem768x25519-sha256`, `curve25519-sha256`, `ecdh-sha2-nistp256`, `-nistp384`, `-nistp521` | | Packets | what `ssh_cipher` has; no compression | Finite-field groups, with fixed or exchanged primes, aren't here, and neither is anything with SHA-1. What is proved is that nothing here panics or fails to end.

- Package: <https://segments.rs/s/ssh_exchange>
- Specs: [RFC 4253](https://qed.re/rfc/#4253), [RFC 5656](https://qed.re/rfc/#5656), [RFC 8731](https://qed.re/rfc/#8731), [RFC 10042](https://qed.re/rfc/#10042)
- Targets: `//ssh/exchange:ssh_exchange`

## Use it

With [seg](https://segments.rs/learn/seg.md) (it comes with the [installer](https://segments.rs/install)), in your project's folder, where `MODULE.bazel` is:

```sh
seg add ssh_exchange
```

## See also

- [chacha20poly1305](https://segments.rs/s/chacha20poly1305) — ChaCha20-Poly1305 AEAD (RFC 8439)
- [ecdsa](https://segments.rs/s/ecdsa) — ECDSA on NIST's and Brainpool's curves
- [hashes](https://segments.rs/s/hashes) — SHA-1, SHA-2 and SHA-3 by name, with HMAC
- [mlkem](https://segments.rs/s/mlkem) — ML-KEM key encapsulation (FIPS 203)
- [x25519](https://segments.rs/s/x25519) — X25519 key exchange (RFC 7748)
- [ssh_cipher](https://segments.rs/s/ssh_cipher) — SSH's packets and their ciphers
- [ssh_wire](https://segments.rs/s/ssh_wire) — SSH's strings and numbers
- [ike](https://segments.rs/s/ike) — keys for an IPsec tunnel, agreed on with the other end (IKEv2)
- [ssh_client](https://segments.rs/s/ssh_client) — an SSH client that runs commands and reaches further hosts
- [ssh_identity](https://segments.rs/s/ssh_identity) — SSH private keys and ssh-agent
- [ssh_keys](https://segments.rs/s/ssh_keys) — SSH host keys, known_hosts and SSHFP
- [ssh_server](https://segments.rs/s/ssh_server) — an SSH server that lets listed keys run lines
