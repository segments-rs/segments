<!-- SPDX-FileCopyrightText: 2026 Andrii Co. -->
<!-- SPDX-License-Identifier: PolyForm-Small-Business-1.0.0 -->
<!-- Made by tools/segments/readmes.py from the crate's source. Don't edit here: change the source and run it again. -->

<a href="https://segments.rs"><img src="https://segments.rs/logo.png" align="right" width="72" height="72" alt="segments.rs"></a>

# ssh_keys

Whether an SSH server's key is the right one: by `known_hosts`, by a host certificate, by a fingerprint that the user gives, or by SSHFP records in DNS (RFC 4255).

Also the check of the key's signatures. `decide` puts together what the sources say. What is proved of it: a key that `known_hosts` revokes, or that is another than the one it lists, is always refused, whatever DNS or the settings say; and a key is accepted without a question only if `known_hosts` has it, an authority listed there certifies it, its fingerprint was given, or the settings trust DNS and DNSSEC proved a matching record.

- Package: <https://segments.rs/s/ssh_keys>
- Specs: [RFC 4255](https://qed.re/rfc/#4255), [RFC 4648](https://qed.re/rfc/#4648), [RFC 6594](https://qed.re/rfc/#6594), [RFC 7479](https://qed.re/rfc/#7479), [RFC 8332](https://qed.re/rfc/#8332)
- Targets: `//ssh/keys:ssh_keys`

## Use it

With [seg](https://segments.rs/learn/seg.md) (it comes with the [installer](https://segments.rs/install)), in your project's folder, where `MODULE.bazel` is:

```sh
seg add ssh_keys
```

## See also

- [ecdsa](https://segments.rs/s/ecdsa) — ECDSA on NIST's and Brainpool's curves
- [ed25519](https://segments.rs/s/ed25519) — Ed25519 signatures (RFC 8032)
- [hashes](https://segments.rs/s/hashes) — SHA-1, SHA-2 and SHA-3 by name, with HMAC
- [rsa](https://segments.rs/s/rsa) — RSA signatures (RFC 8017)
- [sha1](https://segments.rs/s/sha1) — SHA-1 and HMAC-SHA1
- [sha256](https://segments.rs/s/sha256) — SHA-256, HMAC and HKDF
- [ssh_wire](https://segments.rs/s/ssh_wire) — SSH's strings and numbers
- [ssh_dial](https://segments.rs/s/ssh_dial) — connections to SSH hosts, also over other hosts
- [ssh_server](https://segments.rs/s/ssh_server) — an SSH server that lets listed keys run lines
- [git_ssh](https://segments.rs/s/git_ssh) — git fetch and push over SSH
- [ssh_client](https://segments.rs/s/ssh_client) — an SSH client that runs commands and reaches further hosts
- [ssh_config](https://segments.rs/s/ssh_config) — what ~/.ssh/config says of a host
