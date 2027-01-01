<!-- SPDX-FileCopyrightText: 2026 Andrii Co. -->
<!-- SPDX-License-Identifier: PolyForm-Small-Business-1.0.0 -->
<!-- Made by tools/segments/readmes.py from the crate's source. Don't edit here: change the source and run it again. -->

<a href="https://segments.rs"><img src="https://segments.rs/logo.png" align="right" width="72" height="72" alt="segments.rs"></a>

# mms_content

The body of an MMS: its pictures, texts and slides, each with its type and its names (WAP-230-WSP, section 8.5).

The body is the number of parts, then the parts. Each has its own fields and the length of its data in front, so a large picture can be sent and received as a stream: `write_part_head` and `read_part_head` leave the data to the caller. The type of the whole body goes in the message's Content-Type, as `application/vnd.wap.multipart.related` with the part that is shown first, or as `application/vnd.wap.multipart.mixed`.

- Package: <https://segments.rs/s/mms_content>
- Targets: `//telco/mms_content:mms_content`

## Use it

With [seg](https://segments.rs/learn/seg.md) (it comes with the [installer](https://segments.rs/install)), in your project's folder, where `MODULE.bazel` is:

```sh
seg add mms_content
```

## See also

- [wsp](https://segments.rs/s/wsp) — WSP header tokens for MMS
- [mms_encap](https://segments.rs/s/mms_encap) — OMA MMS encapsulation with streaming bodies
- [mms_mm4](https://segments.rs/s/mms_mm4) — MM4 SMTP headers for MMS
- [smil_core](https://segments.rs/s/smil_core) — SMIL subset for MMS slides
- [sms_udh](https://segments.rs/s/sms_udh) — SMS user-data headers for multipart messages
- [transport_policy](https://segments.rs/s/transport_policy) — switch SMS, MMS or voice path by link quality
- [cpaas](https://segments.rs/s/cpaas) — shared CPaaS auth, forms and webhooks
- [cpaas_bandwidth](https://segments.rs/s/cpaas_bandwidth) — Bandwidth Messaging API JSON
- [cpaas_bird](https://segments.rs/s/cpaas_bird) — Bird message JSON
- [cpaas_eight](https://segments.rs/s/cpaas_eight) — 8x8 SMS JSON
- [cpaas_infobip](https://segments.rs/s/cpaas_infobip) — Infobip advanced text JSON
- [cpaas_plivo](https://segments.rs/s/cpaas_plivo) — Plivo messaging forms
