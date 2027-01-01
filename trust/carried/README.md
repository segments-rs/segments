<!-- SPDX-FileCopyrightText: 2026 Andrii Co. -->
<!-- SPDX-License-Identifier: PolyForm-Small-Business-1.0.0 -->
<!-- Made by tools/segments/readmes.py from the crate's source. Don't edit here: change the source and run it again. -->

<a href="https://segments.rs"><img src="https://segments.rs/logo.png" align="right" width="72" height="72" alt="segments.rs"></a>

# carried

The trust bundle of this release, for programs that have to work without the network.

`bundle::Bundle::read` reads it. The website roots in it are facts from Mozilla's `certdata.txt`, in `src/websites.rt`, under the Mozilla Public License 2.0. They were checked with data from the Common CA Database (<https://www.ccadb.org>), under CDLA-Permissive-2.0.

- Package: <https://segments.rs/s/carried>
- Targets: `//trust/carried:carried`

## Use it

With [seg](https://segments.rs/learn/seg.md) (it comes with the [installer](https://segments.rs/install)), in your project's folder, where `MODULE.bazel` is:

```sh
seg add carried
```

## See also

- [der](https://segments.rs/s/der) — ASN.1 DER reading and writing (X.690)
- [certpath](https://segments.rs/s/certpath) — certificate paths to a trusted authority (RFC 5280)
- [trustlists](https://segments.rs/s/trustlists) — checks countries' official lists and keeps the newest good ones
- [trustupdate](https://segments.rs/s/trustupdate) — a program that takes signed updates of the trust bundle
- [brainpool](https://segments.rs/s/brainpool) — ECDSA and ECDH on Brainpool's curves
- [bundle](https://segments.rs/s/bundle) — which authorities to trust, for what, and which are blocked
- [contents](https://segments.rs/s/contents) — what is found in a key file
- [dsa](https://segments.rs/s/dsa) — DSA signatures, checked only (FIPS 186-4)
- [dstu4145](https://segments.rs/s/dstu4145) — DSTU 4145 signatures, Ukraine's curves
- [ecdsa](https://segments.rs/s/ecdsa) — ECDSA on NIST's and Brainpool's curves
- [ecgdsa](https://segments.rs/s/ecgdsa) — ECGDSA signatures (BSI TR-03111)
- [eckcdsa](https://segments.rs/s/eckcdsa) — EC-KCDSA signatures, Korea's on elliptic curves
