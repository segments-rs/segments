<!-- SPDX-FileCopyrightText: 2026 Andrii Co. -->
<!-- SPDX-License-Identifier: PolyForm-Small-Business-1.0.0 -->
<!-- Made by tools/segments/readmes.py from the crate's source. Don't edit here: change the source and run it again. -->

<a href="https://segments.rs"><img src="https://segments.rs/logo.png" align="right" width="72" height="72" alt="segments.rs"></a>

# ussd

USSD strings such as `*100#`: how they are packed, and what a data coding scheme says of them (3GPP TS 23.038).

This is the string that a modem's `AT+CUSD` or a network's operation carries, and not the session around it. Text in the 7-bit alphabet is written and read here. A string in UCS-2 is UTF-16 with the high byte first, up to 80 characters.

- Package: <https://segments.rs/s/ussd>
- Specs: [3GPP TS 23.038](https://qed.re/3gpp/#23.038)
- Targets: `//telco/ussd:ussd`

## Use it

With [seg](https://segments.rs/learn/seg.md) (it comes with the [installer](https://segments.rs/install)), in your project's folder, where `MODULE.bazel` is:

```sh
seg add ussd
```

## See also

- [gsm7](https://segments.rs/s/gsm7) — GSM 7-bit alphabet and packing for SMS
- [sms_pdu](https://segments.rs/s/sms_pdu) — SMS deliver and submit PDUs
- [mms_encap](https://segments.rs/s/mms_encap) — OMA MMS encapsulation with streaming bodies
- [rtp](https://segments.rs/s/rtp) — RTP headers and session loss counting
- [sdp](https://segments.rs/s/sdp) — SDP audio offers for VoIP
- [sip_wire](https://segments.rs/s/sip_wire) — SIP request lines on the wire
- [smil_core](https://segments.rs/s/smil_core) — SMIL subset for MMS slides
- [cpaas](https://segments.rs/s/cpaas) — shared CPaaS auth, forms and webhooks
- [cpaas_bandwidth](https://segments.rs/s/cpaas_bandwidth) — Bandwidth Messaging API JSON
- [cpaas_bird](https://segments.rs/s/cpaas_bird) — Bird message JSON
- [cpaas_eight](https://segments.rs/s/cpaas_eight) — 8x8 SMS JSON
- [cpaas_infobip](https://segments.rs/s/cpaas_infobip) — Infobip advanced text JSON
