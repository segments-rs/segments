<!-- SPDX-FileCopyrightText: 2026 Andrii Co. -->
<!-- SPDX-License-Identifier: PolyForm-Small-Business-1.0.0 -->
<!-- Made by tools/segments/readmes.py from the crate's source. Don't edit here: change the source and run it again. -->

<a href="https://segments.rs"><img src="https://segments.rs/logo.png" align="right" width="72" height="72" alt="segments.rs"></a>

# program

The names of the numbers that every program has: its three descriptors, and what it returns.

With them a line says what it means, and a search finds every place that writes to standard error or ends with a wrong command line. The descriptors are a `u32`, as the library's `io::write` and `files::write_all` take them, and the statuses a `u8`, as `main` returns one.

- Package: <https://segments.rs/s/program>
- Targets: `//cli/program:program`

## Use it

With [seg](https://segments.rs/learn/seg.md) (it comes with the [installer](https://segments.rs/install)), in your project's folder, where `MODULE.bazel` is:

```sh
seg add program
```

## See also

- [dnscheck](https://segments.rs/s/dnscheck) — a DNS zone health checker
- [files](https://segments.rs/s/files) — whole-file input and output for programs
- [nslookup](https://segments.rs/s/nslookup) — a DNS lookup tool like BIND's nslookup
- [acme_probe](https://segments.rs/s/acme_probe) — an ACME network probe
- [args](https://segments.rs/s/args) — command-line argument parsing
- [asn1dump](https://segments.rs/s/asn1dump) — an ASN.1 viewer for certificates, signatures and keys
- [authd](https://segments.rs/s/authd) — an authoritative DNS server
- [bazelfile](https://segments.rs/s/bazelfile) — reads and edits Bazel's files for seg
- [certinfo](https://segments.rs/s/certinfo) — a viewer and checker for certificates and time stamps
- [checksig](https://segments.rs/s/checksig) — a checker of RSA, ECDSA and EdDSA signatures
- [checkzone](https://segments.rs/s/checkzone) — a DNS zone checker like named-checkzone
- [compilezone](https://segments.rs/s/compilezone) — a DNS zone compiler like named-compilezone
