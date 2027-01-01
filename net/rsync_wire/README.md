<!-- SPDX-FileCopyrightText: 2026 Andrii Co. -->
<!-- SPDX-License-Identifier: PolyForm-Small-Business-1.0.0 -->
<!-- Made by tools/segments/readmes.py from the crate's source. Don't edit here: change the source and run it again. -->

<a href="https://segments.rs"><img src="https://segments.rs/logo.png" align="right" width="72" height="72" alt="segments.rs"></a>

# rsync_wire

The block checksums of one file, as version 27 of the rsync protocol sends them.

A receiver splits its old file into blocks and sends two sums of each, so that the sender can leave out what the receiver has. On the wire that is a head of four numbers, and then 20 bytes for each block. [`encode`] writes such a set and [`decode`] reads it, and it is proved that `decode` gives back what `encode` was given.

- Package: <https://segments.rs/s/rsync_wire>
- Targets: `//net/rsync_wire:rsync_wire`

## Use it

With [seg](https://segments.rs/learn/seg.md) (it comes with the [installer](https://segments.rs/install)), in your project's folder, where `MODULE.bazel` is:

```sh
seg add rsync_wire
```

## See also

- [rsync_sum](https://segments.rs/s/rsync_sum) — rsync weak rolling checksums
- [md4](https://segments.rs/s/md4) — the MD4 hash, for rsync block sums
- [git_wire](https://segments.rs/s/git_wire) — git's protocol for fetch and push
- [snappy](https://segments.rs/s/snappy) — Snappy blocks, reading and writing
- [thrift_wire](https://segments.rs/s/thrift_wire) — Thrift's Binary and Compact protocols
- [ber](https://segments.rs/s/ber) — ASN.1 BER to DER (X.690)
- [brotli](https://segments.rs/s/brotli) — Brotli streams, reading and writing (RFC 7932)
- [bzip2](https://segments.rs/s/bzip2) — BZIP2 files, reading
- [coap](https://segments.rs/s/coap) — CoAP messages (RFC 7252)
- [csv](https://segments.rs/s/csv) — CSV reading and writing (RFC 4180)
- [dcbx](https://segments.rs/s/dcbx) — DCBX: both ends of a link agree on what stops, for RoCE and storage
- [der](https://segments.rs/s/der) — ASN.1 DER reading and writing (X.690)
