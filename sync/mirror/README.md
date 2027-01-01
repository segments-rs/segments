<!-- SPDX-FileCopyrightText: 2026 Andrii Co. -->
<!-- SPDX-License-Identifier: PolyForm-Small-Business-1.0.0 -->
<!-- Made by tools/segments/readmes.py from the crate's source. Don't edit here: change the source and run it again. -->

<a href="https://segments.rs"><img src="https://segments.rs/logo.png" align="right" width="72" height="72" alt="segments.rs"></a>

# mirror

What has to change to make one folder like another: the decisions of a program that copies folders, without its IO.

[`listed`] reads the names out of Linux's listing of a folder, and [`facts`] what Linux says of a file. [`needs_copy`] says whether a file has changed, [`is_extra`] whether a name is only in the copy, and a [`Pattern`] which names to leave out, as in `rsync --exclude`. The program `seg_rsync` is built on these.

- Package: <https://segments.rs/s/mirror>
- Targets: `//sync/mirror:mirror`

## Use it

With [seg](https://segments.rs/learn/seg.md) (it comes with the [installer](https://segments.rs/install)), in your project's folder, where `MODULE.bazel` is:

```sh
seg add mirror
```

## See also

- [archive_names](https://segments.rs/s/archive_names) — which names in an archive are safe to unpack
- [seg_rsync](https://segments.rs/s/seg_rsync) — makes one folder like another, as rsync does
- [sshcopy](https://segments.rs/s/sshcopy) — copies files to and from another computer over SSH
- [timeset](https://segments.rs/s/timeset) — sets the clock once, by what ntpcheck found
- [zonefetch](https://segments.rs/s/zonefetch) — keeps a secondary DNS server's zones up to date
- [acme_probe](https://segments.rs/s/acme_probe) — an ACME network probe
- [args](https://segments.rs/s/args) — command-line argument parsing
- [asn1dump](https://segments.rs/s/asn1dump) — an ASN.1 viewer for certificates, signatures and keys
- [authd](https://segments.rs/s/authd) — an authoritative DNS server
- [bazelfile](https://segments.rs/s/bazelfile) — reads and edits Bazel's files for seg
- [certinfo](https://segments.rs/s/certinfo) — a viewer and checker for certificates and time stamps
- [checksig](https://segments.rs/s/checksig) — a checker of RSA, ECDSA and EdDSA signatures
