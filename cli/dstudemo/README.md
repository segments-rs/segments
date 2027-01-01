<!-- SPDX-FileCopyrightText: 2026 Andrii Co. -->
<!-- SPDX-License-Identifier: PolyForm-Small-Business-1.0.0 -->
<!-- Made by tools/segments/readmes.py from the crate's source. Don't edit here: change the source and run it again. -->

<a href="https://segments.rs"><img src="https://segments.rs/logo.png" align="right" width="72" height="72" alt="segments.rs"></a>

# dstudemo

`dstudemo`: Ukraine's algorithms at work.

It makes two test keys, signs a line of text with one (Kupyna and DSTU 4145), checks the signature, and shows that one changed bit is refused. Then it encrypts the line to the second key (key agreement and Kalyna) and opens it again. With `--hash`, it prints the hashes of a file instead.

- Package: <https://segments.rs/s/dstudemo>
- Targets: `//cli/dstudemo:dstudemo`

## Run it

`seg` adds libraries only — how to run it is on [its page](https://segments.rs/s/dstudemo).

## See also

- [args](https://segments.rs/s/args) — command-line argument parsing
- [files](https://segments.rs/s/files) — whole-file input and output for programs
- [dstu4145](https://segments.rs/s/dstu4145) — DSTU 4145 signatures, Ukraine's curves
- [gost34311](https://segments.rs/s/gost34311) — the GOST 34.311-95 hash
- [kalyna](https://segments.rs/s/kalyna) — the Kalyna cipher (DSTU 7624:2014)
- [kupyna](https://segments.rs/s/kupyna) — the Kupyna hash (DSTU 7564:2014)
- [rattle_dtls_echo](https://segments.rs/s/rattle_dtls_echo) — a DTLS 1.3 echo server
- [rattle_quic_echo](https://segments.rs/s/rattle_quic_echo) — a QUIC echo server
- [zonevary](https://segments.rs/s/zonevary) — a DNS zone's variant for each site
- [acme_probe](https://segments.rs/s/acme_probe) — an ACME network probe
- [asn1dump](https://segments.rs/s/asn1dump) — an ASN.1 viewer for certificates, signatures and keys
- [authd](https://segments.rs/s/authd) — an authoritative DNS server
