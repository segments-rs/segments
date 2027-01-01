<!-- SPDX-FileCopyrightText: 2026 Andrii Co. -->
<!-- SPDX-License-Identifier: PolyForm-Small-Business-1.0.0 -->
<!-- Made by tools/segments/readmes.py from the crate's source. Don't edit here: change the source and run it again. -->

<a href="https://segments.rs"><img src="https://segments.rs/logo.png" align="right" width="72" height="72" alt="segments.rs"></a>

# ssh_identity

A user's private key for SSH: read from a file, and used to sign.

Also the messages of ssh-agent, in `agent`. | File | Keys | |---|---| | `OPENSSH PRIVATE KEY`, as ssh-keygen writes it | Ed25519, ECDSA on P-256, P-384 and P-521, RSA | | `PRIVATE KEY`, `RSA PRIVATE KEY`, `EC PRIVATE KEY` | the same | A file with a passphrase isn't read, since bcrypt isn't here: such a key can be used through the agent. RSA signs with SHA-256 or SHA-512, never SHA-1.

- Package: <https://segments.rs/s/ssh_identity>
- Targets: `//ssh/identity:ssh_identity`

## Use it

With [seg](https://segments.rs/learn/seg.md) (it comes with the [installer](https://segments.rs/install)), in your project's folder, where `MODULE.bazel` is:

```sh
seg add ssh_identity
```

## See also

- [pem](https://segments.rs/s/pem) — PEM reading and writing (RFC 7468)
- [ecdsa](https://segments.rs/s/ecdsa) — ECDSA on NIST's and Brainpool's curves
- [ed25519](https://segments.rs/s/ed25519) — Ed25519 signatures (RFC 8032)
- [hashes](https://segments.rs/s/hashes) — SHA-1, SHA-2 and SHA-3 by name, with HMAC
- [rsa](https://segments.rs/s/rsa) — RSA signatures (RFC 8017)
- [pkcs8](https://segments.rs/s/pkcs8) — private keys in PKCS#8
- [ssh_keys](https://segments.rs/s/ssh_keys) — SSH host keys, known_hosts and SSHFP
- [ssh_wire](https://segments.rs/s/ssh_wire) — SSH's strings and numbers
- [ssh_client](https://segments.rs/s/ssh_client) — an SSH client that runs commands and reaches further hosts
- [ssh_config](https://segments.rs/s/ssh_config) — what ~/.ssh/config says of a host
- [ssh_exchange](https://segments.rs/s/ssh_exchange) — how two sides of SSH agree on algorithms and keys
- [ssh_server](https://segments.rs/s/ssh_server) — an SSH server that lets listed keys run lines
