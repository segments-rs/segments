<!-- SPDX-FileCopyrightText: 2026 Andrii Co. -->
<!-- SPDX-License-Identifier: PolyForm-Small-Business-1.0.0 -->
<!-- Made by tools/segments/readmes.py from the crate's source. Don't edit here: change the source and run it again. -->

<a href="https://segments.rs"><img src="https://segments.rs/logo.png" align="right" width="72" height="72" alt="segments.rs"></a>

# rtp

RTP and a subset of RTCP for media statistics (RFC 3550).

- Package: <https://segments.rs/s/rtp>
- Specs: [RFC 3550](https://qed.re/rfc/#3550)
- Targets: `//telco/rtp:rtp`

## Use it

With [seg](https://segments.rs/learn/seg.md) (it comes with the [installer](https://segments.rs/install)), in your project's folder, where `MODULE.bazel` is:

```sh
seg add rtp
```

## See also

- [replay_window](https://segments.rs/s/replay_window) — which packet numbers are new, for DTLS, SRTP and IPsec
- [qos_metrics](https://segments.rs/s/qos_metrics) — RTT, jitter, loss and throughput telemetry
- [sip_wire](https://segments.rs/s/sip_wire) — SIP request lines on the wire
- [smpp_wire](https://segments.rs/s/smpp_wire) — SMPP v3.4 command PDUs
- [sms_pdu](https://segments.rs/s/sms_pdu) — SMS deliver and submit PDUs
- [ussd](https://segments.rs/s/ussd) — USSD service code encoding
- [wsp](https://segments.rs/s/wsp) — WSP header tokens for MMS
- [cpaas](https://segments.rs/s/cpaas) — shared CPaaS auth, forms and webhooks
- [cpaas_bandwidth](https://segments.rs/s/cpaas_bandwidth) — Bandwidth Messaging API JSON
- [cpaas_bird](https://segments.rs/s/cpaas_bird) — Bird message JSON
- [cpaas_eight](https://segments.rs/s/cpaas_eight) — 8x8 SMS JSON
- [cpaas_infobip](https://segments.rs/s/cpaas_infobip) — Infobip advanced text JSON
