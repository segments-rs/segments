<!-- SPDX-FileCopyrightText: 2026 Andrii Co. -->
<!-- SPDX-License-Identifier: PolyForm-Small-Business-1.0.0 -->
<!-- Made by tools/segments/readmes.py from the crate's source. Don't edit here: change the source and run it again. -->

<a href="https://segments.rs"><img src="https://segments.rs/logo.png" align="right" width="72" height="72" alt="segments.rs"></a>

# provereport

Says what a build proved, for prove-rattle's prove.sh (cli/proofreport does the reading and the writing):

prints the job's summary and the runner's lines, adds the summary to a file and the outputs to another, and exits 0 if the job may pass, 1 if not EVENTS is Bazel's --build_event_json_file, and GRAPH that query's streamed_jsonproto. The options of `report`: `--status N` and `--query-status N` (Bazel's exit codes, 0 if not given), `--seconds N`, `--toolchain VERSION`, `--allow-unproved`, `--recheck`, `--summary FILE` (GITHUB_STEP_SUMMARY) and `--output FILE` (GITHUB_OUTPUT).

- Package: <https://segments.rs/s/provereport>
- Targets: `//cli/provereport:provereport`

## Run it

`seg` adds libraries only — how to run it is on [its page](https://segments.rs/s/provereport).

## See also

- [proofreport](https://segments.rs/s/proofreport) — what a build with proofs proved, from Bazel's events
- [asn1dump](https://segments.rs/s/asn1dump) — an ASN.1 viewer for certificates, signatures and keys
- [authd](https://segments.rs/s/authd) — an authoritative DNS server
- [certinfo](https://segments.rs/s/certinfo) — a viewer and checker for certificates and time stamps
- [gwbasic](https://segments.rs/s/gwbasic) — a GW-BASIC interpreter for the terminal
- [imapd](https://segments.rs/s/imapd) — an IMAP4rev1 server
- [keyinfo](https://segments.rs/s/keyinfo) — a viewer for key files
- [pop3d](https://segments.rs/s/pop3d) — a POP3 server
- [sshexec](https://segments.rs/s/sshexec) — runs a command on another computer over SSH
- [text](https://segments.rs/s/text) — text for the terminal, safe with hostile names
- [zonefetch](https://segments.rs/s/zonefetch) — keeps a secondary DNS server's zones up to date
- [acme_probe](https://segments.rs/s/acme_probe) — an ACME network probe
