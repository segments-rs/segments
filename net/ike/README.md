<!-- SPDX-FileCopyrightText: 2026 Andrii Co. -->
<!-- SPDX-License-Identifier: PolyForm-Small-Business-1.0.0 -->
<!-- Made by tools/segments/readmes.py from the crate's source. Don't edit here: change the source and run it again. -->

<a href="https://segments.rs"><img src="https://segments.rs/logo.png" align="right" width="72" height="72" alt="segments.rs"></a>

# ike

IKEv2 (RFC 7296), as much of it as one tunnel between two ends needs: they show each other that both know a secret, and agree on keys for ESP, and on new ones from time to time.

An `Agent` does no IO and reads no clock. Its owner gives it random bytes (`feed`), the messages that came (`receive`) and the time (`tick`), sends what it puts into a `Message`, and does what the `Event` says. There is one set of algorithms: X25519, AES-256-GCM with tags of 16 bytes, and HMAC-SHA-256.

- Package: <https://segments.rs/s/ike>
- Specs: [RFC 5282](https://qed.re/rfc/#5282), [RFC 7296](https://qed.re/rfc/#7296), [RFC 4303](https://qed.re/rfc/#4303), [RFC 5869](https://qed.re/rfc/5869/), [RFC 9347](https://qed.re/rfc/#9347)
- Targets: `//net/ike:ike`

## Use it

With [seg](https://segments.rs/learn/seg.md) (it comes with the [installer](https://segments.rs/install)), in your project's folder, where `MODULE.bazel` is:

```sh
seg add ike
```

## See also

- [aes](https://segments.rs/s/aes) — AES-GCM, AES-CBC and AES key wrap
- [sha256](https://segments.rs/s/sha256) — SHA-256, HMAC and HKDF
- [x25519](https://segments.rs/s/x25519) — X25519 key exchange (RFC 7748)
- [iptfsd](https://segments.rs/s/iptfsd) — a tunnel that hides how much goes through it, and when
- [esp](https://segments.rs/s/esp) — the packets of an IPsec tunnel, with AES-GCM (RFC 4303 and 4106)
- [ssh_exchange](https://segments.rs/s/ssh_exchange) — how two sides of SSH agree on algorithms and keys
- [path_mtu](https://segments.rs/s/path_mtu) — path MTU discovery with probes, for TCP, QUIC and tunnels
- [ssh_client](https://segments.rs/s/ssh_client) — an SSH client that runs commands and reaches further hosts
- [ssh_identity](https://segments.rs/s/ssh_identity) — SSH private keys and ssh-agent
- [ssh_keys](https://segments.rs/s/ssh_keys) — SSH host keys, known_hosts and SSHFP
- [ssh_server](https://segments.rs/s/ssh_server) — an SSH server that lets listed keys run lines
- [aggfrag](https://segments.rs/s/aggfrag) — packets joined, cut and padded to one size, for IP-TFS (RFC 9347)
