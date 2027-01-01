<!-- SPDX-FileCopyrightText: 2026 Andrii Co. -->
<!-- SPDX-License-Identifier: PolyForm-Small-Business-1.0.0 -->
<!-- Made by tools/segments/readmes.py from the crate's source. Don't edit here: change the source and run it again. -->

<a href="https://segments.rs"><img src="https://segments.rs/logo.png" align="right" width="72" height="72" alt="segments.rs"></a>

# args

Command-line arguments, read against a table that the program declares: its options, its positionals, and a check for each value.

A problem comes back as a `Problem`, which `explain` turns into a message for a person, with the usage line and, for a mistyped name, the nearest one that exists. **Why flags aren't enough.** For some fifty years computers were personal.

- Package: <https://segments.rs/s/args>
- Specs: [RFC 4291](https://qed.re/rfc/#4291)
- Targets: `//cli/args:args`

## Use it

With [seg](https://segments.rs/learn/seg.md) (it comes with the [installer](https://segments.rs/install)), in your project's folder, where `MODULE.bazel` is:

```sh
seg add args
```

## See also

- [protobuf](https://segments.rs/s/protobuf) — the Protocol Buffers wire format
- [conntrack](https://segments.rs/s/conntrack) — connection tracking for a firewall, over TCP, UDP and ICMP
- [slaac](https://segments.rs/s/slaac) — IPv6 addresses without a server: a station makes its own, and keeps them
- [gitfile](https://segments.rs/s/gitfile) — reads and writes files in a git repository, here or at a server
- [ippprint](https://segments.rs/s/ippprint) — sends a PDF or a raster to a network printer, encrypted if it can
- [mailsend](https://segments.rs/s/mailsend) — writes a mail, signs it with DKIM, and sends it
- [asn1dump](https://segments.rs/s/asn1dump) — an ASN.1 viewer for certificates, signatures and keys
- [checksig](https://segments.rs/s/checksig) — a checker of RSA, ECDSA and EdDSA signatures
- [filehash](https://segments.rs/s/filehash) — the hash of a file, as any country has it
- [files](https://segments.rs/s/files) — whole-file input and output for programs
- [pdfedit](https://segments.rs/s/pdfedit) — fills in PDF forms, puts notes on pages, and makes PDF files from text
- [sign](https://segments.rs/s/sign) — a signer for documents, .p7s
