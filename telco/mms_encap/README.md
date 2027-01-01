<!-- SPDX-FileCopyrightText: 2026 Andrii Co. -->
<!-- SPDX-License-Identifier: PolyForm-Small-Business-1.0.0 -->
<!-- Made by tools/segments/readmes.py from the crate's source. Don't edit here: change the source and run it again. -->

<a href="https://segments.rs"><img src="https://segments.rs/logo.png" align="right" width="72" height="72" alt="segments.rs"></a>

# mms_encap

MMS messages, read and written field by field (OMA MMS Encapsulation Protocol 1.3).

A message is a list of fields. `write_start` and `read_start` do the first ones, whose order is fixed, and `write_field` and `read_field` the others. In a message with a body, Content-Type is the last field, and the body is all that comes after it: `mms_content` has its parts.

- Package: <https://segments.rs/s/mms_encap>
- Targets: `//telco/mms_encap:mms_encap`

## Use it

With [seg](https://segments.rs/learn/seg.md) (it comes with the [installer](https://segments.rs/install)), in your project's folder, where `MODULE.bazel` is:

```sh
seg add mms_encap
```

## See also

- [wsp](https://segments.rs/s/wsp) — WSP header tokens for MMS
- [smil_core](https://segments.rs/s/smil_core) — SMIL subset for MMS slides
- [cpaas_twilio](https://segments.rs/s/cpaas_twilio) — Twilio Messaging API requests
- [cpaas_webex](https://segments.rs/s/cpaas_webex) — Webex SMS destination JSON
- [mms_content](https://segments.rs/s/mms_content) — MMS attachments and content locations
- [mms_mm4](https://segments.rs/s/mms_mm4) — MM4 SMTP headers for MMS
- [sdp](https://segments.rs/s/sdp) — SDP audio offers for VoIP
- [sip_wire](https://segments.rs/s/sip_wire) — SIP request lines on the wire
- [smpp_text](https://segments.rs/s/smpp_text) — SMPP submit PDUs with SMS bodies
- [sms_pdu](https://segments.rs/s/sms_pdu) — SMS deliver and submit PDUs
- [transport_policy](https://segments.rs/s/transport_policy) — switch SMS, MMS or voice path by link quality
- [ussd](https://segments.rs/s/ussd) — USSD service code encoding
