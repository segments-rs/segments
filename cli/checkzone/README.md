<!-- SPDX-FileCopyrightText: 2026 Andrii Co. -->
<!-- SPDX-License-Identifier: PolyForm-Small-Business-1.0.0 -->
<!-- Made by tools/segments/readmes.py from the crate's source. Don't edit here: change the source and run it again. -->

<a href="https://segments.rs"><img src="https://segments.rs/logo.png" align="right" width="72" height="72" alt="segments.rs"></a>

# checkzone

`checkzone`, as BIND 9.20's `named-checkzone`: a zone file read, loaded and checked, its findings and verdict written in BIND's words, exit 0 if it loads and 1 if not.

With `-f transfer` the file holds the messages of a zone transfer, as `dig +save` keeps them. `main` carries a whole-program allowlist (`specs.allowed`): open, read and write files, write to fd 1 and 2, read the clock (to warn of a signature that has expired), and grow the heap. It never panics.

- Package: <https://segments.rs/s/checkzone>
- Targets: `//cli/checkzone:checkzone`

## Run it

`seg` adds libraries only — how to run it is on [its page](https://segments.rs/s/checkzone).

## See also

- [args](https://segments.rs/s/args) — command-line argument parsing
- [zonetool](https://segments.rs/s/zonetool) — shared DNS zone checking
- [compilezone](https://segments.rs/s/compilezone) — a DNS zone compiler like named-compilezone
- [dnscheck](https://segments.rs/s/dnscheck) — a DNS zone health checker
- [checksig](https://segments.rs/s/checksig) — a checker of RSA, ECDSA and EdDSA signatures
- [filehash](https://segments.rs/s/filehash) — the hash of a file, as any country has it
- [signedlist](https://segments.rs/s/signedlist) — checks the signed list of segments.rs
- [signzone](https://segments.rs/s/signzone) — a DNSSEC zone signer
- [sitewatch](https://segments.rs/s/sitewatch) — says which sites of a service are up
- [txtpb](https://segments.rs/s/txtpb) — checks and converts protobuf text files
- [verify](https://segments.rs/s/verify) — a checker of signed documents, .p7s and .p7m
- [zonefetch](https://segments.rs/s/zonefetch) — keeps a secondary DNS server's zones up to date
