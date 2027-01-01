<!-- SPDX-FileCopyrightText: 2026 Andrii Co. -->
<!-- SPDX-License-Identifier: PolyForm-Small-Business-1.0.0 -->
<!-- Made by tools/segments/readmes.py from the crate's source. Don't edit here: change the source and run it again. -->

<a href="https://segments.rs"><img src="https://segments.rs/logo.png" align="right" width="72" height="72" alt="segments.rs"></a>

# sshexec

`sshexec [USER@]HOST COMMAND...` runs a command on another computer over SSH, once the host's key is checked.

The command gets standard input, and its output, its errors and its exit status come back. There is no interactive shell, and no passwords: it signs in with a key, from ssh-agent or a file. The host's key has to be in `known_hosts`, have a certificate by an authority that is listed there, or have the fingerprint that `--fingerprint` gives.

- Package: <https://segments.rs/s/sshexec>
- Targets: `//cli/sshexec:sshexec`

## Run it

`seg` adds libraries only — how to run it is on [its page](https://segments.rs/s/sshexec).

## See also

- [args](https://segments.rs/s/args) — command-line argument parsing
- [dnsclient](https://segments.rs/s/dnsclient) — DNS queries over UDP and TCP
- [ssh_config](https://segments.rs/s/ssh_config) — what ~/.ssh/config says of a host
- [ssh_dial](https://segments.rs/s/ssh_dial) — connections to SSH hosts, also over other hosts
- [ssh_client](https://segments.rs/s/ssh_client) — an SSH client that runs commands and reaches further hosts
- [tz](https://segments.rs/s/tz) — what clocks show in a place, their history and their next change
- [asn1dump](https://segments.rs/s/asn1dump) — an ASN.1 viewer for certificates, signatures and keys
- [checksig](https://segments.rs/s/checksig) — a checker of RSA, ECDSA and EdDSA signatures
- [filehash](https://segments.rs/s/filehash) — the hash of a file, as any country has it
- [gitfile](https://segments.rs/s/gitfile) — reads and writes files in a git repository, here or at a server
- [ippprint](https://segments.rs/s/ippprint) — sends a PDF or a raster to a network printer, encrypted if it can
- [mailsend](https://segments.rs/s/mailsend) — writes a mail, signs it with DKIM, and sends it
