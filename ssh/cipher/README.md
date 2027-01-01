<!-- SPDX-FileCopyrightText: 2026 Andrii Co. -->
<!-- SPDX-License-Identifier: PolyForm-Small-Business-1.0.0 -->
<!-- Made by tools/segments/readmes.py from the crate's source. Don't edit here: change the source and run it again. -->

<a href="https://segments.rs"><img src="https://segments.rs/logo.png" align="right" width="72" height="72" alt="segments.rs"></a>

# ssh_cipher

SSH's binary packets (RFC 4253 section 6): one direction of a connection, which seals packets or opens them.

| Cipher | From | |---|---| | `chacha20-poly1305@openssh.com` | OpenSSH | | `aes256-gcm@openssh.com`, `aes128-gcm@openssh.com` | RFC 5647, with OpenSSH's names | | `aes256-ctr` and `aes128-ctr`, with `hmac-sha2-256-etm@openssh.com` or `hmac-sha2-512-etm@openssh.com` | RFC 4344, RFC 6668, OpenSSH | Each of them checks a packet before any of it is decrypted, but for the length in front, which says how much to read. Older ciphers, which decrypt first or have no MAC of the encrypted text, aren't here: every server of the last ten years has one of these.

- Package: <https://segments.rs/s/ssh_cipher>
- Specs: [RFC 4253](https://qed.re/rfc/#4253), [RFC 4344](https://qed.re/rfc/#4344), [RFC 5647](https://qed.re/rfc/#5647), [RFC 6668](https://qed.re/rfc/#6668)
- Targets: `//ssh/cipher:ssh_cipher`

## Use it

With [seg](https://segments.rs/learn/seg.md) (it comes with the [installer](https://segments.rs/install)), in your project's folder, where `MODULE.bazel` is:

```sh
seg add ssh_cipher
```

## See also

- [aes](https://segments.rs/s/aes) — AES-GCM, AES-CBC and AES key wrap
- [chacha20poly1305](https://segments.rs/s/chacha20poly1305) — ChaCha20-Poly1305 AEAD (RFC 8439)
- [hashes](https://segments.rs/s/hashes) — SHA-1, SHA-2 and SHA-3 by name, with HMAC
- [ssh_wire](https://segments.rs/s/ssh_wire) — SSH's strings and numbers
- [esp](https://segments.rs/s/esp) — the packets of an IPsec tunnel, with AES-GCM (RFC 4303 and 4106)
- [aggfrag](https://segments.rs/s/aggfrag) — packets joined, cut and padded to one size, for IP-TFS (RFC 9347)
- [git_ssh](https://segments.rs/s/git_ssh) — git fetch and push over SSH
- [ipwire](https://segments.rs/s/ipwire) — IP, ICMP, UDP and TCP headers and checksums, for ping and traceroute
- [mqtt_wire](https://segments.rs/s/mqtt_wire) — MQTT's packets, versions 3.1.1 and 5.0
- [path_mtu](https://segments.rs/s/path_mtu) — path MTU discovery with probes, for TCP, QUIC and tunnels
- [ssh_client](https://segments.rs/s/ssh_client) — an SSH client that runs commands and reaches further hosts
- [ssh_config](https://segments.rs/s/ssh_config) — what ~/.ssh/config says of a host
