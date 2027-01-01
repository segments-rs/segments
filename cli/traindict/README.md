<!-- SPDX-FileCopyrightText: 2026 Andrii Co. -->
<!-- SPDX-License-Identifier: PolyForm-Small-Business-1.0.0 -->
<!-- Made by tools/segments/readmes.py from the crate's source. Don't edit here: change the source and run it again. -->

<a href="https://segments.rs"><img src="https://segments.rs/logo.png" align="right" width="72" height="72" alt="segments.rs"></a>

# traindict

`traindict`: learns a dictionary from files, so that many small files like them get far smaller with `zstd -D` or `brotli -D`.

It is for the same task as `zstd --train`. Each file is a sample. With `--lines` each line is one, for logs and for JSON with a record on each line.

- Package: <https://segments.rs/s/traindict>
- Specs: [RFC 8878](https://qed.re/rfc/8878/)
- Targets: `//cli/traindict:traindict`

## Run it

`seg` adds libraries only — how to run it is on [its page](https://segments.rs/s/traindict).

## See also

- [args](https://segments.rs/s/args) — command-line argument parsing
- [files](https://segments.rs/s/files) — whole-file input and output for programs
- [dictionary_trainer](https://segments.rs/s/dictionary_trainer) — dictionaries for Zstandard and Brotli, learned from samples
- [xxh64](https://segments.rs/s/xxh64) — the XXH64 checksum, as Zstandard uses it
- [zstd](https://segments.rs/s/zstd) — Zstandard files, reading and writing (RFC 8878)
- [pdfedit](https://segments.rs/s/pdfedit) — fills in PDF forms, puts notes on pages, and makes PDF files from text
- [sign](https://segments.rs/s/sign) — a signer for documents, .p7s
- [txtpb](https://segments.rs/s/txtpb) — checks and converts protobuf text files
- [asn1dump](https://segments.rs/s/asn1dump) — an ASN.1 viewer for certificates, signatures and keys
- [checksig](https://segments.rs/s/checksig) — a checker of RSA, ECDSA and EdDSA signatures
- [deflater](https://segments.rs/s/deflater) — a DEFLATE compressor, in one go or in pieces (RFC 1951)
- [filehash](https://segments.rs/s/filehash) — the hash of a file, as any country has it
