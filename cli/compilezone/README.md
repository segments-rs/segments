<!-- SPDX-FileCopyrightText: 2026 Andrii Co. -->
<!-- SPDX-License-Identifier: PolyForm-Small-Business-1.0.0 -->
<!-- Made by tools/segments/readmes.py from the crate's source. Don't edit here: change the source and run it again. -->

<a href="https://segments.rs"><img src="https://segments.rs/logo.png" align="right" width="72" height="72" alt="segments.rs"></a>

# compilezone

`compilezone`, as BIND 9.20's `named-compilezone`: a zone file read, loaded and checked as `checkzone` does, then written out in BIND's full style, to a file or to standard output (`-o -`, its messages then on standard error).

With `-f transfer` the file holds the messages of a zone transfer, as `dig +save` keeps them. `main` carries a whole-program allowlist (`specs.allowed`): open, read and write files, write to fd 1 and 2, read the clock (to warn of a signature that has expired), and grow the heap. It never panics.

- Package: <https://segments.rs/s/compilezone>
- Targets: `//cli/compilezone:compilezone`

## Run it

`seg` adds libraries only — how to run it is on [its page](https://segments.rs/s/compilezone).

## See also

- [args](https://segments.rs/s/args) — command-line argument parsing
- [zonetool](https://segments.rs/s/zonetool) — shared DNS zone checking
- [checkzone](https://segments.rs/s/checkzone) — a DNS zone checker like named-checkzone
- [scriptframe](https://segments.rs/s/scriptframe) — rattle-script's file format and build key
- [dnscheck](https://segments.rs/s/dnscheck) — a DNS zone health checker
- [files](https://segments.rs/s/files) — whole-file input and output for programs
- [signzone](https://segments.rs/s/signzone) — a DNSSEC zone signer
- [zonefetch](https://segments.rs/s/zonefetch) — keeps a secondary DNS server's zones up to date
- [asn1dump](https://segments.rs/s/asn1dump) — an ASN.1 viewer for certificates, signatures and keys
- [authd](https://segments.rs/s/authd) — an authoritative DNS server
- [bazelfile](https://segments.rs/s/bazelfile) — reads and edits Bazel's files for seg
- [checksig](https://segments.rs/s/checksig) — a checker of RSA, ECDSA and EdDSA signatures
