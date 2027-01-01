<!-- SPDX-FileCopyrightText: 2026 Andrii Co. -->
<!-- SPDX-License-Identifier: PolyForm-Small-Business-1.0.0 -->
<!-- Made by tools/segments/readmes.py from the crate's source. Don't edit here: change the source and run it again. -->

<a href="https://segments.rs"><img src="https://segments.rs/logo.png" align="right" width="72" height="72" alt="segments.rs"></a>

# seg

seg adds packages of segments.rs to a project, and checks the ones that it uses.

seg add rsa                       # the newest version, for the project's only target seg add --to server:main rsa      # for the target main of server/BUILD.bazel seg remove rsa seg upgrade --dry-run             # what would move to a newer version, and what that would lose seg check seg tree seg info rsa seg search tls client seg verify rattle-2026.12.17-x86_64-linux.tar.gz seg help add Run it in the project's folder. `seg add` says what the registry says of a package, writes its `bazel_dep` into MODULE.bazel and its label into the target's `deps`.

- Package: <https://segments.rs/s/seg>
- Targets: `//cli/seg:seg`

## Run it

`seg` adds libraries only — how to run it is on [its page](https://segments.rs/s/seg).

## See also

- [der](https://segments.rs/s/der) — ASN.1 DER reading and writing (X.690)
- [args](https://segments.rs/s/args) — command-line argument parsing
- [bazelfile](https://segments.rs/s/bazelfile) — reads and edits Bazel's files for seg
- [segpage](https://segments.rs/s/segpage) — reads the registry's pages for seg
- [signedlist](https://segments.rs/s/signedlist) — checks the signed list of segments.rs
- [json](https://segments.rs/s/json) — strict JSON, reading and writing (RFC 8259)
- [sha256](https://segments.rs/s/sha256) — SHA-256, HMAC and HKDF
- [dns](https://segments.rs/s/dns) — a DNS stub resolver's messages
- [tls_client](https://segments.rs/s/tls_client) — a TLS 1.3 client (RFC 8446)
- [authd](https://segments.rs/s/authd) — an authoritative DNS server
- [extend](https://segments.rs/s/extend) — adds time stamps and evidence to signatures
- [mailsend](https://segments.rs/s/mailsend) — writes a mail, signs it with DKIM, and sends it
