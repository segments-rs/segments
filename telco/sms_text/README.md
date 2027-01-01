<!-- SPDX-FileCopyrightText: 2026 Andrii Co. -->
<!-- SPDX-License-Identifier: PolyForm-Small-Business-1.0.0 -->
<!-- Made by tools/segments/readmes.py from the crate's source. Don't edit here: change the source and run it again. -->

<a href="https://segments.rs"><img src="https://segments.rs/logo.png" align="right" width="72" height="72" alt="segments.rs"></a>

# sms_text

Text in the 7-bit alphabet as one or more SMS, split into parts where it is long (3GPP TS 23.040 / 23.038).

- Package: <https://segments.rs/s/sms_text>
- Specs: [3GPP TS 23.038](https://qed.re/3gpp/#23.038), [3GPP TS 23.040](https://qed.re/3gpp/#23.040)
- Targets: `//telco/sms_text:sms_text`

## Use it

With [seg](https://segments.rs/learn/seg.md) (it comes with the [installer](https://segments.rs/install)), in your project's folder, where `MODULE.bazel` is:

```sh
seg add sms_text
```

## See also

- [gsm7](https://segments.rs/s/gsm7) — GSM 7-bit alphabet and packing for SMS
- [sms_pdu](https://segments.rs/s/sms_pdu) — SMS deliver and submit PDUs
- [sms_udh](https://segments.rs/s/sms_udh) — SMS user-data headers for multipart messages
- [cpaas_twilio](https://segments.rs/s/cpaas_twilio) — Twilio Messaging API requests
- [cpaas](https://segments.rs/s/cpaas) — shared CPaaS auth, forms and webhooks
- [cpaas_bandwidth](https://segments.rs/s/cpaas_bandwidth) — Bandwidth Messaging API JSON
- [cpaas_bird](https://segments.rs/s/cpaas_bird) — Bird message JSON
- [cpaas_eight](https://segments.rs/s/cpaas_eight) — 8x8 SMS JSON
- [cpaas_infobip](https://segments.rs/s/cpaas_infobip) — Infobip advanced text JSON
- [cpaas_plivo](https://segments.rs/s/cpaas_plivo) — Plivo messaging forms
- [cpaas_sinch](https://segments.rs/s/cpaas_sinch) — Sinch SMS JSON
- [cpaas_telnyx](https://segments.rs/s/cpaas_telnyx) — Telnyx messaging JSON
