<!-- SPDX-FileCopyrightText: 2026 Andrii Co. -->
<!-- SPDX-License-Identifier: PolyForm-Small-Business-1.0.0 -->
<!-- Made by tools/segments/readmes.py from the crate's source. Don't edit here: change the source and run it again. -->

<a href="https://segments.rs"><img src="https://segments.rs/logo.png" align="right" width="72" height="72" alt="segments.rs"></a>

# txtpb

`txtpb`: checks protobuf text files (`.txtpb`) and protobuf's JSON by a schema, and turns them into the message's bytes and back.

The schema is a `.proto` file, which it compiles itself with all that the file imports, or what `protoc --include_imports --descriptor_set_out=FILE` writes. `check` reads any number of files and says what is wrong with each, with the line and the column. `edit` changes single fields of a text, and leaves its comments, order and all else as they are.

- Package: <https://segments.rs/s/txtpb>
- Targets: `//cli/txtpb:txtpb`

## Run it

`seg` adds libraries only — how to run it is on [its page](https://segments.rs/s/txtpb).

## See also

- [der](https://segments.rs/s/der) — ASN.1 DER reading and writing (X.690)
- [args](https://segments.rs/s/args) — command-line argument parsing
- [files](https://segments.rs/s/files) — whole-file input and output for programs
- [proto_files](https://segments.rs/s/proto_files) — schemas from .proto files on disk
- [protobuf_json](https://segments.rs/s/protobuf_json) — the Protocol Buffers JSON format, by a schema
- [protobuf_text](https://segments.rs/s/protobuf_text) — the Protocol Buffers text format, read, written and edited
- [asn1dump](https://segments.rs/s/asn1dump) — an ASN.1 viewer for certificates, signatures and keys
- [checksig](https://segments.rs/s/checksig) — a checker of RSA, ECDSA and EdDSA signatures
- [filehash](https://segments.rs/s/filehash) — the hash of a file, as any country has it
- [pdfedit](https://segments.rs/s/pdfedit) — fills in PDF forms, puts notes on pages, and makes PDF files from text
- [gitfile](https://segments.rs/s/gitfile) — reads and writes files in a git repository, here or at a server
- [sign](https://segments.rs/s/sign) — a signer for documents, .p7s
