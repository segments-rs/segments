<!-- SPDX-FileCopyrightText: 2026 Andrii Co. -->
<!-- SPDX-License-Identifier: PolyForm-Small-Business-1.0.0 -->
<!-- Made by tools/segments/readmes.py from the crate's source. Don't edit here: change the source and run it again. -->

<a href="https://segments.rs"><img src="https://segments.rs/logo.png" align="right" width="72" height="72" alt="segments.rs"></a>

# bazelfile

Finds, adds and takes out dependencies in Bazel's files: the `bazel_dep` calls of a `MODULE.bazel`, and the targets of a `BUILD.bazel` with their `deps`.

It reads the calls at the top level of a file, with comments, all kinds of string and nested brackets skipped as Starlark has them, and changes nothing but the one place of an edit. It doesn't run Starlark. A name, a version or a dependency that isn't a plain string, or a `deps` that isn't a plain list of them, is reported as such, and no edit is offered for it.

- Package: <https://segments.rs/s/bazelfile>
- Targets: `//cli/bazelfile:bazelfile`

## Use it

With [seg](https://segments.rs/learn/seg.md) (it comes with the [installer](https://segments.rs/install)), in your project's folder, where `MODULE.bazel` is:

```sh
seg add bazelfile
```

## See also

- [files](https://segments.rs/s/files) — whole-file input and output for programs
- [gitfile](https://segments.rs/s/gitfile) — reads and writes files in a git repository, here or at a server
- [parts](https://segments.rs/s/parts) — splitting files into their PEM and DER parts
- [pdfedit](https://segments.rs/s/pdfedit) — fills in PDF forms, puts notes on pages, and makes PDF files from text
- [sshcopy](https://segments.rs/s/sshcopy) — copies files to and from another computer over SSH
- [txtpb](https://segments.rs/s/txtpb) — checks and converts protobuf text files
- [args](https://segments.rs/s/args) — command-line argument parsing
- [asn1dump](https://segments.rs/s/asn1dump) — an ASN.1 viewer for certificates, signatures and keys
- [checksig](https://segments.rs/s/checksig) — a checker of RSA, ECDSA and EdDSA signatures
- [checkzone](https://segments.rs/s/checkzone) — a DNS zone checker like named-checkzone
- [compilezone](https://segments.rs/s/compilezone) — a DNS zone compiler like named-compilezone
- [envelope](https://segments.rs/s/envelope) — encrypts files for the owners of certificates, and opens them
