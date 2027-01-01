<!-- SPDX-FileCopyrightText: 2026 Andrii Co. -->
<!-- SPDX-License-Identifier: PolyForm-Small-Business-1.0.0 -->
<!-- Made by tools/segments/readmes.py from the crate's source. Don't edit here: change the source and run it again. -->

<a href="https://segments.rs"><img src="https://segments.rs/logo.png" align="right" width="72" height="72" alt="segments.rs"></a>

# wsp

The values of WAP's session protocol that MMS is made of: numbers, lengths, texts and content types (WAP-230-WSP).

What is written keeps to encoding version 1.3, the one that MMS asks for. Each reader takes the bytes from a value's first octet on, and gives back the value and what follows it. It answers `Short` if the value goes on after the end, so that a caller can read more and ask again.

- Package: <https://segments.rs/s/wsp>
- Specs: [RFC 2616](https://qed.re/rfc/#2616)
- Targets: `//telco/wsp:wsp`

## Use it

With [seg](https://segments.rs/learn/seg.md) (it comes with the [installer](https://segments.rs/install)), in your project's folder, where `MODULE.bazel` is:

```sh
seg add wsp
```

## See also

- [mms_content](https://segments.rs/s/mms_content) — MMS attachments and content locations
- [mms_encap](https://segments.rs/s/mms_encap) — OMA MMS encapsulation with streaming bodies
- [mms_mm4](https://segments.rs/s/mms_mm4) — MM4 SMTP headers for MMS
- [rtp](https://segments.rs/s/rtp) — RTP headers and session loss counting
- [smil_core](https://segments.rs/s/smil_core) — SMIL subset for MMS slides
- [smpp_wire](https://segments.rs/s/smpp_wire) — SMPP v3.4 command PDUs
- [transport_policy](https://segments.rs/s/transport_policy) — switch SMS, MMS or voice path by link quality
- [cpaas](https://segments.rs/s/cpaas) — shared CPaaS auth, forms and webhooks
- [cpaas_bandwidth](https://segments.rs/s/cpaas_bandwidth) — Bandwidth Messaging API JSON
- [cpaas_bird](https://segments.rs/s/cpaas_bird) — Bird message JSON
- [cpaas_eight](https://segments.rs/s/cpaas_eight) — 8x8 SMS JSON
- [cpaas_infobip](https://segments.rs/s/cpaas_infobip) — Infobip advanced text JSON
