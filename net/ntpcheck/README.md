<!-- SPDX-FileCopyrightText: 2026 Andrii Co. -->
<!-- SPDX-License-Identifier: PolyForm-Small-Business-1.0.0 -->
<!-- Made by tools/segments/readmes.py from the crate's source. Don't edit here: change the source and run it again. -->

<a href="https://segments.rs"><img src="https://segments.rs/logo.png" align="right" width="72" height="72" alt="segments.rs"></a>

# ntpcheck

ntpcheck asks several time servers how far this machine's clock is off, and says within what bounds.

ntpcheck                                        # three public servers ntpcheck --within 100 time.cloudflare.com ptbtime1.ptb.de nts.netnod.se ntpcheck --root lab.pem time.lab.test@192.0.2.1:4460 ntpcheck --offset | sudo timeset                # and then set the clock The servers prove who they are (Network Time Security, RFC 8915): each has a certificate for its name, and seals its answers with keys from a TLS connection. Without `--plain`, no answer counts that isn't sealed, and ntpcheck never falls back by itself, since falling back is what an attacker would like it to do.

- Package: <https://segments.rs/s/ntpcheck>
- Specs: [RFC 8915](https://qed.re/rfc/#8915)
- Targets: `//net/ntpcheck:ntpcheck`

## Run it

`seg` adds libraries only — how to run it is on [its page](https://segments.rs/s/ntpcheck).

## See also

- [args](https://segments.rs/s/args) — command-line argument parsing
- [dnsclient](https://segments.rs/s/dnsclient) — DNS queries over UDP and TCP
- [ntp](https://segments.rs/s/ntp) — NTP packets, offsets and which clocks agree (RFC 5905)
- [ntpclient](https://segments.rs/s/ntpclient) — the time from servers, with Network Time Security
- [timeset](https://segments.rs/s/timeset) — sets the clock once, by what ntpcheck found
- [dnscheck](https://segments.rs/s/dnscheck) — a DNS zone health checker
- [sitewatch](https://segments.rs/s/sitewatch) — says which sites of a service are up
- [timed](https://segments.rs/s/timed) — an NTP server with Network Time Security
- [acme_probe](https://segments.rs/s/acme_probe) — an ACME network probe
- [authd](https://segments.rs/s/authd) — an authoritative DNS server
- [checksig](https://segments.rs/s/checksig) — a checker of RSA, ECDSA and EdDSA signatures
- [checkzone](https://segments.rs/s/checkzone) — a DNS zone checker like named-checkzone
