<!-- SPDX-FileCopyrightText: 2026 Andrii Co. -->
<!-- SPDX-License-Identifier: PolyForm-Small-Business-1.0.0 -->
<!-- Made by tools/segments/readmes.py from the crate's source. Don't edit here: change the source and run it again. -->

<a href="https://segments.rs"><img src="https://segments.rs/logo.png" align="right" width="72" height="72" alt="segments.rs"></a>

# filehash

`filehash`: the hash of a file as any of thirty standards has it.

Without `--hash` it prints them all. With `--is` it says whether a digest that somebody gave is the file's, and with which hash. It exits with 0 if all went well, 1 if a file can't be read or the digest is another file's, and 2 if the command line is wrong.

- Package: <https://segments.rs/s/filehash>
- Specs: [DSTU 7564](https://qed.re/dstu/#7564), [FIPS 180-4](https://qed.re/nist/#fips-180-4), [FIPS 202](https://qed.re/nist/#fips-202)
- Targets: `//cli/filehash:filehash`

## Run it

`seg` adds libraries only — how to run it is on [its page](https://segments.rs/s/filehash).

## See also

- [args](https://segments.rs/s/args) — command-line argument parsing
- [files](https://segments.rs/s/files) — whole-file input and output for programs
- [gost34311](https://segments.rs/s/gost34311) — the GOST 34.311-95 hash
- [hashes](https://segments.rs/s/hashes) — SHA-1, SHA-2 and SHA-3 by name, with HMAC
- [kupyna](https://segments.rs/s/kupyna) — the Kupyna hash (DSTU 7564:2014)
- [lsh](https://segments.rs/s/lsh) — the LSH hashes (KS X 3262)
- [national](https://segments.rs/s/national) — signatures of countries with algorithms of their own
- [checksig](https://segments.rs/s/checksig) — a checker of RSA, ECDSA and EdDSA signatures
- [txtpb](https://segments.rs/s/txtpb) — checks and converts protobuf text files
- [asn1dump](https://segments.rs/s/asn1dump) — an ASN.1 viewer for certificates, signatures and keys
- [gitfile](https://segments.rs/s/gitfile) — reads and writes files in a git repository, here or at a server
- [md5](https://segments.rs/s/md5) — the MD5 hash, for old signatures only
