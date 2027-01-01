<!-- SPDX-FileCopyrightText: 2026 Andrii Co. -->
<!-- SPDX-License-Identifier: PolyForm-Small-Business-1.0.0 -->
<!-- Made by tools/segments/readmes.py from the crate's source. Don't edit here: change the source and run it again. -->

<a href="https://segments.rs"><img src="https://segments.rs/logo.png" align="right" width="72" height="72" alt="segments.rs"></a>

# scriptframe

The file format of rattle-script, one-file Rattle programs run like scripts: the byte rules, the header, and the cache key that names a script's build.

A script is strict UTF-8 that ends in a line feed, with no NUL, CR, BOM, other control character or invisible format character, so what a reader sees is what the compiler reads. An optional `#!` line comes first, then an optional header of `//` lines between `// ---rattle-script v1` and `// ---`, each written in exactly one way. The header's marker anywhere else is refused.

- Package: <https://segments.rs/s/scriptframe>
- Targets: `//cli/scriptframe:scriptframe`

## Use it

With [seg](https://segments.rs/learn/seg.md) (it comes with the [installer](https://segments.rs/install)), in your project's folder, where `MODULE.bazel` is:

```sh
seg add scriptframe
```

## See also

- [sha256](https://segments.rs/s/sha256) — SHA-256, HMAC and HKDF
- [compilezone](https://segments.rs/s/compilezone) — a DNS zone compiler like named-compilezone
- [scriptcheck](https://segments.rs/s/scriptcheck) — rattle-script's checker: script rules, build key and plan
- [scriptsig](https://segments.rs/s/scriptsig) — rattle-script's OpenPGP signature checks and trust store
- [args](https://segments.rs/s/args) — command-line argument parsing
- [asn1dump](https://segments.rs/s/asn1dump) — an ASN.1 viewer for certificates, signatures and keys
- [bazelfile](https://segments.rs/s/bazelfile) — reads and edits Bazel's files for seg
- [checksig](https://segments.rs/s/checksig) — a checker of RSA, ECDSA and EdDSA signatures
- [checkzone](https://segments.rs/s/checkzone) — a DNS zone checker like named-checkzone
- [envelope](https://segments.rs/s/envelope) — encrypts files for the owners of certificates, and opens them
- [filehash](https://segments.rs/s/filehash) — the hash of a file, as any country has it
- [files](https://segments.rs/s/files) — whole-file input and output for programs
