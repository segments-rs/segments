<!-- SPDX-FileCopyrightText: 2026 Andrii Co. -->
<!-- SPDX-License-Identifier: PolyForm-Small-Business-1.0.0 -->
<!-- Made by tools/segments/readmes.py from the crate's source. Don't edit here: change the source and run it again. -->

<a href="https://segments.rs"><img src="https://segments.rs/logo.png" align="right" width="72" height="72" alt="segments.rs"></a>

# ippprint

`ippprint`: sends a document to a printer over IPP, as it is: a PDF, Apple's or PWG's raster, or a JPEG.

`look` shows what the printer says of itself, `check` asks it whether it would take a job, `send` prints, `jobs` lists what waits, and `cancel` gives a job up. The paper is what is loaded, or one of the sizes that the printer lists, and the printer is told not to scale if it can be. Copies, sides and the like are asked for only if it lists them.

- Package: <https://segments.rs/s/ippprint>
- Specs: [RFC 8011](https://qed.re/rfc/#8011)
- Targets: `//cli/ippprint:ippprint`

## Run it

`seg` adds libraries only — how to run it is on [its page](https://segments.rs/s/ippprint).

## See also

- [args](https://segments.rs/s/args) — command-line argument parsing
- [http_reader](https://segments.rs/s/http_reader) — HTTP/1.1 responses of any length (RFC 9112)
- [ipp](https://segments.rs/s/ipp) — printing messages, IPP (RFC 8010)
- [print_job](https://segments.rs/s/print_job) — print jobs on a paper that the printer has (RFC 8011)
- [tls_client](https://segments.rs/s/tls_client) — a TLS 1.3 client (RFC 8446)
- [sign](https://segments.rs/s/sign) — a signer for documents, .p7s
- [gitfile](https://segments.rs/s/gitfile) — reads and writes files in a git repository, here or at a server
- [mailsend](https://segments.rs/s/mailsend) — writes a mail, signs it with DKIM, and sends it
- [pdfedit](https://segments.rs/s/pdfedit) — fills in PDF forms, puts notes on pages, and makes PDF files from text
- [asn1dump](https://segments.rs/s/asn1dump) — an ASN.1 viewer for certificates, signatures and keys
- [checksig](https://segments.rs/s/checksig) — a checker of RSA, ECDSA and EdDSA signatures
- [filehash](https://segments.rs/s/filehash) — the hash of a file, as any country has it
