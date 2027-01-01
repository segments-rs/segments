<!-- SPDX-FileCopyrightText: 2026 Andrii Co. -->
<!-- SPDX-License-Identifier: PolyForm-Small-Business-1.0.0 -->
<!-- Made by tools/segments/readmes.py from the crate's source. Don't edit here: change the source and run it again. -->

<a href="https://segments.rs"><img src="https://segments.rs/logo.png" align="right" width="72" height="72" alt="segments.rs"></a>

# proofreport

Says what a build proved, for prove-rattle.

It reads Bazel's build events (`--build_event_json_file`) and a query of the rules of what was built and all below it (`--output=streamed_jsonproto`), and writes the job's summary and outputs. A green build alone doesn't mean that everything is proved: a rule can say `proved = False`, or leave modules out with `unproved`. Those are read from the rules themselves, for the crates below too, so a comment or a macro can't hide them.

- Package: <https://segments.rs/s/proofreport>
- Targets: `//cli/proofreport:proofreport`

## Use it

With [seg](https://segments.rs/learn/seg.md) (it comes with the [installer](https://segments.rs/install)), in your project's folder, where `MODULE.bazel` is:

```sh
seg add proofreport
```

## See also

- [json](https://segments.rs/s/json) — strict JSON, reading and writing (RFC 8259)
- [sha256](https://segments.rs/s/sha256) — SHA-256, HMAC and HKDF
- [provereport](https://segments.rs/s/provereport) — prove-rattle's report of a build: summary, outputs, places of errors
- [bazelfile](https://segments.rs/s/bazelfile) — reads and edits Bazel's files for seg
- [acme_probe](https://segments.rs/s/acme_probe) — an ACME network probe
- [args](https://segments.rs/s/args) — command-line argument parsing
- [asn1dump](https://segments.rs/s/asn1dump) — an ASN.1 viewer for certificates, signatures and keys
- [authd](https://segments.rs/s/authd) — an authoritative DNS server
- [certinfo](https://segments.rs/s/certinfo) — a viewer and checker for certificates and time stamps
- [checksig](https://segments.rs/s/checksig) — a checker of RSA, ECDSA and EdDSA signatures
- [checkzone](https://segments.rs/s/checkzone) — a DNS zone checker like named-checkzone
- [compilezone](https://segments.rs/s/compilezone) — a DNS zone compiler like named-compilezone
