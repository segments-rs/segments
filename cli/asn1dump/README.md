<!-- SPDX-FileCopyrightText: 2026 Andrii Co. -->
<!-- SPDX-License-Identifier: PolyForm-Small-Business-1.0.0 -->
<!-- Made by tools/segments/readmes.py from the crate's source. Don't edit here: change the source and run it again. -->

<a href="https://segments.rs"><img src="https://segments.rs/logo.png" align="right" width="72" height="72" alt="segments.rs"></a>

# asn1dump

`asn1dump`: what is in a certificate, signature, key or any other ASN.1 file, as a tree with names, offsets and decoded values.

It reads DER, BER, PEM with any number of blocks, and base64 without PEM's lines, and tells them apart itself. It exits with 0 if all of the input could be read, 1 if not, and 2 if the command line is wrong. `main` carries a whole-program allowlist (`specs.allowed`): open and read files and standard input, write to descriptors 1 and 2, and grow the heap.

- Package: <https://segments.rs/s/asn1dump>
- Targets: `//cli/asn1dump:asn1dump`

## Run it

`seg` adds libraries only — how to run it is on [its page](https://segments.rs/s/asn1dump).

## See also

- [dump](https://segments.rs/s/dump) — ASN.1 as readable text
- [args](https://segments.rs/s/args) — command-line argument parsing
- [files](https://segments.rs/s/files) — whole-file input and output for programs
- [program](https://segments.rs/s/program) — names for descriptors and exit statuses
- [pem](https://segments.rs/s/pem) — PEM reading and writing (RFC 7468)
- [keyinfo](https://segments.rs/s/keyinfo) — a viewer for key files
- [certinfo](https://segments.rs/s/certinfo) — a viewer and checker for certificates and time stamps
- [checksig](https://segments.rs/s/checksig) — a checker of RSA, ECDSA and EdDSA signatures
- [pdfedit](https://segments.rs/s/pdfedit) — fills in PDF forms, puts notes on pages, and makes PDF files from text
- [sign](https://segments.rs/s/sign) — a signer for documents, .p7s
- [txtpb](https://segments.rs/s/txtpb) — checks and converts protobuf text files
- [ber](https://segments.rs/s/ber) — ASN.1 BER to DER (X.690)
