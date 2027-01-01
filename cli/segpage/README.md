<!-- SPDX-FileCopyrightText: 2026 Andrii Co. -->
<!-- SPDX-License-Identifier: PolyForm-Small-Business-1.0.0 -->
<!-- Made by tools/segments/readmes.py from the crate's source. Don't edit here: change the source and run it again. -->

<a href="https://segments.rs"><img src="https://segments.rs/logo.png" align="right" width="72" height="72" alt="segments.rs"></a>

# segpage

What `seg` reads: the pages of segments.rs on its packages, Bazel's lock file, and the head of the server's response.

None of it is trusted for being well-formed: `seg` first holds a page's SHA-256 against the signed list (`signedlist`). Names and versions are taken only in their own form, so none can hold a quote, a slash or a control character.

- Package: <https://segments.rs/s/segpage>
- Specs: [RFC 2104](https://qed.re/rfc/2104/), [RFC 5869](https://qed.re/rfc/5869/), [RFC 8017](https://qed.re/rfc/#8017), [FIPS 180-4](https://qed.re/nist/#fips-180-4)
- Targets: `//cli/segpage:segpage`

## Use it

With [seg](https://segments.rs/learn/seg.md) (it comes with the [installer](https://segments.rs/install)), in your project's folder, where `MODULE.bazel` is:

```sh
seg add segpage
```

## See also

- [scriptframe](https://segments.rs/s/scriptframe) — rattle-script's file format and build key
- [json](https://segments.rs/s/json) — strict JSON, reading and writing (RFC 8259)
- [files](https://segments.rs/s/files) — whole-file input and output for programs
- [args](https://segments.rs/s/args) — command-line argument parsing
- [bazelfile](https://segments.rs/s/bazelfile) — reads and edits Bazel's files for seg
- [gitfile](https://segments.rs/s/gitfile) — reads and writes files in a git repository, here or at a server
- [imapd](https://segments.rs/s/imapd) — an IMAP4rev1 server
- [parts](https://segments.rs/s/parts) — splitting files into their PEM and DER parts
- [pdfedit](https://segments.rs/s/pdfedit) — fills in PDF forms, puts notes on pages, and makes PDF files from text
- [seg](https://segments.rs/s/seg) — manages a project's packages
- [sshcopy](https://segments.rs/s/sshcopy) — copies files to and from another computer over SSH
- [tokens](https://segments.rs/s/tokens) — lists smart cards and USB keys, and signs documents with them
