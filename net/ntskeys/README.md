<!-- SPDX-FileCopyrightText: 2026 Andrii Co. -->
<!-- SPDX-License-Identifier: PolyForm-Small-Business-1.0.0 -->
<!-- Made by tools/segments/readmes.py from the crate's source. Don't edit here: change the source and run it again. -->

<a href="https://segments.rs"><img src="https://segments.rs/logo.png" align="right" width="72" height="72" alt="segments.rs"></a>

# ntskeys

ntskeys makes a new key for the cookies of Network Time Security, which `ntsked` seals and `timed` opens.

It runs once at boot and then once a day, from a systemd timer, in the directory that holds the keys: a folder of `/run`, so that no key is ever on a disk. It reads `ring`, puts a new random key in front, drops the oldest if there are four already, and replaces the file at once: a reader sees the old file or the new one. A cookie can be used for at least two days after it was made, and after four days nobody can open it any more, whatever they recorded.

- Package: <https://segments.rs/s/ntskeys>
- Targets: `//net/ntskeys:ntskeys`

## Run it

`seg` adds libraries only — how to run it is on [its page](https://segments.rs/s/ntskeys).

## See also

- [nts](https://segments.rs/s/nts) — Network Time Security's messages (RFC 8915)
- [ntsked](https://segments.rs/s/ntsked) — a key exchange server for Network Time Security
- [acme_probe](https://segments.rs/s/acme_probe) — an ACME network probe
- [authd](https://segments.rs/s/authd) — an authoritative DNS server
- [imapd](https://segments.rs/s/imapd) — an IMAP4rev1 server
- [keyholderd](https://segments.rs/s/keyholderd) — signs for TLS servers, which then have no key
- [ntp](https://segments.rs/s/ntp) — NTP packets, offsets and which clocks agree (RFC 5905)
- [ntpclient](https://segments.rs/s/ntpclient) — the time from servers, with Network Time Security
- [pdfedit](https://segments.rs/s/pdfedit) — fills in PDF forms, puts notes on pages, and makes PDF files from text
- [pop3d](https://segments.rs/s/pop3d) — a POP3 server
- [rattle_dtls_echo](https://segments.rs/s/rattle_dtls_echo) — a DTLS 1.3 echo server
- [rattle_quic_echo](https://segments.rs/s/rattle_quic_echo) — a QUIC echo server
