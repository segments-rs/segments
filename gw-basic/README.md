<!-- SPDX-FileCopyrightText: 2026 Andrii Co. -->
<!-- SPDX-License-Identifier: PolyForm-Small-Business-1.0.0 -->
<!-- Made by tools/segments/readmes.py from the crate's source. Don't edit here: change the source and run it again. -->

<a href="https://segments.rs"><img src="https://segments.rs/logo.png" align="right" width="72" height="72" alt="segments.rs"></a>

# gwbasic

A GW-BASIC interpreter for the terminal.

Type 1983 BASIC and it runs. Underneath, the interpreter is a proved program: it cannot panic, and its only system calls are the ones this page declares. Microsoft's 1.0 sources are the oracle for every behavior, pinned by differential tests, and where this build differs, the page says so.

- Package: <https://segments.rs/s/gwbasic>
- Targets: `//gw-basic:gwbasic`

## Run it

`seg` adds libraries only — how to run it is on [its page](https://segments.rs/s/gwbasic).

## See also

- [args](https://segments.rs/s/args) — command-line argument parsing
- [files](https://segments.rs/s/files) — whole-file input and output for programs
- [gwbasic_run](https://segments.rs/s/gwbasic_run) — runs GW-BASIC programs: the store, the parser and the evaluator
- [gwbasic_token](https://segments.rs/s/gwbasic_token) — the byte classes and runs of GW-BASIC text
- [gwbasic_mbf](https://segments.rs/s/gwbasic_mbf) — MBF arithmetic: the conversions, rounding and functions behind GW-BASIC numbers
- [gwbasic_screen](https://segments.rs/s/gwbasic_screen) — the terminal-cell canvas behind GW-BASIC's graphics
- [gwbasic_sound](https://segments.rs/s/gwbasic_sound) — GW-BASIC sound without the speaker: checks and note schedules
- [authd](https://segments.rs/s/authd) — an authoritative DNS server
- [imapd](https://segments.rs/s/imapd) — an IMAP4rev1 server
- [pop3d](https://segments.rs/s/pop3d) — a POP3 server
- [provereport](https://segments.rs/s/provereport) — prove-rattle's report of a build: summary, outputs, places of errors
- [sshexec](https://segments.rs/s/sshexec) — runs a command on another computer over SSH
