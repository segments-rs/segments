<!-- SPDX-FileCopyrightText: 2026 Andrii Co. -->
<!-- SPDX-License-Identifier: PolyForm-Small-Business-1.0.0 -->
<!-- Made by tools/segments/readmes.py from the crate's source. Don't edit here: change the source and run it again. -->

<a href="https://segments.rs"><img src="https://segments.rs/logo.png" align="right" width="72" height="72" alt="segments.rs"></a>

# scriptcheck

`scriptcheck`, the half of rattle-script that decides: it checks a script and tells the launcher what to do, and never starts a process.

MANIFEST is the release's MANIFEST.json, which names the toolchain. CACHE is rattle-script's cache folder: a script's build is a hit when `CACHE/objects/KK/KEY/meta` holds its key (and, when paranoid, when the build's SHA-256 is the one that meta records), and a signature's check is a hit when `CACHE/verify/VV/V` holds a record that stands at this second, V being the key of the script's bytes, its signature and the trust stores (`scriptframe::verify_key`). The launcher writes that record from the plan's `record=` line, after a check in full; `source` and `verify` always check in full.

- Package: <https://segments.rs/s/scriptcheck>
- Specs: [RFC 3597](https://qed.re/rfc/3597/), [RFC 7929](https://qed.re/rfc/#7929)
- Targets: `//cli/scriptcheck:scriptcheck`

## Run it

`seg` adds libraries only — how to run it is on [its page](https://segments.rs/s/scriptcheck).

## See also

- [scriptframe](https://segments.rs/s/scriptframe) — rattle-script's file format and build key
- [scriptsig](https://segments.rs/s/scriptsig) — rattle-script's OpenPGP signature checks and trust store
- [json](https://segments.rs/s/json) — strict JSON, reading and writing (RFC 8259)
- [sha256](https://segments.rs/s/sha256) — SHA-256, HMAC and HKDF
- [acme_probe](https://segments.rs/s/acme_probe) — an ACME network probe
- [args](https://segments.rs/s/args) — command-line argument parsing
- [checksig](https://segments.rs/s/checksig) — a checker of RSA, ECDSA and EdDSA signatures
- [checkzone](https://segments.rs/s/checkzone) — a DNS zone checker like named-checkzone
- [dnscheck](https://segments.rs/s/dnscheck) — a DNS zone health checker
- [filehash](https://segments.rs/s/filehash) — the hash of a file, as any country has it
- [mailsend](https://segments.rs/s/mailsend) — writes a mail, signs it with DKIM, and sends it
- [ntpcheck](https://segments.rs/s/ntpcheck) — checks a clock against secure time servers
